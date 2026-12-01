"""Train encoding models of fMRI responses to video game play. The models
consist of a ridge regression that linearly maps the prepared multimodal
features (video, audio, controller actions, game events) onto the fMRI
responses.

The models are trained using stimulus features and fMRI responses for all
gameplay recordings of the three model training games: Super Mario Bros.,
Super Mario Bros. 3 and Shinobi III (not all subjects played Shinobi III).

The fMRI volumes were acquired with a repetition time (TR) of 1.49 seconds
(i.e., one volume was acquired every 1.49 seconds). To allow for pairing
between stimulus features and fMRI data, in the feature extraction step we also
divided the stimulus features into chunks of 1.49 seconds, following the TR
grid of each fMRI run.

Parameters
----------
subject : str
	String indicating the subject for which the encoding model is trained and
	tested. The five challenge subjects are ['sub-01', 'sub-02', 'sub-03',
	'sub-05', 'sub-06'].
modality : str
	String indicating the stimulus feature modality used to train and test the
	encoding model. Available modalities are ['video', 'audio',
	'controller_actions', 'game_events', 'all'].
tr : float
	fMRI repetition time.
hrf_delay : int
	fMRI detects the BOLD (Blood Oxygen Level Dependent) response, a signal
	that reflects changes in blood oxygenation levels in response to activity
	in the brain. Blood flow increases to a given brain region in response to
	its activity. This vascular response, which follows the hemodynamic
	response function (HRF), takes time. Typically, the HRF peaks around 5–6
	seconds after a neural event: this delay reflects the time needed for blood
	oxygenation changes to propagate and for the fMRI signal to capture them.
	Therefore, this parameter introduces a delay between stimulus chunks and
	fMRI samples for a better correspondence between input stimuli and the
	brain response. For example, with a hrf_delay of 3, if the fMRI sample of
	interest is 20, the corresponding stimulus sample will be 17.
stimulus_window : int
	Integer indicating how many stimulus feature samples are used to model each
	fMRI sample, starting from the stimulus sample corresponding to the fMRI
	sample of interest, minus the hrf_delay, and going back in time. For
	example, with a 'stimulus_window' of 4 and a 'hrf_delay' of 3, if the fMRI
	sample of interest is 20, it will be modeled with stimulus samples [14, 15,
	16, 17]. This applies to all modalities. Since the stimulus windows never
	extend beyond a gameplay recording, the first (hrf_delay + stimulus_window
	- 1) fMRI samples of each recording are excluded from model training. Also
	note that a larger stimulus window will increase compute time, since it
	increases the amount of stimulus features used to train and test the fMRI
	encoding models.
project_dir : str
	Directory of the Algonauts 2027 folder.

"""

import os
import argparse
import numpy as np

from train_encoding_utils import load_fmri
from train_encoding_utils import load_stimulus_features
from train_encoding_utils import train_encoding

parser = argparse.ArgumentParser()
parser.add_argument('--subject', type=str, default='sub-01') # 'sub-01' 'sub-02' 'sub-03' 'sub-05' 'sub-06'
parser.add_argument('--modality', type=str, default='all') # 'video' 'audio' 'controller_actions' 'game_events' 'all'
parser.add_argument('--tr', type=float, default=1.49)
parser.add_argument('--hrf_delay', type=int, default=3)
parser.add_argument('--stimulus_window', type=int, default=4)
parser.add_argument('--project_dir', default='../algonauts_2027/', type=str)

args = parser.parse_args()

print('>>> Train encoding models <<<')
print('\nInput parameters:')
for key, val in vars(args).items():
	print('{:16} {}'.format(key, val))


# =============================================================================
# Load the fMRI responses for Mario, Mario 3 and Shinobi
# => regression training targets (y)
# =============================================================================
y_train, recording_names, recording_samples = load_fmri(args)


# =============================================================================
# Load the stimulus features for Mario, Mario 3 and Shinobi
# => regression training predictors (X)
# =============================================================================
X_train = load_stimulus_features(args, recording_names, recording_samples)


# =============================================================================
# Train the regression-based encoding model
# =============================================================================
model = train_encoding(X_train, y_train)


# =============================================================================
# Save the trained encoding model weights
# =============================================================================
modalities = ['audio', 'controller_actions', 'game_events', 'video']
if args.modality != 'all':
	modalities = [args.modality]
feature_dimensions = {'audio': 10, 'controller_actions': 8,
	'game_events': 385, 'video': 100}

# Saved in the format of the Dev Kit tutorial data: float32 weights, and the
# selected ridge penalty (shared by all parcels) repeated for every parcel
trained_model = {
	'coef_': model.coef_.astype(np.float32),
	'intercept_': np.asarray(model.intercept_, dtype=np.float32),
	'n_features_in_': int(model.n_features_in_),
	'alpha': np.full(model.coef_.shape[0], model.alpha_, dtype=np.float32),
	'alpha_mode': 'shared',
	'modalities': modalities,
	'feature_dimensions': {mod: feature_dimensions[mod] for mod in modalities},
	'hrf_delay': args.hrf_delay,
	'stimulus_window': args.stimulus_window,
	'tr': args.tr,
	}

save_dir = os.path.join(args.project_dir, 'results', 'trained_encoding_models')

if os.path.isdir(save_dir) == False:
	os.makedirs(save_dir)

file_name = 'trained_encoding_model_' + args.subject + '_modality-' + \
	args.modality

np.save(os.path.join(save_dir, file_name), trained_model)
