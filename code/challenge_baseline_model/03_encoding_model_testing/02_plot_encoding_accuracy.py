"""Plot the prediction accuracy of the encoding models for Super Mario
All-Stars on glass brains: Pearson's r for each brain parcel, averaged across
subjects, and for each subject. Each title gives the mean across parcels (and
subjects).

Parameters
----------
modalities : list
	List of modalities used to train the encoding models.
project_dir : str
	Directory of the Algonauts 2027 folder.

"""

import argparse
import numpy as np
import os
from nilearn import plotting
from tqdm import tqdm
from nilearn.maskers import NiftiLabelsMasker
import matplotlib
from matplotlib import pyplot as plt

parser = argparse.ArgumentParser()
parser.add_argument('--modalities', type=str, nargs='+', default=['all'])
parser.add_argument('--project_dir', default='../algonauts_2027/', type=str)
args = parser.parse_args()


# =============================================================================
# Saving directory
# =============================================================================
save_dir = os.path.join(args.project_dir, 'results', 'encoding_accuracy_plots')

if os.path.isdir(save_dir) == False:
	os.makedirs(save_dir)


# =============================================================================
# Loop across modalities
# =============================================================================
for mod in tqdm(args.modalities):


# =============================================================================
# Load the prediction accuracy results
# =============================================================================
	data_dir = os.path.join(args.project_dir, 'results',
		'encoding_accuracy', 'encoding_accuracy_mariostars_modality-'+
		mod+'.npy')
	encoding_accuracy = np.load(data_dir, allow_pickle=True).item()


# =============================================================================
# Plot the subject-average prediction accuracy
# =============================================================================
	# Average across subjects. The mean over parcels, then over subjects, is
	# the prediction accuracy score (one test game)
	avg_encoding_accuracy = []
	mean_acc = []
	for val in encoding_accuracy.values():
		avg_encoding_accuracy.append(val)
		mean_acc.append(np.mean(val))
	avg_encoding_accuracy = np.mean(avg_encoding_accuracy, 0)
	mean_acc = np.round(np.mean(mean_acc), 4)

	# Load the CNeuroMod 2026 atlas in MNI152NLin2009cAsym space (template,
	# shared by all subjects)
	atlas_file = 'tpl-MNI152NLin2009cAsym_atlas-cneuromod2026_' + \
		'desc-1134Parcels_dseg.nii.gz'
	atlas_path = os.path.join(args.project_dir, 'data',
		'algonauts_2027.competitors', 'atlases', atlas_file)

	# Map the prediction accuracy onto a 3D brain atlas for plotting
	atlas_masker = NiftiLabelsMasker(labels_img=atlas_path)
	atlas_masker.fit()
	nii_file = atlas_masker.inverse_transform(avg_encoding_accuracy)

	# Plot the prediction accuracy
	out_file_name = 'encoding_accuracy_mariostars_sub-avg_modality-' + mod
	title = 'Prediction accuracy Super Mario All-Stars, sub-avg, modality-' + \
		mod + ', mean accuracy: ' + str(mean_acc)
	display = plotting.plot_glass_brain(
		stat_map_img=nii_file,
		display_mode="lyrz",
		colorbar=True,
		title=title,
		threshold='auto', # 'auto' --> gives bigger brain plots
		cmap='hot_r',
		vmin=0,
		vmax=0.5,
		plot_abs=False,
		symmetric_cbar=False
	)
	# Colorbar
	colorbar = display._cbar
	colorbar.set_label("Pearson's $r$", rotation=90, labelpad=12,
		fontsize=12)
	plotting.show()
	# Save
	display.savefig(os.path.join(save_dir, out_file_name), dpi=300)


# =============================================================================
# Plot the single-subject prediction accuracy
# =============================================================================
	for key, val in encoding_accuracy.items():

		# Load the subject's grey-matter-masked atlas
		atlas_file = key + \
			'_space-MNI152NLin2009cAsym_atlas-cneuromod2026_' + \
			'desc-1134Parcels_dseg.nii.gz'
		atlas_path = os.path.join(args.project_dir, 'data',
			'algonauts_2027.competitors', 'atlases', atlas_file)

		# Map the prediction accuracy onto a 3D brain atlas for plotting
		atlas_masker = NiftiLabelsMasker(labels_img=atlas_path)
		atlas_masker.fit()
		nii_file = atlas_masker.inverse_transform(val)

		# Plot the prediction accuracy
		mean_acc = np.round(np.mean(val), 4)
		out_file_name = 'encoding_accuracy_mariostars_' + key + \
			'_modality-' + mod
		title = 'Prediction accuracy Super Mario All-Stars, ' + key + \
			', modality-' + mod + ', mean accuracy: ' + str(mean_acc)
		display = plotting.plot_glass_brain(
			stat_map_img=nii_file,
			display_mode="lyrz",
			colorbar=True,
			title=title,
			threshold='auto', # 'auto' --> gives bigger brain plots
			cmap='hot_r',
			vmin=0,
			vmax=0.5,
			plot_abs=False,
			symmetric_cbar=False
		)
		# Colorbar
		colorbar = display._cbar
		colorbar.set_label("Pearson's $r$", rotation=90, labelpad=12,
			fontsize=12)
		plotting.show()
		# Save
		display.savefig(os.path.join(save_dir, out_file_name), dpi=300)
