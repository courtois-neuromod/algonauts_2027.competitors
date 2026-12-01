"""Test the trained encoding models on the in-distribution (ID) test game,
Super Mario All-Stars. For each subject, the encoding model predicts the fMRI
responses for all Super Mario All-Stars recordings. The predicted and measured
fMRI responses are concatenated across recordings, leaving out the first six
fMRI samples of each recording, which are not scored. Pearson's correlation
coefficient (r) is then calculated separately for each of the 1,134 brain
parcels.

Parameters
----------
subjects : list
	List of subjects used for testing.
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
	Use the value used for training.
stimulus_window : int
	Number of consecutive TRs of stimulus features used to predict each fMRI
	sample, the most recent of which precedes it by hrf_delay TRs. For
	example, with a stimulus_window of 4 and an hrf_delay of 3, fMRI sample 20
	is predicted from stimulus samples 14, 15, 16, and 17. This applies to all
	modalities. The first (hrf_delay + stimulus_window - 1) fMRI samples of
	each video, six with the default values, are not scored. A larger stimulus
	window increases compute time, since it increases the number of stimulus
	features. Use the value used for training.
project_dir : str
	Directory of the Algonauts 2027 folder.

"""

import os
import argparse
import numpy as np
from tqdm import tqdm
from scipy.stats import pearsonr

from test_encoding_utils import load_trained_model
from test_encoding_utils import load_fmri_samples
from test_encoding_utils import load_stimulus_features
from test_encoding_utils import load_fmri

parser = argparse.ArgumentParser()
parser.add_argument('--subjects', type=str, nargs='+', default=['sub-01', 'sub-02', 'sub-03', 'sub-05', 'sub-06'])
parser.add_argument('--modality', type=str, default='all')
parser.add_argument('--tr', type=float, default=1.49)
parser.add_argument('--hrf_delay', type=int, default=3)
parser.add_argument('--stimulus_window', type=int, default=4)
parser.add_argument('--project_dir', default='../algonauts_2027/', type=str)

args = parser.parse_args()

print('>>> Test encoding models <<<')
print('\nInput parameters:')
for key, val in vars(args).items():
	print('{:16} {}'.format(key, val))


# =============================================================================
# Loop over subjects
# =============================================================================
fmri_test_pred = {}
encoding_accuracy = {}

for sub in tqdm(args.subjects):


# =============================================================================
# Load the trained encoding model
# =============================================================================
	model = load_trained_model(args, sub)


# =============================================================================
# Load the number of fMRI samples of each Super Mario All-Stars recording
# =============================================================================
	fmri_samples = load_fmri_samples(args, sub)


# =============================================================================
# Load the stimulus features for Super Mario All-Stars
# => regression testing predictors (X)
# =============================================================================
	X_test = load_stimulus_features(args, sub, fmri_samples)


# =============================================================================
# Predict the fMRI responses for Super Mario All-Stars
# =============================================================================
	fmri_test_pred[sub] = {}
	for key, val in X_test.items():
		fmri_test_pred[sub][key] = model.predict(val).astype(np.float32)


# =============================================================================
# Load the ground truth fMRI responses for Super Mario All-Stars
# => regression testing targets (y_test)
# =============================================================================
	y_test = load_fmri(args, sub, fmri_samples)


# =============================================================================
# Compute the prediction accuracy
# =============================================================================
	encoding_accuracy[sub] = {}

	# Concatenate the measured and predicted fMRI responses across all Super
	# Mario All-Stars recordings, leaving out the first (hrf_delay +
	# stimulus_window - 1) samples of each recording, which are not scored,
	# and any samples after the end of its fMRI run
	excluded_samples_start = args.hrf_delay + args.stimulus_window - 1
	y_test_array = []
	y_test_pred_array = []
	for key in y_test.keys():
		y_test_array.append(y_test[key][excluded_samples_start:])
		y_test_pred_array.append(fmri_test_pred[sub][key]\
			[excluded_samples_start:len(y_test[key])])
	y_test_array = np.concatenate(y_test_array, 0)
	y_test_pred_array = np.concatenate(y_test_pred_array, 0)

	# Pearson's r between the measured and predicted fMRI responses, for each
	# of the 1,134 brain parcels
	correlation = np.zeros((y_test_array.shape[1]), dtype=np.float32)
	for p in range(len(correlation)):
		correlation[p] = pearsonr(y_test_array[:,p], y_test_pred_array[:,p])[0]
	encoding_accuracy[sub] = correlation


# =============================================================================
# Save the predicted fMRI responses
# =============================================================================
save_dir = os.path.join(args.project_dir, 'results', 'encoding_predictions')

if os.path.isdir(save_dir) == False:
	os.makedirs(save_dir)

file_name = 'encoding_predictions_mariostars_modality-' + args.modality

np.save(os.path.join(save_dir, file_name), fmri_test_pred)


# =============================================================================
# Save the prediction accuracy
# =============================================================================
save_dir = os.path.join(args.project_dir, 'results', 'encoding_accuracy')

if os.path.isdir(save_dir) == False:
	os.makedirs(save_dir)

file_name = 'encoding_accuracy_mariostars_modality-' + args.modality

np.save(os.path.join(save_dir, file_name), encoding_accuracy)
