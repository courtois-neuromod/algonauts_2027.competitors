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
	model training games (Super Mario Bros., Super Mario Bros. 3, Shinobi III),
	used for training the encoding models.

	Each fMRI run can contain several gameplay recordings. The fMRI samples of
	a recording are the TRs of its fMRI run lying completely within the
	recording, from ceil(onset / TR) up to floor((onset + duration) / TR), end
	excluded. Of these samples, the first (hrf_delay + stimulus_window - 1)
	are excluded, since the stimulus window of these samples would start
	before the recording. Recordings extending beyond the end of the fMRI run
	are truncated to the available fMRI samples.

	Parameters
	----------
	args : Namespace
		Input arguments.

	Returns
	-------
	fmri : float
		fMRI responses for the gameplay recordings of the training games.
	recording_names : list
		List with the recording names.
	recording_samples : list
		List with the amount of retained fMRI samples per recording.

	"""

	### fMRI runs excluded from model training after quality control ###
	excluded_runs = {
		'sub-01': ['ses-014_task-mario3_run-03'],
		'sub-05': ['ses-022_task-mario_run-01'],
		'sub-06': ['ses-008_task-mario_run-01',
			'ses-011_task-shinobi_run-01'],
		}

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
		# Not all subjects played all games
		if os.path.isfile(fmri_file) == False:
			continue
		fmri_game = h5py.File(fmri_file, 'r')

		### Loop over the fMRI runs (one events table per run) ###
		events_files = sorted(glob.glob(os.path.join(data_dir, game,
			'gamelogs', args.subject, 'ses-*', 'game_events',
			'*_desc-annotated_events.tsv')))
		for events_file in events_files:
			# Skip the runs excluded after quality control
			if any(run in events_file for run in
				excluded_runs.get(args.subject, [])):
				continue
			# fMRI run name, e.g. 'ses-001_run-01'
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

	The goal is to bring the fMRI responses to a (Train Samples x Parcels)
	format, and the stimulus features to a (Train Samples x Features) format,
	with the Train samples dimension matching between both arrays. You will use
	these formatted data later to train encoding models.

	First, the stimulus features of the different modalities are concatenated
	together within each TR, in alphabetical order (audio, controller actions,
	game events, video), to model fMRI responses using a multi-modal stimulus
	feature space. Next, the stimulus feature samples are aligned with the fMRI
	response samples (using the 'hrf_delay' variable). Since fMRI responses are
	influenced by stimulation up to several seconds in the past, the N stimulus
	feature samples up to the fMRI sample of interest minus the 'hrf_delay' are
	appended (from oldest to newest) and used to model this fMRI sample, where
	N is defined by the 'stimulus_window' variable. This applies to all
	modalities. The stimulus windows never extend beyond the recording.

	Parameters
	----------
	args : Namespace
		Input arguments.
	recording_names : list
		List with the recording names.
	recording_samples : list
		List with the amount of retained fMRI samples per recording.

	Returns
	-------
	stim_features : float
		Stimulus features for the gameplay recordings of the training games.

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
			# Model each fMRI sample using the N stimulus feature samples up to
			# the fMRI sample of interest minus the hrf_delay (where N is
			# defined by the 'stimulus_window' variable)
			idx_end = sample - args.hrf_delay + 1
			idx_start = idx_end - args.stimulus_window
			f = f_all[idx_start:idx_end]
			stim_features.append(f.flatten())

	### Convert the aligned features to a numpy array ###
	stim_features = np.asarray(stim_features, dtype=np.float32)

	### Output ###
	return stim_features


def train_encoding(X_train, y_train):
	"""Train encoding models of fMRI responses to gameplay. The models consist
	of a ridge regression (with built-in cross-validation), that linearly maps
	the multimodal stimulus features (video, audio, controller actions, game
	events) onto the fMRI responses.

	The ridge penalty (alpha) is selected using five-fold cross-validation on
	contiguous, unshuffled folds of the training samples. The alpha with the
	highest R² (averaged across parcels and folds) is shared by all parcels,
	and the model is then fit on all training samples.

	https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.RidgeCV.html

	Parameters
	----------
	X_train : float
		Stimulus features for the gameplay recordings of the training games,
		used as regression predictors.
	y_train : float
		fMRI responses for the gameplay recordings of the training games, used
		as regression targets.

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
