import os
import glob
import json
from pathlib import Path

import av
import numpy as np
import librosa
import pandas as pd
try:
	from moviepy.editor import AudioFileClip # moviepy < 2
except ImportError:
	from moviepy import AudioFileClip # moviepy >= 2

import torch
from torchvision.models.feature_extraction import create_feature_extractor
from torchvision.transforms import Compose, Lambda, CenterCrop
from pytorchvideo.transforms import Normalize, UniformTemporalSubsample, ShortSideScale


def define_frames_transform(args):
	"""Define the transform of the video frames for later input to the DNN.
	https://pytorch.org/hub/facebookresearch_pytorchvideo_resnet/

	Parameters
	----------
	args : Namespace
		Input arguments.

	Returns
	-------
	transform : object
		Video frames transform.

	"""

	side_size = 256
	mean = [0.45, 0.45, 0.45]
	std = [0.225, 0.225, 0.225]
	crop_size = 256
	num_frames = 8

	# Note that this transform is specific to the Slow R50 model.
	transform = Compose(
		[
			UniformTemporalSubsample(num_frames),
			Lambda(lambda x: x/255.0),
			Normalize(mean, std),
			ShortSideScale(size=side_size),
			CenterCrop(crop_size)
		]
	)

	### Output ###
	return transform


def get_vision_model(args, device):
	"""Load the pre-trained video model.
	https://pytorch.org/hub/facebookresearch_pytorchvideo_resnet/

	Parameters
	----------
	args : Namespace
		Input arguments.
	device : str
		Whether to compute on 'cpu' or 'cuda'.

	Returns
	-------
	feature_extractor : object
		Video model feature extractor object.
	model_layer : str
		Used model layer.

	"""

	### Load the DNN model ###
	model = torch.hub.load('facebookresearch/pytorchvideo', 'slow_r50', pretrained=True)
	model = model.eval()
	model = model.to(device)
	model_layer = 'blocks.5.pool'
	feature_extractor = create_feature_extractor(model,
		return_nodes=[model_layer])

	### Output ###
	return feature_extractor, model_layer


def load_event_vocabulary(args):
	"""Load the controller action and game event labels shared across games,
	together with the text descriptions of the game events.

	Parameters
	----------
	args : Namespace
		Input arguments.

	Returns
	-------
	action_types : list
		Controller action labels (feature columns), sorted alphabetically.
	event_types : list
		Game event labels (rows of the event embedding matrix), sorted
		alphabetically.
	event_descriptions : dict
		Text description of each game event label.

	"""

	### Load the event vocabulary ###
	# The vocabulary file is organized by game: {game: {'actions': {label:
	# description}, 'events': {label: description}}}. Labels are collected
	# across all games, so that every subject and game has the same columns.
	with open(args.vocabulary_file) as f:
		vocabulary = json.load(f)
	action_types = set()
	event_descriptions = {}
	for game_data in vocabulary.values():
		action_types.update(game_data['actions'])
		event_descriptions.update(game_data['events'])

	### Output ###
	return sorted(action_types), sorted(event_descriptions), event_descriptions


def get_event_embeddings(event_descriptions, event_types):
	"""Encode the game event descriptions with a pre-trained sentence encoder
	(all-MiniLM-L6-v2), and center and normalize the resulting embeddings.
	https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2

	Parameters
	----------
	event_descriptions : dict
		Text description of each game event label.
	event_types : list
		Game event labels, defining the row order of the embedding matrix.

	Returns
	-------
	phi : float
		Centered unit-length event embeddings, of shape (Events x 384).
	embedding_mean : float
		Mean of the original embeddings over the vocabulary, of shape (1 x 384).

	"""

	from sentence_transformers import SentenceTransformer

	### Load the sentence encoder ###
	# A fixed model revision, run on the CPU, gives the same embeddings on
	# every machine.
	encoder = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2',
		revision='1110a243fdf4706b3f48f1d95db1a4f5529b4d41', device='cpu')

	### Encode the event descriptions ###
	descriptions = [event_descriptions[label] for label in event_types]
	embeddings = encoder.encode(descriptions, convert_to_numpy=True,
		show_progress_bar=False)

	### Center and normalize the embeddings ###
	# Subtract the mean embedding of the full vocabulary, and scale each
	# event embedding to unit length.
	embedding_mean = embeddings.mean(axis=0, keepdims=True)
	centered = embeddings - embedding_mean
	phi = centered / np.linalg.norm(centered, axis=1, keepdims=True)

	### Output ###
	return phi.astype(np.float32), embedding_mean.astype(np.float32)


def list_recordings(args):
	"""List the gameplay recordings of the selected subject and game, for
	which the stimulus features will be extracted.

	Parameters
	----------
	args : Namespace
		Input arguments.

	Returns
	-------
	recordings_list : list
		List of recordings for which the stimulus features are extracted. Each
		recording is a dictionary with its ID (the video file name without
		.mp4), video path, events table path, and its onset and duration
		within the fMRI run.

	"""

	### List the events tables of the selected subject and game ###
	# Each fMRI run has one events table, stored in
	# <game>/gamelogs/<subject>/<session>/game_events/.
	gamelogs_dir = os.path.join(args.project_dir, 'data',
		'algonauts_2027.competitors', args.game, 'gamelogs', args.subject)
	events_files = sorted(glob.glob(os.path.join(gamelogs_dir, 'ses-*',
		'game_events', '*_desc-annotated_events.tsv')))

	### List the recordings ###
	recordings_list = []
	for events_file in events_files:
		events = pd.read_csv(events_file, sep='\t')
		# The Repetition row of each gameplay video gives its start time
		# within the run (onset), its length (duration), and the path to its
		# .mp4 file (stim_file). Repetitions without a video ('Missing File')
		# are skipped.
		repetitions = events[events['trial_type'] == 'Repetition']
		for rep in repetitions.itertuples():
			if str(rep.stim_file) == 'Missing File':
				continue
			recordings_list.append({
				'recording_id': Path(str(rep.stim_file)).stem,
				'video_path': os.path.join(gamelogs_dir, '..', rep.stim_file),
				'events_file': events_file,
				'onset': float(rep.onset),
				'duration': float(rep.duration),
				})

	### Output ###
	return recordings_list


def extract_visual_features(args, recording, feature_extractor, model_layer,
	transform, device):
	"""Extract the visual features from the .mp4 file of the
	selected gameplay recording.

	Parameters
	----------
	args : Namespace
		Input arguments.
	recording : dict
		Recording for which the features are extracted.
	feature_extractor : object
		Video model feature extractor object.
	model_layer : str
		Used model layer.
	transform : object
		Video frames transform.
	device : str
		Whether to compute on 'cpu' or 'cuda'.

	Returns
	-------
	visual_features : float
		Visual features of the recording, of shape (TRs x 8192).

	"""

	### Load all video frames and their timestamps ###
	container = av.open(recording['video_path'])
	stream = container.streams.video[0]
	stream.thread_type = 'AUTO'
	frames = []
	frame_times = []
	for frame in container.decode(video=0):
		frames.append(frame.to_ndarray(format='rgb24'))
		frame_times.append(float(frame.pts * stream.time_base))
	container.close()
	frames = np.array(frames)
	frame_times = np.array(frame_times)

	### Divide the recording into chunks of length TR ###
	# The TRs follow the fMRI run, which is one continuous timeline. Only the
	# TRs that lie completely within the video are kept: in run TR indices,
	# from ceil(onset / TR) up to floor((onset + duration) / TR), end excluded.
	onset = recording['onset']
	duration = recording['duration']
	first_tr = int(np.ceil(onset / args.tr))
	last_tr = int(np.floor((onset + duration) / args.tr))
	# Time within the video at which the first complete TR begins
	first_tr_in_video = first_tr * args.tr - onset

	### Loop over recording chunks ###
	visual_features = []
	for row in range(last_tr - first_tr):

		### Select the chunk frames ###
		# Each TR covers the next TR seconds of the video
		start = first_tr_in_video + row * args.tr
		end = start + args.tr
		chunk_frames = frames[(frame_times >= start) & (frame_times < end)]

		### Format the frames ###
		# PyTorch video models usually require shape:
		# [batch_size, channel, number_of_frame, height, width]
		frames_array = np.transpose(chunk_frames, [3, 0, 1, 2])

		### Transform the frames for DNN feature extraction ###
		inputs = torch.from_numpy(frames_array)
		inputs = transform(inputs)
		inputs = inputs.expand(1, -1, -1, -1, -1).to(device)

		### Extract the visual features ###
		with torch.no_grad():
			preds = feature_extractor(inputs)
		visual_features.append(
			np.reshape(preds[model_layer].cpu().numpy(), -1))

	### Format the visual features ###
	visual_features = np.array(visual_features, dtype='float32')

	### Output ###
	return visual_features


def extract_audio_features(args, recording):
	"""Extract the audio features from the .mp4 file of the selected
	gameplay recording.

	Parameters
	----------
	args : Namespace
		Input arguments.
	recording : dict
		Recording for which the features are extracted.

	Returns
	-------
	audio_features : float
		Audio features of the recording, of shape (TRs x MFCCs).

	"""

	### Load the recording audio ###
	# Read the soundtrack at 44,100 Hz, average the channels into mono audio,
	# and resample the whole waveform once to the selected sampling rate.
	clip = AudioFileClip(recording['video_path'], fps=44100)
	audio_chunks = list(clip.iter_chunks(chunksize=50000, fps=44100,
		quantize=False, logger=None))
	clip.close()
	y = np.concatenate(audio_chunks, axis=0)
	if y.ndim > 1:
		y = y.mean(axis=1)
	y = librosa.resample(y, orig_sr=44100, target_sr=args.sr)

	### Divide the recording into chunks of length TR ###
	# The TRs follow the fMRI run, which is one continuous timeline. Only the
	# TRs that lie completely within the video are kept: in run TR indices,
	# from ceil(onset / TR) up to floor((onset + duration) / TR), end excluded.
	onset = recording['onset']
	duration = recording['duration']
	first_tr = int(np.ceil(onset / args.tr))
	last_tr = int(np.floor((onset + duration) / args.tr))
	# Time within the video at which the first complete TR begins
	first_tr_in_video = first_tr * args.tr - onset

	### Loop over recording chunks ###
	audio_features = []
	for row in range(last_tr - first_tr):

		### Select the chunk audio ###
		# Each TR covers the next TR seconds of the video
		start = first_tr_in_video + row * args.tr
		end = start + args.tr
		chunk = y[int(start * args.sr):int(end * args.sr)]

		### Extract the audio features ###
		audio_features.append(np.mean(librosa.feature.mfcc(y=chunk,
			sr=args.sr, n_mfcc=args.n_mfcc), 1))

	### Format the audio features ###
	audio_features = np.array(audio_features, dtype='float32')

	### Output ###
	return audio_features


def compute_event_activity(args, recording, event_types):
	"""Compute, for each TR and label, the fraction of the TR for which the
	game event was active or the controller action was held.

	Events with a duration are marked on a timeline of the video sampled at
	'sampling_rate' Hz, and each TR receives the fraction of its timeline
	positions during which the event was active. Instantaneous events (lasting
	less than 0.001 seconds, e.g., ItemCollected/Coin) receive 1 in the TR that
	contains their onset. Events are timed within the video with their
	onset_in_video. Where both apply, the larger value is kept.

	Parameters
	----------
	args : Namespace
		Input arguments.
	recording : dict
		Recording for which the event activity is computed.
	event_types : list
		Event labels, defining the feature columns.

	Returns
	-------
	event_activity : float
		Event activity, of shape (TRs x Event labels).

	"""

	### Select the events of this recording ###
	# The events table covers the whole fMRI run. stim_file is only filled on
	# Repetition rows, and the events of a video follow its Repetition row:
	# filling stim_file downward tells to which video every row belongs.
	events = pd.read_csv(recording['events_file'], sep='\t')
	video_of_row = events['stim_file'].ffill().map(
		lambda file: Path(str(file)).stem)
	events = events[(video_of_row == recording['recording_id']) &
		(events['trial_type'].isin(event_types))]

	### Divide the recording into chunks of length TR ###
	# Same TRs as for the visual and audio features. first_tr_in_video is the
	# time within the video at which the first complete TR begins.
	onset = recording['onset']
	duration = recording['duration']
	first_tr = int(np.ceil(onset / args.tr))
	last_tr = int(np.floor((onset + duration) / args.tr))
	n_trs = last_tr - first_tr
	first_tr_in_video = first_tr * args.tr - onset

	### Mark the event activity ###
	# Events are timed within the video with onset_in_video.
	columns = {label: col for col, label in enumerate(event_types)}
	n_samples = int(duration * args.sampling_rate)
	activity = np.zeros((len(event_types), n_samples), dtype=bool)
	occurrences = np.zeros((n_trs, len(event_types)), dtype=np.float32)
	for event in events.itertuples():
		col = columns[event.trial_type]
		# Instantaneous events count as 1 in the TR that contains their onset
		if event.duration < 0.001:
			row = int(np.floor((event.onset_in_video - first_tr_in_video) /
				args.tr))
			if 0 <= row < n_trs:
				occurrences[row, col] = 1.0
		# Events with a duration are marked on the video timeline (overlapping
		# events of the same label are not counted twice)
		else:
			start = int(event.onset_in_video * args.sampling_rate)
			end = min(int((event.onset_in_video + event.duration) *
				args.sampling_rate), n_samples)
			activity[col, start:end] = True

	### Loop over recording chunks ###
	event_activity = np.zeros((n_trs, len(event_types)), dtype=np.float32)
	for row in range(n_trs):
		start = int((first_tr_in_video + row * args.tr) * args.sampling_rate)
		end = min(int((first_tr_in_video + (row + 1) * args.tr) *
			args.sampling_rate), n_samples)
		if end > start:
			event_activity[row] = activity[:, start:end].mean(axis=1)

	### Output ###
	return np.maximum(event_activity, occurrences)


def extract_controller_action_features(args, recording, action_types):
	"""Extract the controller action features of the selected
	gameplay recording, from the annotated events of its fMRI run.

	Parameters
	----------
	args : Namespace
		Input arguments.
	recording : dict
		Recording for which the features are extracted.
	action_types : list
		Controller action labels, defining the feature columns.

	Returns
	-------
	action_features : float
		Controller action features of the recording, of shape (TRs x Actions).

	"""

	### Extract the controller action features ###
	action_features = compute_event_activity(args, recording, action_types)

	### Output ###
	return action_features


def extract_game_event_features(args, recording, event_types, phi):
	"""Extract the game event features of the selected gameplay
	recording, from the events table of its fMRI run.

	Within each TR, the event embeddings are summed, weighted by the fraction
	of the TR each event was active for, and the sum of these weights is
	appended as the 385th feature.

	Parameters
	----------
	args : Namespace
		Input arguments.
	recording : dict
		Recording for which the features are extracted.
	event_types : list
		Game event labels, in the row order of phi.
	phi : float
		Centered unit-length event embeddings, of shape (Events x 384).

	Returns
	-------
	game_event_features : float
		Game event features of the recording, of shape (TRs x 385).

	"""

	### Extract the game event activity ###
	event_activity = compute_event_activity(args, recording, event_types)

	### Combine the event activity with the event embeddings ###
	# 384 semantic dimensions, followed by the summed event activity
	game_event_features = np.append(event_activity @ phi,
		event_activity.sum(axis=1, keepdims=True), 1)

	### Output ###
	return game_event_features
