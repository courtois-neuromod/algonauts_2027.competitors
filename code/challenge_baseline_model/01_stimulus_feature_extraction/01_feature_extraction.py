"""Extract the visual and audio features (from the .mp4 gameplay recordings),
or the controller action and semantic game event features (from the .tsv
annotated events), of one subject playing one video game.

The visual features are extracted using a 3D ResNet (Slow R50) pre-trained on
action recognition on the Kinetics400 dataset.
https://pytorch.org/hub/facebookresearch_pytorchvideo_resnet/

The audio features consist of the Mel-frequency cepstral coefficients (MFCCs)
from the audio signal with librosa.
https://librosa.org/doc/main/generated/librosa.feature.mfcc.html

The controller action features consist of the fraction of each TR during
which each controller action was active (brief button presses count as 1).

The semantic game event features are computed in the same way as the
controller action features, after which each game event is represented by the
embedding of its text description (all-MiniLM-L6-v2 sentence encoder), weighted
by its activity.
https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2

The fMRI volumes were acquired with a repetition time (TR) of 1.49 seconds
(i.e., one volume was acquired every 1.49 seconds). To facilitate pairing
between stimulus features and fMRI data, this code extracts stimulus features
independently for chunks of 1.49 seconds of multimodal gameplay stimuli. Since
a gameplay recording can start at any time within its fMRI run, the chunks
follow the TR grid of the fMRI run, and only TRs lying completely within the
recording are retained.

Parameters
----------
subject : str
	Subject for which the stimulus features are extracted. Gameplay recordings
	are subject-specific. The five challenge subjects are ['sub-01', 'sub-02',
	'sub-03', 'sub-05', 'sub-06'].
game : str
	Video game for which the stimulus features are extracted ('mario',
	'mario3', 'shinobi' or 'mariostars').
modality : str
	Whether to extract 'video', 'audio', 'controller_actions' or 'game_events'
	features.
tr : float
	fMRI repetition time.
sr : int
	Audio sampling rate.
n_mfcc : int
	Number of MFCCs retained per TR.
sampling_rate : int
	Sampling rate (in Hz) of the timeline on which the controller action and
	game event activity is marked.
vocabulary_file : str
	JSON file with the controller action labels, and the game event labels and
	descriptions, of all games. Defaults to event_vocabulary.json at the root
	of the algonauts_2027.competitors dataset, under project_dir/data/.
project_dir : str
	Directory of the Algonauts 2027 folder.

"""

import argparse
import os
import numpy as np
import torch
from tqdm import tqdm

from feature_extraction_utils import define_frames_transform
from feature_extraction_utils import get_vision_model
from feature_extraction_utils import load_event_vocabulary
from feature_extraction_utils import get_event_embeddings
from feature_extraction_utils import list_recordings
from feature_extraction_utils import extract_visual_features
from feature_extraction_utils import extract_audio_features
from feature_extraction_utils import extract_controller_action_features
from feature_extraction_utils import extract_game_event_features

parser = argparse.ArgumentParser()
parser.add_argument('--subject', type=str, default='sub-01')
parser.add_argument('--game', type=str, default='mario')
parser.add_argument('--modality', type=str, default='video')
parser.add_argument('--tr', type=float, default=1.49)
parser.add_argument('--sr', type=int, default=22050)
parser.add_argument('--n_mfcc', type=int, default=20)
parser.add_argument('--sampling_rate', type=int, default=100)
parser.add_argument('--vocabulary_file', type=str, default=None)
parser.add_argument('--project_dir', default='../algonauts_2027/', type=str)
args = parser.parse_args()
# By default, use the event vocabulary at the root of the challenge dataset
if args.vocabulary_file is None:
	args.vocabulary_file = os.path.join(args.project_dir, 'data',
		'algonauts_2027.competitors', 'event_vocabulary.json')

print('>>> Extract stimulus features <<<')
print('\nInput parameters:')
for key, val in vars(args).items():
	print('{:16} {}'.format(key, val))


# =============================================================================
# Check for GPU
# =============================================================================
device = 'cuda' if torch.cuda.is_available() else 'cpu'


# =============================================================================
# Output directory
# =============================================================================
# The features are saved in the layout of the Dev Kit tutorial data:
# stimulus_features/raw/<subject>/<game>/<modality>/features.npy
save_dir = os.path.join(args.project_dir, 'results', 'stimulus_features',
	'raw', args.subject, args.game, args.modality)

if os.path.isdir(save_dir) == False:
	os.makedirs(save_dir)


# =============================================================================
# Load the models used for feature extraction
# =============================================================================
if args.modality == 'video':
	# Load the video DNN transform and model
	transform = define_frames_transform(args, device)
	feature_extractor, model_layer = get_vision_model(args, device)

elif args.modality in ['controller_actions', 'game_events']:
	# Load the controller action and game event labels
	action_types, event_types, event_descriptions = \
		load_event_vocabulary(args)
	if args.modality == 'controller_actions':
		# Save the controller action labels, in feature column order
		np.save(os.path.join(save_dir, 'action_types.npy'),
			{'action_types': action_types})
	# Embed the game event descriptions
	if args.modality == 'game_events':
		phi, embedding_mean = get_event_embeddings(event_descriptions,
			event_types)
		# Save the event embedding matrix, with its row order and the settings
		# used to compute it. It is identical for every subject and game.
		np.save(os.path.join(save_dir, 'event_embeddings.npy'), {
			'phi': phi,
			'embedding_mean': embedding_mean,
			'event_types': event_types,
			'event_descriptions': [event_descriptions[e] for e in event_types],
			'model': 'sentence-transformers/all-MiniLM-L6-v2',
			'revision': '1110a243fdf4706b3f48f1d95db1a4f5529b4d41',
			'vocabulary_file': os.path.abspath(args.vocabulary_file),
			})


# =============================================================================
# Loop over gameplay recordings
# =============================================================================
recordings_list = list_recordings(args)

features = {}
for recording in tqdm(recordings_list):


# =============================================================================
# Extract the features
# =============================================================================
	if args.modality == 'video':
		features[recording['recording_id']] = extract_visual_features(
			args,
			recording,
			feature_extractor,
			model_layer,
			transform,
			device
			)

	elif args.modality == 'audio':
		features[recording['recording_id']] = extract_audio_features(
			args,
			recording
			)

	elif args.modality == 'controller_actions':
		features[recording['recording_id']] = \
			extract_controller_action_features(
			args,
			recording,
			action_types
			)

	elif args.modality == 'game_events':
		features[recording['recording_id']] = extract_game_event_features(
			args,
			recording,
			event_types,
			phi
			)


# =============================================================================
# Save the features
# =============================================================================
# One dictionary per subject, game and modality, with the recording IDs (the
# video file names without .mp4) as keys and arrays of shape (TRs x Features)
# as values. The file is written under a temporary name and then renamed, so
# that an interrupted run never leaves an incomplete features.npy behind.
out_file = os.path.join(save_dir, 'features.npy')
with open(out_file + '.tmp', 'wb') as f:
	np.save(f, features)
os.replace(out_file + '.tmp', out_file)
print(f'\nSaved the features of {len(features)} recordings to {out_file}')
