"""Train the challenge baseline encoding model of one subject. The encoding
model uses ridge regression, a linear model, to predict the fMRI response of
each brain parcel from the prepared gameplay features (video, audio,
controller actions, and game events).

The encoding model is trained on all gameplay recordings of the three model
training games: Super Mario Bros., Super Mario Bros. 3, and Shinobi III (only
sub-01, sub-02, and sub-06 have recordings for Shinobi III).

The fMRI responses have one sample per fMRI sampling interval (repetition
time, TR = 1.49 s), i.e., one per fMRI volume. The feature extraction step
computed the features for the same intervals, following the TR grid of each
fMRI run.

Parameters
----------
subject : str
	Subject for which the encoding model is trained. The five challenge
	subjects are ['sub-01', 'sub-02', 'sub-03',
	'sub-05', 'sub-06'].
modality : str
	String indicating the stimulus feature modality used to train and test the
	encoding model. Available modalities are ['video', 'audio',
	'controller_actions', 'game_events', 'all'].
tr : float
	fMRI repetition time.
hrf_delay : int
	Number of TRs by which the most recent stimulus features precede the fMRI
	sample they predict. It accounts for the delay in the
	blood-oxygen-level-dependent (BOLD) response: the hemodynamic response
	function (HRF) typically peaks around 5 to 6 seconds after neural
	activity. For example, with an hrf_delay of 3, fMRI sample 20 is predicted
	from stimulus features up to sample 17, three TRs (4.47 s) earlier.
stimulus_window : int
	Number of consecutive TRs of stimulus features used to predict each fMRI
	sample, the most recent of which precedes it by hrf_delay TRs. For
	example, with a stimulus_window of 4 and an hrf_delay of 3, fMRI sample 20
	is predicted from stimulus samples 14, 15, 16, and 17. This applies to all
	modalities. A stimulus window never extends beyond its gameplay video, so
	the first (hrf_delay + stimulus_window - 1) fMRI samples of each video, six
	with the default values, are not used for training. A larger stimulus
	window increases compute time, since it increases the number of stimulus
	features used to train the encoding model.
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
# Load the fMRI responses for the model training games
# => regression training targets (y)
# =============================================================================
y_train, recording_names, recording_samples = load_fmri(args)


# =============================================================================
# Load the stimulus features for the model training games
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
