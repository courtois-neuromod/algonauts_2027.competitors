# The Algonauts Project 2027 Challenge

This GitHub repository contains data for the Algonauts Project 2027 challenge. If you experience problems with the data, please get it touch with the Algonauts Team at (algonauts.mit@gmail.com).


## 🔍 Overview

### The Algonauts Project

The [Algonauts Project](https://algonautsproject.com/), first launched in 2019, is on a mission to bring biological and machine intelligence researchers together on a common platform to exchange ideas and pioneer the intelligence frontier. Inspired by the astronauts' exploration of space, "algonauts" explore biological and artificial intelligence with state-of-the-art algorithmic tools, thus advancing both fields.


### The 2027 challenge

Understanding how the brain weaves together perception and action is a central goal of computational neuroscience, yet computational models of the brain are mostly built to predict neural responses to passive perception. These models are typically based on deep learning architectures that use language, visual or audio inputs to predict neural responses, effectively modeling how the brain encodes these stimuli. 

To advance brain modeling of joint perception and action, we introduce the 2027 edition of the Algonauts Project challenge, *How the Human Brain Makes Sense of Video Games* (https://algonautsproject.com/2027/). This challenge brings together researchers of artificial and biological intelligence to model human brain activity during videogame play. In collaboration with the Courtois Project on Neuronal Modelling ([CNeuroMod](https://docs.cneuromod.ca/)), we provide over 190 hours of functional magnetic resonance imaging (fMRI) responses from five subjects who played videogames inside the scanner. To model the brain's response to gaming, we also provide audio-visual videos of their gameplay, controller actions (i.e., button presses), and game event annotations (e.g., loss of life, rewards).  

In this training dataset, corresponding brain and gaming data are provided for three different games. Gaming data are also provided for a fourth game whose corresponding brain data is witheld for the duration of the challenge, to help competitors test their models beyond the training distribution. Final models will be tested on both in-distribution and out-of-distribution games, with the final ranking determined solely by the models’ out-of-distribution prediction accuracy. 

Open to all, this challenge provides transparent, directly comparable results through public leaderboards. A session at the 2027 Cognitive Computational Neuroscience (CCN) conference that will take place in Edinburgh (UK, July  2027) will feature the winning models. For more details on the 2027 challenge, you can visit the website, read the paper, or watch this video.

*TODO: insert links to the algonauts website / preprint / video*


### Challenge phases

The challenge consists of three phases:
* **Model building phase (TODO: X months, December 14 2026 - ?? ? 2027):** Participants will train and validate their encoding models using gameplay movies, timed actions (button presses) and game annotations (e.g., loss of life, enemy presence, rewards) and their corresponding fMRI responses for three videogames: Super Mario Bros (NES, 22 levels), Super Mario Bros 3 (NES; 80 levels) and the 1993 arcade/console game Shinobi III: Return of the Ninja Master (Sega Genesis; three levels). For model testing, we also provide the gameplay movies, actions and annotations for Super Mario All-Stars (SMB remake, SNES; 22 levels, the same as Mario Bros), while witholding the corresponding fMRI responses to those gameplays. Super Mario All-Stars is a visually enhanced remake of Super Mario Bros with updated graphics that preserves the original levels and basic actions. Challenge participants can test their encoding models by submitting predicted fMRI responses for Super Mario All-Stars (unlimited submissions).
* **Model selection phase (TODO: 1 week, XXXX X 2027 - XXXX X 2027):** The winning models will be selected based on how accuractly they predict fMRI responses to four out-of-distribution (OOD) games that differ from the training set games in different ways. Out-of-distribution (OOD) gameplay movies, actions and annotations will be provided, while the corresponding fMRI responses will be withheld. The nature of the OOD games will be revealed at the beginning of the model selection phase. Participants can submit their encoding model's predicted fMRI responses to the OOD gameplays to Codabench (maximum ten submissions).
* **Post-Challenge phase (TODO: indefinite, from XXXX XX 2027):** Once the challenge is over, we will open an indefinite post-challenge phase that provides a public benchmark. This benchmark will consist of two separate leaderboards that will rank encoding models based on their fMRI predictions for in-distribution Super Mario All-Stars and out-of-distribution OOD games, respectively.

### Challenge development kit

To facilitate participation, we provide a [development kit](TODO: insert link) in Python which accompanies users through the challenge process in four steps:
1. Familiarizing with the challenge data.
2. Extracting the stimulus features used to train and validate an fMRI encoding model.
3. Training and validating an fMRI encoding model.
4. Preparing the predicted fMRI responses for the test stimuli in the correct format to submit to [Codabench](TODO: insert link).

You can run this tutorial either on Colab, or in a Jupyter Notebook.

### Challenge Rules

1. Challenge participants can use any encoding model derived from any source and trained on any type of data. However, using recorded brain responses for Super Mario All-Stars or the OOD gameplays is prohibited.
2. Challenge participants can make an unlimited number of submissions during the model building phase, and a maximum of ten submissions during the model selection phase. Each challenge participant can only compete using one account. Creating multiple accounts to increase the number of possible submissions will result in disqualification to the challenge.
3. The winning models will be determined based on their performance in predicting fMRI responses for the OOD games during the model selection phase.
4. To promote open science, challenge participants who wish to be considered for the winners selection will need to submit a short report (~4-8 pages) describing their encoding algorithm to a preprint server (e.g. arXiv, bioRxiv), and send the PDF or preprint link to the Organizers by filling out [this form](TODO: insert link). You must submit the challenge report by the challenge report submission deadline to be considered for the evaluation of the challenge outcome. While all reports are encouraged to link to their code (e.g. GitHub), the top-3 performing teams are required to make their code openly available. Participants that do not make their approach open and transparent cannot be considered. Along with monetary prizes, the top-3 performing teams will be invited to present their encoding models during a talk at the [Cognitive Computational Neuroscience (CCN)](https://2027.ccneuro.org/) conference held in Edinburgh (UK) in July 2027.


### Challenge resources

*TODO: replace 2025 hyperlinks w 2027 links*
- [Website](https://algonautsproject.com/)
- [Paper](https://doi.org/10.48550/arXiv.2501.00504)
- [Data](https://forms.gle/kmgYdxR92H4nUBfH7)
- [Challenge Development Kit Tutorial](https://colab.research.google.com/drive/1fop0zvaLBLBagvJRC-HDqGDSgQElNWZB?usp=sharing)
- [Codabench Challenge Submission Page](https://www.codabench.org/competitions/4313/)
- [Post-challenge indefinite in-distribution benchmark](https://www.codabench.org/competitions/9482/)
- [Post-challenge indefinite out-of-distribution benchmark](https://www.codabench.org/competitions/9483/)
- [Challenge Overview Video](https://youtu.be/KvLDpsIO2eg)
- [Development Kit Tutorial Walkthrough Video](https://youtu.be/S_RxMiLUZ_w)
- [Codabench Submission Walkthrough Video](https://youtu.be/w7zpnoKtusE)
- [CNeuroMod](https://www.cneuromod.ca/)


## The Algonauts 2027 dataset

Subjects from the Courtois Project on Neuronal Modelling [(CNeuroMod)](https://docs.cneuromod.ca/) played four retro video games while undergoing fMRI: the 1993 arcade/console game [Shinobi III: Return of the Ninja Master (Sega Genesis)](shinobi/), [Super Mario Bros. (NES)](mario/), [Super Mario Bros. 3 (NES)](mario3/) and [Super Mario All-Stars (SNES)](mariostars/).


### Dataset overview

Each game uses the same folder layout, file names and file formats. Information specific to a game (video size, frame rate, extra information fields) is detailed in its own README.

A **session** is one visit to the MRI scanner. A **run** is one continuous acquisition of fMRI data, with multiple runs separated by short breaks typically acquired per session. A **repetition** is one stretch of gameplay for one game level, with several repetitions acquired within a run. Each run's repetitions are listed in a desc-annotated_events.tsv file that specifies their onset and duration within the run, along with button presses and other timestamped game events and game states. 

Each **repetition** also has three corresponding files that share the same root name: a gameplay video (.mp4), a summary of game metrics (.json), and a set of low level audio and visual features (.npy). File root names carry the subject (`sub-`), the session (`ses-`), the run (`run-`), the game level (`level-`) and the repetition (`rep-`). `rep-` counts the number of times a specific game level was repeated within the session, starting from `000`.

FMRI data are saved as **BOLD timeseries** organized per run, and saved as a single HDF5 file per game per subject. 


```
<game>/
├── fmri/                                        parcellated BOLD, one file per subject
│   └── sub-XX_task-<game>_space-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels_timeseries.h5
└── gamelogs/
    ├── task-<game>_events.json                  description of the columns and of every label
    └── sub-XX/ses-XXX/
        ├── game_events/                         one file per run
        │   └── sub-XX_ses-XXX_task-<game>_run-XX_desc-annotated_events.tsv
        └── game_replays/                        three files per repetition
            ├── sub-XX_ses-XXX_task-<game>_run-XX_level-XX_rep-XXX_recording.mp4
            ├── sub-XX_ses-XXX_task-<game>_run-XX_level-XX_rep-XXX_lowlevel.npy
            └── sub-XX_ses-XXX_task-<game>_run-XX_level-XX_rep-XXX_summary.json
```


### File types

#### Parcellated BOLD (`fmri/*.h5`)

FMRI responses were normalized to the Montreal Neurologcal Institute (MNI) spatial template ([Brett et al., 2002](https://doi.org/10.1038/nrn756)) before applying spatial smoothing (5 mm), high-pass filtering, regression of motion, white matter, cerebrospinal fluid and global signals (24 parameters), and z-scoring. 

Signal was masked with a subject-specific grey matter mask and assigned to the 1,134 brain parcels of the `cneuromod2026` atlas by averaging signal within parcel. This atlas combines 996 cortical parcels ([Schaefer et al., 2018](https://doi.org/10.1093/cercor/bhx179)), 50 subcortical parcels ([Tian 2020](https://doi.org/10.1038/s41593-020-00711-6)) and 88 cerebellar parcels ([Nettekoven 2024](https://doi.org/10.5281/zenodo.12976154)), providing full grey matter coverage at a high spatial resolution. The `cneuromod2026` atlas image and a corresponding table of parcel names are in [`atlases/`](atlases/). 

Each run of fMRI signal is saved as a 2D array of shape `(N samples, 1,134 parcels)` named `ses-XXX_run-XX` in a `.h5` file (one HDF5 file per game for each subject). The 2D fMRI timeseries match the run-specific desc-annotated_events.tsv files one to one. The fMRI responses were collected with a repetition time (TR) of 1.49 seconds, meaning that one fMRI sample was recorded every 1.49 seconds worth of game playing. The number of samples varies from run to run depending on duration. 

```python
import h5py
with h5py.File("mario/fmri/sub-01_task-mario_space-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels_timeseries.h5") as f:
    bold = f["ses-001_run-01"][:]      # (volumes, 1134)
```

#### Repetition summaries (`game_replays/*_summary.json`)

One JSON file per repetition. The fields listed here are common to the four games; each game adds its own (score, hits, enemies defeated, etc.), listed in its README.

| Field | Meaning |
|---|---|
| `Subject`, `Session`, `Run` | Labels of the subject, session and run, e.g. `sub-01`, `ses-002`, `run-01`. |
| `Level` | The level played, as in the file name. |
| `MP4File` | Path of the repetition's video; the same value as `stim_file` on its `Repetition` row. |
| `IndexInRun` | Position of the repetition among those of its run that have a recording, from 0. |
| `IndexGlobal`, `IndexLevel` | Position among all the repetitions of the subject, and among those of this level, in the order they were played, from 0. |
| `Phase` | Protocol phase: `discovery`, `practice`, or `null` when the game has no phases. |
| `Outcome` | How the repetition ended: `cleared` (level completed), `failed/killed` (killed by an enemy), `failed/fall` (fell into a pit), `failed/timeout` (time ran out), `incomplete/warp` (left through a warp zone), `incomplete/interrupted` (the recording stopped before the end). |
| `Duration`, `FrameCount` | Length of the repetition, in seconds and in video frames. |


#### Videos (`game_replays/*_recording.mp4`)

One video per repetition: the game as the subject saw and heard it, with its audio (stereo, 44.1 kHz). Frame `k` of the video is `frame_start` = `k` in the events file. The picture size and the frame rate depend on the game.

#### Low-level features (`game_replays/*_lowlevel.npy`)

Three features computed on the video, one value per video frame. The file holds a dictionary:

```python
import numpy as np
features = np.load(path, allow_pickle=True).item()
features["luminance"]        # mean brightness of the frame
features["optical_flow"]     # amount of motion between this frame and the previous one
features["audio_envelope"]   # loudness of the audio during the frame
```

#### Annotated events (`game_events/*_desc-annotated_events.tsv`)

One tab-separated file (.tsv) per run: everything that happened in the game during the run, on the time axis of the fMRI run. Empty cells mean "not applicable".

| Column | Content |
|---|---|
| `trial_type` | The label of the event (see Annotations below). |
| `onset` | Start of the event, in seconds from the start of the fMRI run. Volume `i` of the BOLD array (from 0) covers `i × 1.49` to `(i + 1) × 1.49` seconds. |
| `duration` | Duration in seconds; 0 for an event that marks a moment. On a `Repetition` row, the length of the repetition's video. |
| `onset_in_video` | Start of the event in the repetition's video, in seconds from its first frame. |
| `frame_start`, `frame_stop` | First and last video frame of the event, counted from the start of its repetition. |
| `button` | For an `Action/*` event, the controller button that was pressed. |
| `stim_file` | On a `Repetition` row only: the path of the repetition's video, relative to `gamelogs/`. |

Every row other than a `Repetition` row belongs to the repetition whose window (`onset` to `onset + duration`) contains it. The BOLD array covers the whole run, including the pauses between repetitions.

**Repetitions without a recording.** In Mario 3 and Shinobi, the recordings of some repetitions were lost during acquisition. Their `Repetition` row is kept, with `Missing File` in `stim_file`, its onset, and no video, no summary file and no event inside it. The fMRI volumes of that period exist, but what happened in the game is unknown.


### Annotations

Recorded button presses and game events placed on the timeline of the fMRI run and listed in one `*_desc-annotated_events.tsv` file per run. Each game dataset lists its labels in `<game>/gamelogs/task-<game>_events.json` and documents them in its own README.

**Categories.** Labels are hierarchical: the part before the first `/` is the family. Some families are filled with the name of an object, e.g. `EnemyOnScreen/Goomba`.

| Category | Labels | What it marks | Games |
|---|---|---|---|
| Container | `Repetition` | One row per repetition, with the path of its video; every other event falls inside one | all |
| Screens | `Screen/*` | What the screen shows; exactly one is active at any frame (`Gameplay`, `LevelIntro`, `Death`, `LevelEnd`, `Transition`, `GameOver`) | all |
| Actions | `Action/*` | Button holds, named by their function in the game | all |
| Level progress | `LevelStarted`, `LevelRestarted`, `LevelCompleted`, `LevelExited/*` | Start, restart after a death, completion, exit through a warp | all |
| Player outcomes | `PlayerDamaged`, `PlayerDied/*`, `LifeGained`, `HealthGained` | Hits, deaths by cause (`Enemy`, `Fall`, `Timeout`), extra lives, health | all |
| Player states | `PlayerState/*` | The form or power-up of the player (`Small`, `Super`, `Fire`, `Star`, the Mario 3 suits) and the recovery after a hit | all |
| Enemies | `EnemyOnScreen/*`, `EnemyDefeated/*` | An enemy type is visible; an enemy is defeated (by `Stomp`, `Projectile` or `Shell` in the Mario games) | all (`EnemyOnScreen`: Mario games only) |
| Projectiles | `ProjectileOnScreen/*`, `ProjectileAppeared/*` | Projectiles visible (Mario 3) or thrown (Shinobi) | Mario 3, Shinobi |
| Items and blocks | `ItemOnScreen/*`, `ItemCollected/*`, `BlockSmashed`, `GoalCardCollected/*` | Items visible or picked up, bricks smashed | all (only `ItemCollected` in Shinobi) |
| Level landmarks and timers | `FlagpoleVisible`, `CastleVisible`, `GoalCardVisible`, `PipeEntered`, `TimerWarningStarted`, `PSwitchStarted`, `PSwitchExpired`, `AutoScrollStarted`, `ShellStartedMoving`, `WeaponPowerupStarted/*` | Game-specific moments of a level | game-specific |

**How to read the labels.**

- A **point** event marks a moment and has a duration of 0 (a coin, a death). A **duration** event lasts from its onset for its duration (button holds, screens, player states, objects on screen).
- `Repetition` rows are containers: one per repetition, every other event falls inside one.
- `Screen/*` rows say what the screen shows. They follow each other without gap or overlap from the first to the last frame of a repetition, so exactly one is active at any time. `Screen/Gameplay` is the time during which the player controls the character.
- `Action/*` rows are button holds, from press to release, named by what the button does in the game.

Each game's README lists all its labels with their counts and meanings.


### Game Comparisons

| | [Mario](mario/) | [Mario All-Stars](mariostars/) | [Mario 3](mario3/) | [Shinobi](shinobi/) |
|---|---|---|---|---|
| Game and platform | *Super Mario Bros.*, NES | *Super Mario All-Stars* (SMB remake), SNES | *Super Mario Bros. 3*, NES | *Shinobi III*, Sega Genesis |
| CNeuroMod Subjects | 01, 02, 03, 05, 06 | 01, 02, 03, 05, 06 | 01, 02, 03, 05, 06 | 01, 02, 06 |
| Sessions | 119 | 49 | 89 | 35 |
| Runs | 463 | 178 | 332 | 153 |
| Levels | 22 | 22 (same as Mario) | 80 | 3 |
| Repetitions | 3,215 | 1,212 | 4,031 | 484 |
| One repetition (.mp4) is | one attempt (three lives) | one attempt (three lives) | **one life** (1,574 attempts) | one attempt (one full healthbar)|
| Median repetition length | 80 s | 83 s | 24 s | 162 s |
| Hours of gameplay | 80.4 | 30.7 | 40.7 | 22.9 |
| Action labels | 6 | 6 | 6 | 7 (+ `Attack`, `Ninjutsu`; no `Run`) |
| Game-event labels | 66 | 65 | 213 | 18 |
| Challenge role | model training | ID test (fMRI withheld) | model training | model training |

Repetition counts, lengths and gameplay hours cover the repetitions that have a recording; 358 Mario 3 and 114 Shinobi repetitions have none (`Missing File` in the events files). All games share the acquisition (TR = 1.49 s), the fMRI preprocessing (1,134 parcels) and the recording format (one video per repetition at about 60 frames per second, one events file per run).

### Differences that matter when using the data

- **Repetition counts are not comparable across games.** In Mario 3 one repetition is one life; in the other games it is one attempt. Compare data amounts in hours.
- **Subjects differ by game.** Shinobi has three subjects (sub-01, sub-02, sub-06): sub-03 and sub-05 did not play it. Only sub-01, sub-02 and sub-06 played all four games.
- **Mario and Mario All-Stars share the same levels.** The same 22 levels appear in NES and SNES versions, with different graphics and sound but matching game dynamics.
- **Vocabularies differ in size.** The Mario games share most labels, but 182 of Mario 3's labels occur in no other game. Shinobi has its own action buttons (`Attack`, `Ninjutsu`).
- **Frame rates differ slightly.** Mario and Shinobi videos and events are at 60 frames per second; Mario All-Stars and Mario 3 are at the consoles' native rate, about 60.1 frames per second.

### Protocol and level sequence

The sequence of the levels played differed across phases and games. Each repetition's phase is stored as `Phase` in its `game_replays/*_summary.json`.

- **Super Mario Bros** had a `discovery` phase, in which the levels were played in the game's order and each level was retried until it was completed before moving to the next one, followed by a `practice` phase, in which the levels were selected randomly (871 / 2,344 repetitions).
- **Super Mario All-Stars** had a `practice` phase only.
- **Super Mario Bros 3** also had a `discovery` phase, but the player moved on to the next level after each attempt (three lives) whether or not the level was completed; it was followed by a `practice` phase (786 / 3,245 repetitions).
- **Shinobi III** had a self-paced training phase outside the scanner. In the scanner, the three levels were played in a fixed order, in a loop (levels 1, 4, 5); its `Phase` field is empty.

The datasets were acquired in this order: Shinobi, Mario, Mario All-Stars, Mario 3.


### Data download

#### Terms

The CNeuroMod data used in the Algonauts 2025 Challenge are shared openly under a [Creative Commons CC0 license](https://creativecommons.org/public-domain/cc0/) by five CNeuroMod participants through the Canadian Open Neuroscience Platform (CONP), funded by Brain Canada and based at McGill University, Canada. Participants provided informed consent both to participate in the CNeuroMod study conducted at CIUSSS du Centre-Sud-de-l’île-de-Montréal and, separately, to share their data through the CONP. The CC0 license enables the Algonauts 2027 team to freely create and distribute derivative works, without restrictions, and the Algonauts 2027 challenge data is likewise distributed under a CC0 license.

By downloading and using the Algonauts Project 2027 challenge data, **you confirm that you are 18 or older**, and you understand that the content of certain challenge movie stimuli might be disturbing to some viewers.

#### Install DataLad

To download the challenge data you first need to install [`DataLad`](https://www.datalad.org/), a tool for versioning large data structures in a git repository available for Linux, OSX and Windows.

<font color='red'><b>NOTE:</b></font> Dataset installation and download using DataLad are currently not supported from [Windows OS](https://handbook.datalad.org/en/latest/intro/windows.html). Please download the data using Linux or Mac.

#### Install the dataset

Once you have `DataLad`, you can use it to install the Algonauts 2027 challenge repository using:

```shell
datalad install -r -s https://github.com/courtois-neuromod/algonauts_2027.competitors.git
```

#### Download the challenge dataset

To download the data, first change directory to the challenge respository you just installed:

```shell
cd algonauts_2027.competitors
```

You can now download the challenge dataset using the `datalad get` command:

```shell
datalad get -r -J8 .
```

where:

- **`-r` :** recursive flag, to recursively download all subdatasets.
- **`-J8` :** how many parallel jobs to use for downloaded the dataset (here is it 8).
- **`.` :** tells the `datalad get` command to act on the current directory and its contents.

You can also download subdatasets of the challenge dataset, by giving the corresponding path as input to `datalad get`. For example, you can download ony subject 01's fMRI responses using:

```shell
datalad get -r -J8 */fmri/sub-01*h5
```

#### Update the challenge dataset with the data from the Model selection phase once it becomes available

If you already installed and downloaded the data from the Model building phase, you can install the new data from the Model selection phase without having to reinstall the entire dataset with:

```shell
datalad update --merge
```

and then download the new data with `datalad get`, as explained above.


### Citations

If you use any of the resources provided for the Algonauts Project 2027 challenge, please cite the following papers:

*TODO: replace placeholder citations w algonauts 2027 preprint and cneuromod data paper pre-print*
> * Gifford AT, Bersch D, St-Laurent M, Pinsard B, Boyle J, Bellec L, Oliva A, Roig G, Cichy RM. 2025. The Algonauts Project 2025 Challenge: How the Human Brain Makes Sense of Multimodal Movies. _arXiv preprint_, arXiv:2501.00504. DOI: [https://doi.org/10.48550/arXiv.2501.00504](https://doi.org/10.48550/arXiv.2501.00504)
> * Boyle J, Pinsard B, Borghesani V, Paugam F, DuPre E, Bellec P. 2023. The Courtois NeuroMod project: quality assessment of the initial data release (2020). _2023 Conference on Cognitive Computational Neuroscience_.

*TODO: format below*
- Shinobi dataset: Harel et al. (2026), *Gamer in the scanner: Event-related analysis of fMRI activity during retro videogame play guided by automated annotations of game content*, Imaging Neuroscience, [doi:10.1162/IMAG.a.1256](https://doi.org/10.1162/IMAG.a.1256).
- Mario dataset: Paugam et al. (2025), bioRxiv, [doi:10.1101/2025.11.28.691119](https://doi.org/10.1101/2025.11.28.691119).
- Game controller: Harel et al. (2023), PLOS ONE, [doi:10.1371/journal.pone.0290158](https://doi.org/10.1371/journal.pone.0290158).

**Missing information**
- Add link to the Development Kit
- Add link to the challenge paper
- Add the column order of the parcels
- Add full titles and years of the citations, and the atlas references
