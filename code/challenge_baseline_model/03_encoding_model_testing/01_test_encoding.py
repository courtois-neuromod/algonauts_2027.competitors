"""Test the trained encoding models on Super Mario All-Stars. Testing includes
using the trained encoding models to predict fMRI responses for all Super Mario
All-Stars recordings, and then correlating (Pearson's r) these predictions with
the corresponding recorded fMRI responses.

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
	16, 17]. This applies to all modalities. Also note that a larger stimulus
	window will increase compute time, since it increases the amount of
	stimulus features used to train and test the fMRI encoding models.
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
# Load the fMRI sample number for Super Mario All-Stars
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
# Compute the encoding accuracy
# =============================================================================
	encoding_accuracy[sub] = {}

	# Append the fMRI responses for all Super Mario All-Stars recordings, while
	# removing the first (hrf_delay + stimulus_window - 1) samples of each
	# recording, whose stimulus window would start before the recording, and
	# the samples beyond the end of the fMRI run
	excluded_samples_start = args.hrf_delay + args.stimulus_window - 1
	y_test_array = []
	y_test_pred_array = []
	for key in y_test.keys():
		y_test_array.append(y_test[key][excluded_samples_start:])
		y_test_pred_array.append(fmri_test_pred[sub][key]\
			[excluded_samples_start:len(y_test[key])])
	y_test_array = np.concatenate(y_test_array, 0)
	y_test_pred_array = np.concatenate(y_test_pred_array, 0)

	# Correlate the recorded and and predicted fMRI responses at each parcel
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
# Save the encoding accuracy
# =============================================================================
save_dir = os.path.join(args.project_dir, 'results', 'encoding_accuracy')

if os.path.isdir(save_dir) == False:
	os.makedirs(save_dir)

file_name = 'encoding_accuracy_mariostars_modality-' + args.modality

np.save(os.path.join(save_dir, file_name), encoding_accuracy)
