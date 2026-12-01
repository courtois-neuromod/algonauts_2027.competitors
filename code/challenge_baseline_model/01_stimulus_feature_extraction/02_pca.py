"""Prepare the stimulus features of one subject for encoding model training:
project the video and audio features onto their first principal components
(PCA), and scale the controller action and game event features.

The video and audio features are z-scored and projected onto their first 100
(video) or 10 (audio) principal components, which are then z-scored. The
controller action and game event features keep all their columns. They are
sparse, so z-scoring each column would turn rare events into large spikes.
Instead, all columns of a block (the 8 controller actions, or the 384
embedding dimensions of the game events) are divided by one shared scale,
sqrt(sum of column variances / rank), where the rank is the number of
independent directions in which the block varies. The 385th game event
feature (the sum of the event weights) is z-scored separately.

All parameters are estimated on the recordings of the model training games
(Super Mario Bros., Super Mario Bros. 3, and Shinobi III), and then applied
unchanged to the recordings of the in-distribution (ID) test game (Super Mario
All-Stars).

Parameters
----------
subject : str
	Subject for which the stimulus features are prepared.
modality : str
	Whether to prepare 'video', 'audio', 'controller_actions', or
	'game_events' features.
train : int
	If 1, prepare the stimulus features of the model training games.
test : int
	If 1, prepare the stimulus features of the ID test game.
project_dir : str
	Directory of the Algonauts 2027 folder.

"""

import argparse
import os
import numpy as np
import random
from tqdm import tqdm
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

parser = argparse.ArgumentParser()
parser.add_argument('--subject', type=str, default='sub-01')
parser.add_argument('--modality', type=str, default='video')
parser.add_argument('--train', type=int, default=1)
parser.add_argument('--test', type=int, default=1)
parser.add_argument('--project_dir', default='../algonauts_2027/', type=str)
args = parser.parse_args()

print('>>> Stimulus features PCA <<<')
print('\nInput parameters:')
for key, val in vars(args).items():
	print('{:16} {}'.format(key, val))

# Set random seed for reproducible results
seed = 42
np.random.seed(seed)
random.seed(seed)

# =============================================================================
# Output directory
# =============================================================================
save_dir = os.path.join(args.project_dir, 'results', 'stimulus_features',
	'prepared', args.subject, args.modality)

if os.path.isdir(save_dir) == False:
	os.makedirs(save_dir)


# =============================================================================
# Prepare the stimulus features of the model training games
# =============================================================================
if args.train == 1:

	# Get stimulus features directories (the subject's model training games)
	stimuli_list = []
	base_dir = os.path.join(args.project_dir, 'results', 'stimulus_features',
		'raw', args.subject)
	train_games = ['mario', 'mario3', 'shinobi']
	for game in train_games:
		stim_dir = os.path.join(base_dir, game, args.modality, 'features.npy')
		# Only sub-01, sub-02, and sub-06 have recordings for Shinobi III
		if os.path.isfile(stim_dir):
			stimuli_list.append(stim_dir)

	# Load the stimulus features for the model training games (recordings in
	# alphabetical order within each game)
	features = []
	recordings = []
	chunks_per_recording = []
	for stim_dir in tqdm(stimuli_list):
		data = np.load(stim_dir, allow_pickle=True).item()
		for recording in sorted(data.keys()):
			features.append(data[recording])
			chunks_per_recording.append(len(data[recording]))
			recordings.append(recording)
		del data
	features = np.concatenate(features, 0)

	if args.modality in ['video', 'audio']:

		# z-score the features
		scaler = StandardScaler()
		scaler.fit(features)
		features = scaler.transform(features)
		# Save the z-score parameters
		scaler_param = {}
		scaler_param['mean_'] = scaler.mean_
		scaler_param['scale_'] = scaler.scale_
		scaler_param['var_'] = scaler.var_
		np.save(os.path.join(save_dir, 'scaler_param.npy'), scaler_param)
		del scaler, scaler_param

		# Downsample the features using PCA
		if args.modality == 'audio':
			n_components = 10
		else:
			n_components = 100
		pca = PCA(n_components=n_components, random_state=seed)
		pca.fit(features)
		features = pca.transform(features)
		# Save the PCA parameters
		pca_param = {}
		pca_param['components_'] = pca.components_
		pca_param['explained_variance_'] = pca.explained_variance_
		pca_param['explained_variance_ratio_'] = pca.explained_variance_ratio_
		pca_param['singular_values_'] = pca.singular_values_
		pca_param['mean_'] = pca.mean_
		np.save(os.path.join(save_dir, 'pca_param.npy'), pca_param)
		del pca, pca_param

		# z-score the principal components
		scaler = StandardScaler()
		scaler.fit(features)
		features = scaler.transform(features)
		# Save the z-score parameters
		scaler_param = {}
		scaler_param['mean_'] = scaler.mean_
		scaler_param['scale_'] = scaler.scale_
		scaler_param['var_'] = scaler.var_
		np.save(os.path.join(save_dir, 'scaler_pca_param.npy'), scaler_param)
		del scaler, scaler_param

	elif args.modality in ['controller_actions', 'game_events']:

		# Select the block divided by one shared scale (for the game events,
		# the 384 embedding columns without the summed event activity)
		if args.modality == 'controller_actions':
			block = features.astype(np.float64)
		else:
			block = features[:,:-1].astype(np.float64)

		# Rank of the block: number of independent directions in which the
		# centered block varies
		block -= block.mean(0)
		singular_values = np.linalg.svd(block, compute_uv=False)
		rank = np.sum(singular_values > 1e-5 * singular_values[0])

		# Shared scale of the block
		scale_param = {}
		scale_param['rank_'] = rank
		scale_param['scale_'] = np.sqrt(block.var(0).sum() / rank)
		del block

		# Scale the features (without subtracting the mean, so that absent
		# events remain zero)
		if args.modality == 'controller_actions':
			features = features / scale_param['scale_']
		else:
			# z-score the summed event activity separately
			scaler = StandardScaler()
			scaler.fit(features[:,-1:])
			scale_param['activity_mean_'] = scaler.mean_
			scale_param['activity_scale_'] = scaler.scale_
			scale_param['activity_var_'] = scaler.var_
			features = np.append(features[:,:-1] / scale_param['scale_'],
				scaler.transform(features[:,-1:]), 1)
			del scaler
		# Save the scaling parameters
		np.save(os.path.join(save_dir, 'scale_param.npy'), scale_param)
		del scale_param

	# Convert the features to float32
	features = features.astype(np.float32)

	# Reshape the features into individual recordings
	features_train = {}
	count = 0
	for r, recording in enumerate(recordings):
		chunks = chunks_per_recording[r]
		features_train[recording] = features[count:count+chunks]
		count += chunks
	del features

	# Save the train features
	data = np.save(os.path.join(save_dir, 'features_train.npy'),
		features_train)
	del features_train


# =============================================================================
# Prepare the stimulus features of the ID test game (Super Mario All-Stars)
# =============================================================================
if args.test == 1:

	# Load the stimulus features for the ID test game
	stim_dir = os.path.join(args.project_dir, 'results', 'stimulus_features',
		'raw', args.subject, 'mariostars', args.modality, 'features.npy')
	data = np.load(stim_dir, allow_pickle=True).item()
	features = []
	recordings = []
	chunks_per_recording = []
	for recording in tqdm(sorted(data.keys())):
		features.append(data[recording])
		chunks_per_recording.append(len(data[recording]))
		recordings.append(recording)
	del data
	features = np.concatenate(features, 0)

	if args.modality in ['video', 'audio']:

		# z-score the features
		scaler_param = np.load(os.path.join(save_dir, 'scaler_param.npy'),
			allow_pickle=True).item()
		scaler = StandardScaler()
		scaler.mean_ = scaler_param['mean_']
		scaler.scale_ = scaler_param['scale_']
		scaler.var_ = scaler_param['var_']
		features = scaler.transform(features)
		del scaler, scaler_param

		# Downsample the features using PCA
		pca_param = np.load(os.path.join(save_dir, 'pca_param.npy'),
			allow_pickle=True).item()
		if args.modality == 'audio':
			n_components = 10
		else:
			n_components = 100
		pca = PCA(n_components=n_components, random_state=seed)
		pca.components_ = pca_param['components_']
		pca.explained_variance_ = pca_param['explained_variance_']
		pca.explained_variance_ratio_ = pca_param['explained_variance_ratio_']
		pca.singular_values_ = pca_param['singular_values_']
		pca.mean_ = pca_param['mean_']
		features = pca.transform(features)
		del pca, pca_param

		# z-score the principal components
		scaler_param = np.load(os.path.join(save_dir, 'scaler_pca_param.npy'),
			allow_pickle=True).item()
		scaler = StandardScaler()
		scaler.mean_ = scaler_param['mean_']
		scaler.scale_ = scaler_param['scale_']
		scaler.var_ = scaler_param['var_']
		features = scaler.transform(features)
		del scaler, scaler_param

	elif args.modality in ['controller_actions', 'game_events']:

		# Scale the features
		scale_param = np.load(os.path.join(save_dir, 'scale_param.npy'),
			allow_pickle=True).item()
		if args.modality == 'controller_actions':
			features = features / scale_param['scale_']
		else:
			features = np.append(features[:,:-1] / scale_param['scale_'],
				(features[:,-1:] - scale_param['activity_mean_']) /
				scale_param['activity_scale_'], 1)
		del scale_param

	# Convert the features to float32
	features = features.astype(np.float32)

	# Reshape the features into individual recordings
	features_test = {}
	count = 0
	for r, recording in enumerate(recordings):
		chunks = chunks_per_recording[r]
		features_test[recording] = features[count:count+chunks]
		count += chunks
	del features

	# Save the features
	data = np.save(os.path.join(save_dir, 'features_test.npy'), features_test)
	del features_test
