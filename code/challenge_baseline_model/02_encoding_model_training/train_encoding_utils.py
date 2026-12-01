import os
import glob
import re
from pathlib import Path

import numpy as np
import h5py
import pandas as pd
from sklearn.linear_model import RidgeCV
from sklearn.model_selection import KFold


def load_fmri(args):
	"""Load and format the fMRI responses for the gameplay recordings of the
	model training games (Super Mario Bros., Super Mario Bros. 3, and
	Shinobi III), used for training the encoding models.

	Each fMRI run is a continuous recording that can contain several gameplay
	videos. The Repetition row of each video in the events table gives its
	onset and duration within the run. The fMRI samples of a video are the TRs
	that lie completely within it: in run TR indices, from ceil(onset / TR) up
	to floor((onset + duration) / TR), end excluded. The first (hrf_delay +
	stimulus_window - 1) samples, six with the default values, are left out,
	because their stimulus window would start before the video. If a video
	extends beyond the end of its fMRI run, only the recorded samples are
	used.

	Parameters
	----------
	args : Namespace
		Input arguments.

	Returns
	-------
	fmri : float
		fMRI responses for the gameplay recordings of the model training
		games.
	recording_names : list
		Recording IDs (the video file names without .mp4).
	recording_samples : list
		Number of fMRI samples kept for each recording.

	"""

	### Excluded first samples of each recording ###
	excluded_samples_start = args.hrf_delay + args.stimulus_window - 1

	### Empty data lists ###
	fmri = []
	recording_names = []
	recording_samples = []

	### Loop over the model training games ###
	data_dir = os.path.join(args.project_dir, 'data',
		'algonauts_2027.competitors')
	for game in ['mario', 'mario3', 'shinobi']:

		### Load the fMRI responses ###
		fmri_file = os.path.join(data_dir, game, 'fmri', args.subject+
			'_task-'+game+'_space-MNI152NLin2009cAsym_atlas-cneuromod2026_'+
			'desc-1134Parcels_timeseries.h5')
		# Only sub-01, sub-02, and sub-06 have recordings for Shinobi III
		if os.path.isfile(fmri_file) == False:
			continue
		fmri_game = h5py.File(fmri_file, 'r')

		### Loop over the fMRI runs (one events table per run) ###
		events_files = sorted(glob.glob(os.path.join(data_dir, game,
			'gamelogs', args.subject, 'ses-*', 'game_events',
			'*_desc-annotated_events.tsv')))
		for events_file in events_files:
			# fMRI run name, e.g., 'ses-001_run-01'
			run_name = re.search(r'(ses-\d+)_task-\w+?_(run-\d+)',
				events_file).groups()
			fmri_run = fmri_game['_'.join(run_name)]

			### Extract the fMRI responses for each recording of the run ###
			events = pd.read_csv(events_file, sep='\t')
			repetitions = events[events['trial_type'] == 'Repetition']
			for rep in repetitions.itertuples():
				# Skip repetitions without a recording
				if str(rep.stim_file) == 'Missing File':
					continue
				# fMRI samples of the recording
				first_tr = int(np.ceil(rep.onset / args.tr))
				last_tr = int(np.floor((rep.onset + rep.duration) / args.tr))
				fmri_part = fmri_run[first_tr:last_tr]
				# Exclude the first fMRI samples
				fmri_part = fmri_part[excluded_samples_start:]
				if len(fmri_part) == 0:
					continue
				fmri.append(fmri_part)
				recording_names.append(Path(str(rep.stim_file)).stem)
				recording_samples.append(len(fmri_part))
		del fmri_game

	### Format the fMRI responses ###
	fmri = np.concatenate(fmri, axis=0)

	### Output ###
	return fmri, recording_names, recording_samples


def load_stimulus_features(args, recording_names, recording_samples):
	"""Load the stimulus features for the gameplay recordings of the model
	training games, and align them to the fMRI responses for training encoding
	models.

	The fMRI responses have the shape (Samples x Parcels). The stimulus
	features are brought to the shape (Samples x Features), with one row per
	fMRI sample in both arrays, and are then used to train the encoding model.

	Within each TR, the features of the selected modalities are concatenated in
	alphabetical order (audio, controller actions, game events, and video).
	Since fMRI responses reflect stimulation up to several seconds in the past
	(the delay of the blood-oxygen-level-dependent (BOLD) response), each fMRI
	sample is predicted from the features of stimulus_window consecutive TRs,
	the most recent of which precedes the fMRI sample by hrf_delay TRs. These
	features are concatenated from oldest to newest. The stimulus windows never
	extend beyond the video.

	Parameters
	----------
	args : Namespace
		Input arguments.
	recording_names : list
		Recording IDs (the video file names without .mp4).
	recording_samples : list
		Number of fMRI samples kept for each recording.

	Returns
	-------
	stim_features : float
		Stimulus features for the gameplay recordings of the model training
		games.

	"""

	### Load the prepared stimulus features ###
	# The modalities are loaded in alphabetical order, which is the order in
	# which they are concatenated within each TR
	features = {}
	for mod in ['audio', 'controller_actions', 'game_events', 'video']:
		if args.modality == mod or args.modality == 'all':
			stimuli_dir = os.path.join(args.project_dir, 'results',
				'stimulus_features', 'prepared', args.subject, mod,
				'features_train.npy')
			features[mod] = np.load(stimuli_dir, allow_pickle=True).item()

	### Excluded first samples of each recording ###
	excluded_samples_start = args.hrf_delay + args.stimulus_window - 1

	### Loop over recordings ###
	stim_features = []
	# Loop over fMRI recordings, to ensure that we only select stimulus
	# features for recordings for which there actually are fMRI responses
	for r, recording in enumerate(recording_names):

		### Concatenate the stimulus features of all modalities ###
		f_all = np.concatenate([features[mod][recording]
			for mod in features.keys()], 1)

		### Loop over fMRI samples ###
		# Loop over fMRI samples, to ensure that the selected stimulus features
		# are aligned with the corresponding fMRI TRs
		for s in range(recording_samples[r]):
			# fMRI sample of interest within the recording
			sample = s + excluded_samples_start
			# Predict each fMRI sample from stimulus_window TRs of features,
			# the most recent of which precedes it by hrf_delay TRs
			idx_end = sample - args.hrf_delay + 1
			idx_start = idx_end - args.stimulus_window
			f = f_all[idx_start:idx_end]
			stim_features.append(f.flatten())

	### Convert the aligned features to a numpy array ###
	stim_features = np.asarray(stim_features, dtype=np.float32)

	### Output ###
	return stim_features


def train_encoding(X_train, y_train):
	"""Train the encoding model: a linear ridge regression (with built-in
	cross-validation) that predicts the fMRI response of each brain parcel from
	the stimulus features (video, audio, controller actions, and game events).

	The ridge penalty (alpha) is selected using five-fold cross-validation on
	contiguous, unshuffled folds of the training samples. The alpha with the
	highest R² (averaged across parcels and folds) is shared by all parcels,
	and the model is then fit on all training samples.

	https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.RidgeCV.html

	Parameters
	----------
	X_train : float
		Stimulus features for the gameplay recordings of the model training
		games, used as regression predictors.
	y_train : float
		fMRI responses for the gameplay recordings of the model training
		games, used as regression targets.

	Returns
	-------
	model : object
		Trained ridge regression model.

	"""

	### Define the Ridge regression alphas ###
	alphas = np.asarray((0.1, 1, 10, 100, 1000, 10000))

	### Train the Ridge regression ###
	model = RidgeCV(alphas=alphas, cv=KFold(n_splits=5, shuffle=False),
		scoring='r2')
	model.fit(X_train.astype(np.float64), y_train.astype(np.float64))

	### Output ###
	return model
