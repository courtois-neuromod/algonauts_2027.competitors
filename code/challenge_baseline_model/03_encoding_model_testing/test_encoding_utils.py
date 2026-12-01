import os
import glob
import re
from pathlib import Path

import numpy as np
import h5py
import pandas as pd
from sklearn.linear_model import Ridge


def load_trained_model(args, subject):
	"""Load the trained encoding model.

	Parameters
	----------
	args : Namespace
		Input arguments.
	subject : str
		Used subject.

	Returns
	-------
	model : object
		Trained ridge regression model.

	"""

	### Load the trained encoding model weights ###
	data_dir = os.path.join(args.project_dir, 'results',
		'trained_encoding_models', 'trained_encoding_model_'+subject+
		'_modality-'+args.modality+'.npy')
	model_weights = np.load(data_dir, allow_pickle=True).item()

	### Initialize a Ridge regression object ###
	model = Ridge()

	### Add the trained weights to the Ridge regression object ###
	model.coef_ = model_weights['coef_']
	model.intercept_ = model_weights['intercept_']
	model.n_features_in_ = model_weights['n_features_in_']

	### Output ###
	return model


def load_fmri_samples(args, subject):
	"""Load the number of fMRI samples to predict for each Super Mario
	All-Stars recording.

	The number of time points for each recording is read from the submission
	template (mariostars/fmri/submission_template.tsv), the same file that
	challenge participants use to format their submissions. These time points
	are the TRs that lie completely within the gameplay video: in run TR
	indices, from ceil(onset / TR) up to floor((onset + duration) / TR), end
	excluded.

	The Repetition row of each video in the events table gives its onset and
	duration within the fMRI run. From these, the function finds the fMRI run
	and the first fMRI sample of each recording, so that the measured fMRI
	responses can be located, and checks that the number of samples matches
	the submission template.

	Parameters
	----------
	args : Namespace
		Input arguments.
	subject : str
		Used subject.

	Returns
	-------
	fmri_samples : dict
		For each Super Mario All-Stars recording: the number of fMRI samples,
		the fMRI run, and the first fMRI sample within the run.

	"""

	### Load the fMRI sample number of each recording ###
	template = pd.read_csv(os.path.join(args.project_dir, 'data',
		'algonauts_2027.competitors', 'mariostars', 'fmri',
		'submission_template.tsv'), sep='\t')
	template = template[template['subject'] == subject]
	samples = dict(zip(template['recording_id'], template['n_rows']))

	### Locate each recording within its fMRI run ###
	events_files = sorted(glob.glob(os.path.join(args.project_dir, 'data',
		'algonauts_2027.competitors', 'mariostars', 'gamelogs', subject,
		'ses-*', 'game_events', '*_desc-annotated_events.tsv')))
	location = {}
	for events_file in events_files:
		# fMRI run name, e.g., 'ses-001_run-01'
		run_name = '_'.join(re.search(r'(ses-\d+)_task-\w+?_(run-\d+)',
			events_file).groups())
		events = pd.read_csv(events_file, sep='\t')
		repetitions = events[events['trial_type'] == 'Repetition']
		for rep in repetitions.itertuples():
			# Skip repetitions without a recording
			if str(rep.stim_file) == 'Missing File':
				continue
			first_tr = int(np.ceil(rep.onset / args.tr))
			last_tr = int(np.floor((rep.onset + rep.duration) / args.tr))
			location[Path(str(rep.stim_file)).stem] = (run_name, first_tr,
				last_tr - first_tr)

	### Combine and check ###
	fmri_samples = {}
	for recording, n_samples in samples.items():
		if recording not in location:
			raise ValueError(f'{recording}: in the submission template, but '
				'not in the events tables.')
		run_name, first_tr, n_events = location[recording]
		if n_events != n_samples:
			raise ValueError(f'{recording}: {n_samples} fMRI samples in the '
				f'submission template, but {n_events} from the events table.')
		fmri_samples[recording] = {
			'samples': int(n_samples),
			'run': run_name,
			'first_tr': first_tr,
			}

	### Output ###
	return fmri_samples


def load_stimulus_features(args, subject, fmri_samples):
	"""Load the stimulus features for the Super Mario All-Stars recordings,
	and prepare them in the right format for predicting fMRI responses.

	Parameters
	----------
	args : Namespace
		Input arguments.
	subject : str
		Used subject.
	fmri_samples : dict
		Number of fMRI samples, fMRI run, and first fMRI sample of each Super
		Mario All-Stars recording.

	Returns
	-------
	stimulus_features : dict
		Stimulus features for the Super Mario All-Stars recordings.

	"""

	### Load the prepared stimulus features ###
	# The modalities are loaded in alphabetical order, which is the order in
	# which they are concatenated within each TR
	features = {}
	for mod in ['audio', 'controller_actions', 'game_events', 'video']:
		if args.modality == mod or args.modality == 'all':
			stimuli_dir = os.path.join(args.project_dir, 'results',
				'stimulus_features', 'prepared', subject, mod,
				'features_test.npy')
			features[mod] = np.load(stimuli_dir, allow_pickle=True).item()

	### Empty features variable ###
	stimulus_features = {}

	### Loop over Super Mario All-Stars recordings ###
	for rec, val in fmri_samples.items():
		stim_features_rec = []

		### Concatenate the stimulus features of all modalities ###
		f_all = np.concatenate([features[mod][rec] for mod in features.keys()],
			1)

		### Loop over fMRI samples ###
		for s in range(val['samples']):
			# Predict each fMRI sample from stimulus_window TRs of features,
			# the most recent of which precedes it by hrf_delay TRs. The first
			# samples of each video have no complete stimulus window: they are
			# predicted from the first stimulus_window TRs and are not scored
			if s < (args.stimulus_window + args.hrf_delay):
				idx_start = 0
				idx_end = idx_start + args.stimulus_window
			else:
				idx_start = s - args.hrf_delay - args.stimulus_window + 1
				idx_end = idx_start + args.stimulus_window
			f = f_all[idx_start:idx_end]
			stim_features_rec.append(f.flatten())

		### Format the stimulus features ###
		stimulus_features[rec] = np.asarray(stim_features_rec,
			dtype=np.float32)

	### Output ###
	return stimulus_features


def load_fmri(args, subject, fmri_samples):
	"""Load and format the recorded fMRI responses for the Super Mario
	All-Stars recordings.

	Parameters
	----------
	args : Namespace
		Input arguments.
	subject : str
		Used subject.
	fmri_samples : dict
		Number of fMRI samples, fMRI run, and first fMRI sample of each Super
		Mario All-Stars recording.

	Returns
	-------
	fmri : dict
		Dictionary containing the fMRI responses for the Super Mario All-Stars
		recordings.

	"""

	### Load the fMRI responses ###
	fmri_file = subject + '_task-mariostars_space-MNI152NLin2009cAsym_' + \
		'atlas-cneuromod2026_desc-1134Parcels_timeseries.h5'
	fmri_dir = os.path.join(args.project_dir, 'data', 'algonauts_2027.admin',
		'mariostars', 'fmri', fmri_file)
	fmri_all = h5py.File(fmri_dir, 'r')

	### Extract the fMRI responses of each recording ###
	# If a video extends beyond the end of its fMRI run, only the recorded
	# samples are kept
	fmri = {}
	for key, val in fmri_samples.items():
		if val['run'] in fmri_all:
			fmri[key] = fmri_all[val['run']][
				val['first_tr']:val['first_tr']+val['samples']]

	### Output ###
	return fmri
