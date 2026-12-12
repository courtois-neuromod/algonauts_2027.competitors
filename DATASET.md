## 🧠 The Algonauts 2027 dataset

The Courtois Project on Neural Modelling (CNeuroMod) recorded gameplay, controller actions, and game events while five subjects played the four retro video games [*Super Mario Bros.*](mario/) (NES), [*Super Mario Bros. 3*](mario3/) (NES), [*Shinobi III: Return of the Ninja Master*](shinobi/) (Sega Genesis), and [*Super Mario All-Stars*](mariostars/) (SNES). Functional magnetic resonance imaging (fMRI) measured their brain responses while they played. In total, the dataset contains over 190 hours of fMRI responses, including the withheld fMRI responses for *Super Mario All-Stars*.

![Figure 2: Scale and coverage of the gameplay and fMRI data](images/algonauts_2027_dataset_overview.png)

**Figure 2 | Scale and coverage of the gameplay and fMRI data.** **(A)** Recorded gameplay hours for each game, together with the number of levels, level attempts, level completion rate, controller action types, and game event types. A level attempt starts when a subject begins a level with a full set of lives and can span several lives. The level completion rate is the percentage of attempts completed successfully. Controller action types are distinct buttons or directional inputs, while game event types are distinct annotation labels describing player events, visible objects, and game states. **(B)** Available fMRI hours for each subject and game, with totals across games shown for each subject. Grey cells indicate that a game was not recorded for a subject. **(C)** Button presses per minute of recorded gameplay and the total number of annotated game events for each game.

### Data overview

**Model training games.** Across all recorded levels of the three model training games, we provide approximately 25 to 33 hours of gameplay per subject and corresponding fMRI responses. In [*Super Mario Bros.*](mario/) (SMB) and [*Super Mario Bros. 3*](mario3/) (SMB3), subjects navigate platform levels by running, jumping, and avoiding or defeating enemies. [*Shinobi III*](shinobi/) combines platform navigation with ninja combat.

**In-distribution test game.** For ID testing, we use the version of *Super Mario Bros.* included in [*Super Mario All-Stars*](mariostars/), a collection of four Mario remakes. The remake updates the graphics and sounds while preserving the original game's levels and basic actions. We release gameplay data for all 22 recorded levels, comprising approximately 4 to 8 hours per subject, and keep the corresponding fMRI responses hidden.

**OOD games.** The [Generalization Phase](README.md#challenge-phases) tests the encoding models' generalization to out-of-distribution (OOD) games. We will provide approximately 2 hours of gameplay data per subject, with the same gameplay data modalities, and keep the corresponding fMRI responses hidden. Model performance on these games determines the final challenge ranking.

> [!IMPORTANT]
> **Important note.** The OOD games are entirely new games, distinct from the model training games and the ID test game. Their gameplay data may therefore contain controller actions and game events that do not occur in the released games, and the set of action and event labels may grow or change. Encoding models should not assume that the same actions and events occur across all games. The updated lists of controller actions and game events will be released together with the OOD gameplay data.

**Subjects.** Subject coverage differs across games. All five subjects have gameplay data for the three Mario games. Three of them (`sub-01`, `sub-02`, and `sub-06`) also have data for *Shinobi III*. All have data for both the ID and OOD test games.

The table below compares the four games. Its counts are totals across all subjects and use the following units:

- **Scanning session:** One visit to the MRI scanner, which contains several fMRI runs separated by short breaks.
- **fMRI run:** One continuous fMRI scan, which can include several gameplay videos.
- **Level:** One stage of a game, such as World 1, Level 1 (`w1l1`) in the Mario games.
- **Level attempt:** Starts when a subject begins a level with a full set of lives and ends when they clear the level or lose their last life. Losing a life and continuing does not start a new attempt.
- **Gameplay video:** One `.mp4` file with the video and audio of the gameplay. In *Super Mario Bros.*, *Super Mario All-Stars*, and *Shinobi III*, one gameplay video covers one level attempt. In *Super Mario Bros. 3*, each life is saved as a separate video.

Each game has its own README with game-specific details, such as video size, frame rate, the levels played and known annotation limitations.

| | [*Super Mario Bros.*](mario/) | [*Super Mario Bros. 3*](mario3/) | [*Shinobi III*](shinobi/) | [*Super Mario All-Stars*](mariostars/) |
|---|---|---|---|---|
| Game and platform | *Super Mario Bros.*, NES | *Super Mario Bros. 3*, NES | *Shinobi III: Return of the Ninja Master*, Sega Genesis | *Super Mario All-Stars* (SMB remake), SNES |
| CNeuroMod subjects | 01, 02, 03, 05, 06 | 01, 02, 03, 05, 06 | 01, 02, 06 | 01, 02, 03, 05, 06 |
| Scanning sessions | 119 | 89 | 35 | 49 |
| fMRI runs | 463 | 332 | 153 | 178 |
| Levels | 22 | 80 | 3 | 22 (same as *Super Mario Bros.*) |
| Level attempts | 3,215 | 1,574 | 484 | 1,212 |
| Gameplay videos | 3,215 | 4,031 | 484 | 1,212 |
| One gameplay video (`.mp4`) is | one level attempt (starting with three lives) | **one life** (1,574 level attempts) | one level attempt (one full health bar) | one level attempt (starting with three lives) |
| Median gameplay video length | 80 s | 24 s | 162 s | 83 s |
| Hours of gameplay | 80.4 | 40.7 | 22.9 | 30.7 |
| Controller action labels | 6 | 6 | 7 (+ `Attack`, `Ninjutsu`; no `Run`) | 6 |
| Game event labels | 66 | 213 | 18 | 65 |
| Challenge role | Model training | Model training | Model training | ID test (fMRI withheld) |

Gameplay video counts, lengths, and gameplay hours do not include lost gameplay videos; 358 *Super Mario Bros. 3* and 114 *Shinobi III* gameplay videos were lost during data collection (`Missing File` replaces the video file path in the events tables; see below). The [*Super Mario Bros. 3*](mario3/README.md#6-data-completeness-and-limitations) and [*Shinobi III*](shinobi/README.md#6-data-completeness-and-limitations) READMEs give details. All games share the acquisition (repetition time, TR = 1.49 s), the fMRI preprocessing (1,134 parcels) and the recording format (one `.mp4` file per gameplay video, one events table per fMRI run).

#### Protocol and level sequence

The order in which the levels were played differed across games and across two data collection phases (not to be confused with the challenge phases). In the **discovery phase**, subjects worked through the levels in the game's order, progressing from one level and world to the next. In the **practice phase**, they replayed levels they had already encountered, presented in a pseudo-random order so that every level was played once before any level was repeated. *Super Mario Bros.* and *Super Mario Bros. 3* had both phases, *Super Mario All-Stars* only a practice phase, and *Shinobi III* neither. The protocols differed as follows.

- ***Super Mario Bros.*** had a discovery phase, in which the levels were played in the game's order and each level was retried until it was cleared before moving to the next one, followed by a practice phase, in which the levels were presented in a pseudo-random order (871 gameplay videos in the discovery phase, 2,344 in the practice phase).
- ***Super Mario All-Stars*** had a practice phase only, in which the remade versions of the 22 *Super Mario Bros.* levels were presented in a pseudo-random order.
- ***Super Mario Bros. 3*** also had a discovery phase, but subjects moved on to the next level after each level attempt (starting with three lives), whether or not they cleared it. It was followed by a practice phase with levels in a pseudo-random order (786 gameplay videos in the discovery phase, 3,245 in the practice phase).
- ***Shinobi III*** had a self-paced training phase outside the scanner. In the scanner, the three levels were played in a fixed order, in a loop (levels 1, 4, 5).

The games were recorded in the order *Shinobi III*, *Super Mario Bros.*, *Super Mario All-Stars*, *Super Mario Bros. 3*.

#### Differences that matter when using the data

- **Gameplay video counts are not comparable across games.** In *Super Mario Bros. 3*, one gameplay video is one life; in the other games, it is one level attempt. Compare data amounts in hours.
- ***Super Mario Bros.* and *Super Mario All-Stars* share the same levels.** *Super Mario All-Stars* includes a remake of *Super Mario Bros.* The remake updates the graphics and sounds while preserving the original game's levels, basic actions, and game dynamics.
- **Vocabularies differ in size.** The Mario games share most labels, but 182 of the *Super Mario Bros. 3* labels occur in no other game. *Shinobi III* has its own action buttons (`Attack`, `Ninjutsu`).
- **Frame rates differ slightly.** *Super Mario Bros.* and *Shinobi III* videos and events are at 60 frames per second, *Super Mario Bros. 3* at 60.0998 frames per second, and *Super Mario All-Stars* at 60.0988 frames per second. In later *Super Mario Bros.* sessions, the game itself was displayed at 60.0998 Hz, so an event can occur up to ~0.1 s earlier per minute of gameplay than its onset indicates (see the [*Super Mario Bros.* README](mario/README.md#3-acquisition-and-processing)).


#### Data organization

The current repository contains one folder per game (`mario/`, `mario3/`, `shinobi/` and `mariostars/`), a shared `atlases/` folder, and the code of the [challenge baseline encoding model](README.md#challenge-baseline-encoding-model) in `code/`. At the top level, `event_vocabulary.json` lists the controller actions and game events of all four games with their descriptions.

Each game uses the same folder layout, file names and file formats. Each game folder contains its own `README.md` and the gameplay data in `gamelogs/`. For the three model training games, `fmri/` contains the corresponding fMRI responses. For the ID test game, *Super Mario All-Stars*, `mariostars/fmri/` contains the submission template. We withhold the corresponding fMRI responses.

```text
algonauts_2027.competitors/
├── README.md
├── event_vocabulary.json                                  # controller actions and game events of all four games
├── code/
│   └── challenge_baseline_model/
├── mario/
│   ├── README.md                                          # game README
│   ├── gamelogs/
│   │   ├── task-mario_events.json                         # description of the columns and of every label
│   │   └── sub-01/ses-001/
│   │       ├── game_events/                               # one events table per fMRI run
│   │       │   └── sub-01_ses-001_task-mario_run-01_desc-annotated_events.tsv
│   │       └── game_replays/                              # two files per gameplay video
│   │           ├── sub-01_ses-001_task-mario_run-01_level-w1l1_rep-000_recording.mp4
│   │           └── sub-01_ses-001_task-mario_run-01_level-w1l1_rep-000_lowlevel.npy
│   └── fmri/                                              # fMRI responses (parcel time series), one file per subject
│       └── sub-01_task-mario_space-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels_timeseries.h5
├── mario3/                                                # same data layout as mario/
├── shinobi/                                               # same data layout as mario/
├── mariostars/                                            # gamelogs/ and fmri/ (submission template only; fMRI hidden, ID test)
└── atlases/                                               # template and per-subject grey-matter-masked atlases, parcel table
```

#### Gameplay data

The gameplay data of the Algonauts 2027 challenge consist of gameplay videos (`.mp4`) with video and audio, and of events tables (`.tsv`) that list the timestamped controller actions and game events. Each gameplay video also has a series of frame-wise low-level features (`.npy`). The data are organized by subject, scanning session, and fMRI run. An fMRI run is a continuous scan that can include several gameplay videos. For each run, a single events table lists when each gameplay video starts and when controller actions and game events occur.

##### Memory (RAM) mining

Gameplay was acquired with a retro console emulator generated with OpenAI's gym-retro library (Nichol et al., 2018, [doi.org/10.48550/arXiv.1804.03720](https://doi.org/10.48550/arXiv.1804.03720)), a Python-based platform. Gameplay data were exported as `.bk2` files in a format specific to gym-retro. We used `.bk2` files to extract button presses and to regenerate gameplay videos with scripts from the CNeuroMod [videogames_utils](https://github.com/courtois-neuromod/videogames_utils) library. We also reconstructed meaningful game events and variables by mapping the console's random-access memory (RAM) addresses across game steps, a process known as RAM mining. Because RAM mining can introduce annotation errors, read the note on annotation accuracy under [Events tables](#events-tables-game_events_desc-annotated_eventstsv) before using the game events.

##### Gameplay videos (`game_replays/*_recording.mp4`)

Each gameplay video is an `.mp4` file containing both video and audio. In *Super Mario Bros.*, *Super Mario All-Stars*, and *Shinobi III*, each gameplay video covers one level attempt, from the start of the level until the subject clears it or runs out of lives. In *Super Mario Bros. 3*, each life is saved as a separate video. For example, if a subject loses their first life and clears the level on their second, the two videos belong to the same attempt. See the game-specific documentation for further information.

The video shows the game screen as the subject saw it. The frame size and rate depend on the game. *Super Mario Bros.* and *Shinobi III* videos are at 60 frames per second, *Super Mario Bros. 3* videos at 60.0998 frames per second, and *Super Mario All-Stars* videos at 60.0988 frames per second (the consoles' native rates). The game READMEs give the details for each game. The audio is the game sound as the subject heard it, in stereo at 44.1 kHz.

The `.mp4` files are found at `<game>/gamelogs/sub-<subject>/ses-<session>/game_replays/`, and have the naming convention `sub-<subject>_ses-<session>_task-<game>_run-<run>_level-<level>_rep-<repetition>_recording.mp4`, where:

- **`subject`:** Number indicating the subject (`01`, `02`, `03`, `05` or `06`).
- **`session`:** Number indicating the scanning session. A scanning session is one visit to the MRI scanner and contains several fMRI runs, separated by short breaks.
- **`game`:** String indicating the game (`mario` for *Super Mario Bros.*, `mario3` for *Super Mario Bros. 3*, `shinobi` for *Shinobi III*, `mariostars` for *Super Mario All-Stars*).
- **`run`:** Number indicating the fMRI run within the session.
- **`level`:** String indicating the game level, such as `w1l1` for World 1, Level 1 in the Mario games, or `1` in *Shinobi III*.
- **`repetition`:** Number counting the gameplay videos of this level within the session, across fMRI runs, starting from `000`. Each gameplay video is new gameplay, not a repeat of the same stimulus.

The file name without `.mp4` is the gameplay video's **recording ID** (e.g., `sub-01_ses-001_task-mario_run-01_level-w1l1_rep-000_recording`). It identifies the gameplay video in your submission.


> [!CAUTION]
> **MISSING GAMEPLAY VIDEOS:** In *Super Mario Bros. 3* and *Shinobi III*, some gameplay videos were lost during data collection due to a bug that affected the exportation of game states into gym-retro replay files (`.bk2`). As the gameplay videos, controller actions, and game events are reconstructed from `.bk2` files, no gameplay data are available for them. Missing gameplay videos are identified with the `Missing File` tag in the events tables (see below). See the [*Super Mario Bros. 3*](mario3/README.md#6-data-completeness-and-limitations) and [*Shinobi III*](shinobi/README.md#6-data-completeness-and-limitations) READMEs for details.

##### Events tables (`game_events/*_desc-annotated_events.tsv`)

One `.tsv` events table covers an entire fMRI run, which can include several gameplay videos. The table lists when each gameplay video starts and when controller actions and game events occur, with all times measured from the beginning of the fMRI run. 

The `.tsv` files are found at `<game>/gamelogs/sub-<subject>/ses-<session>/game_events/`, and have the naming convention `sub-<subject>_ses-<session>_task-<game>_run-<run>_desc-annotated_events.tsv`, where:

- **`subject`:** Number indicating the subject (`01`, `02`, `03`, `05` or `06`).
- **`session`:** Number indicating the scanning session. A scanning session is one visit to the MRI scanner and contains several fMRI runs, separated by short breaks.
- **`game`:** String indicating the game (`mario` for *Super Mario Bros.*, `mario3` for *Super Mario Bros. 3*, `shinobi` for *Shinobi III*, `mariostars` for *Super Mario All-Stars*).
- **`run`:** Number indicating the fMRI run within the session.

Each **row** of the `.tsv` file indicates a timed occurrence within the run that matches one of three types:

- **`Repetition` rows** mark the gameplay videos within the run. Each gameplay video has one `Repetition` row, which gives its start time (`onset`) within the fMRI run, its duration (`duration`) and the path to its video file (`stim_file`). A gameplay video that was lost keeps its `Repetition` row to mark its onset, with `Missing File` replacing the video file path under `stim_file`, and no additional events (e.g., controller actions) listed under it (see the note on missing gameplay videos above).
- **Controller actions** indicate the subject's button presses and holds, including directional inputs. Their labels begin with `Action/`, for example `Action/Jump`, and their duration gives the time the button was held for.
- **Game events** indicate events that happened during play, such as `ItemCollected/Coin`, `EnemyDefeated/Stomp/Goomba`, `PlayerDamaged`, or `LevelCompleted`. Some game events are instantaneous; others describe sustained states. In *Super Mario Bros. 3*, where each life is saved as a separate gameplay video, `LevelStarted` marks the start of the level attempt and `LevelRestarted` marks the start of the next life.

> [!CAUTION]
> **Annotation accuracy.** The game events were inferred via RAM mining, using a set of crafted rules that are susceptible to errors and edge cases. Despite our best efforts, some may have escaped our validation. The game event annotations are therefore not ground truth, and we advise challenge participants to use them with caution, as we cannot guarantee their accuracy in all cases. Section 6 of each game README includes a non-exhaustive list of known limitations in its annotations ([*Super Mario Bros.*](mario/README.md#6-data-completeness-and-limitations), [*Super Mario Bros. 3*](mario3/README.md#6-data-completeness-and-limitations), [*Super Mario All-Stars*](mariostars/README.md#6-data-completeness-and-limitations), [*Shinobi III*](shinobi/README.md#6-data-compsome sorted by `onset`. Each `Repetition` row is followed by the controller actions and game events from its gameplay video, up to the next `Repetition` row. Every row other than a `Repetition` row belongs to the gameplay video whose time window (`onset` to `onset + duration`) contains it.

The table is sorted by `onset`. Each `Repetition` row is followed by the controller actions and game events from its gameplay video, up to the next `Repetition` row. Every row other than a `Repetition` row belongs to the gameplay video whose time window (`onset` to `onset + duration`) contains it.

The **columns** of the `.tsv` files are listed below.

| Column | Meaning |
|---|---|
| `trial_type` | Identifies the controller action or game event (see [Event labels](#event-labels)), or marks a gameplay video with `Repetition`. |
| `onset` | Starting time in seconds from the beginning of the fMRI run. fMRI sample `i` (counted from 0) covers `i × 1.49` to `(i + 1) × 1.49` seconds. |
| `duration` | Duration in seconds. Instantaneous events have a duration of 0. For a `Repetition` row, the length of its gameplay video. |
| `onset_in_video` | Starting time in seconds from the beginning of the gameplay video that contains the annotation. |
| `frame_start` | Index of the annotation's first frame within its gameplay video, counted from 0. |
| `frame_stop` | Index of the annotation's last frame within its gameplay video, counted from 0. |
| `button` | Controller button underlying an `Action/...` row, such as `A`. The button-to-action mapping can differ across games, so use the `Action/...` label in `trial_type` to identify the controller action. |
| `stim_file` | For a `Repetition` row, the path of its gameplay video, relative to the game's `gamelogs/` folder, or `Missing File` if the video was lost. |

The fMRI run has one continuous timeline, while each gameplay video starts at zero. Each event therefore has two timestamps, both in seconds. `onset` tells you how far into the fMRI run the event begins, and `onset_in_video` tells you how far into the corresponding gameplay video it begins. Each gameplay video has a `Repetition` row in the events table that links the two timelines. Its `onset` gives the video's start time within the fMRI run, and its `duration` gives the video's length. `stim_file` gives the path to the `.mp4` file containing the video and audio, and frame numbers are counted from the start of that video.

###### Event labels

Across the four games, there are 258 distinct game event labels, excluding controller actions and rows labeled `Repetition`. Two files describe these events:

- **`event_vocabulary.json`**, at the root of the repository, lists the controller actions and game events of all four games with their descriptions. The challenge baseline model uses it to build controller action and game event features that are shared across games.
- **`task-<game>_events.json`**, at the root of each game's `gamelogs/` folder (`<game>/gamelogs/task-<game>_events.json`), describes the columns, event labels, and controller buttons of that game. Its `button` entry lists which controller button produces each controller action, for example `A` → `Action/Jump` in *Super Mario Bros.* and `B` → `Action/Jump` in *Super Mario All-Stars*. Each game also documents its labels in its own README.

**Categories.** Some labels stand on their own, such as `LevelStarted`. In hierarchical labels, the part before the first `/` identifies the event type, and the remaining parts give more detail. For example, `EnemyOnScreen/Goomba` indicates that a Goomba is visible. The table groups related labels by what they describe. An asterisk (`*`) stands for the rest of the label.

| Category | Labels | What it marks | Games |
|---|---|---|---|
| Container | `Repetition` | One row per gameplay video. It gives the video’s start time, duration, and file path. All other events for that video fall within this interval. | All |
| Screens | `Screen/*` | Identifies the screen shown at each frame. Exactly one screen label is active at a time (`Gameplay`, `LevelIntro`, `Death`, `LevelEnd`, `Transition`, or `GameOver`). | All |
| Actions | `Action/*` | Records when a button is pressed and how long it is held. Each label names the button’s function in the game. | All |
| Level progress | `LevelStarted`, `LevelRestarted`, `LevelCompleted`, `LevelExited/*` | Marks when the player begins a level attempt, starts the next life after a death, completes the level, or exits through a warp. | All |
| Player outcomes | `PlayerDamaged`, `PlayerDied/*`, `LifeGained`, `HealthGained` | Marks when the player takes damage, dies, gains an extra life, or regains health. Death labels also identify the cause, such as `Enemy`, `Fall`, or `Timeout`. | All |
| Player states | `PlayerState/*` | Tracks the player’s current form or power-up and the recovery period after a hit. Mario examples include `Small`, `Super`, `Fire`, `Star`, and the suits in *Super Mario Bros. 3*. | All |
| Enemies | `EnemyOnScreen/*`, `EnemyDefeated/*` | Marks when an enemy type is visible or when an enemy is defeated. In the Mario games, defeat labels also identify the method, such as `Stomp`, `Projectile`, or `Shell`. | All (`EnemyOnScreen` only in the Mario games) |
| Projectiles | `ProjectileOnScreen/*`, `ProjectileAppeared/*` | Marks the interval during which a projectile is visible in *Super Mario Bros. 3* or the moment a projectile is thrown in *Shinobi III*. | *Super Mario Bros. 3*, *Shinobi III* |
| Items and blocks | `ItemOnScreen/*`, `ItemCollected/*`, `BlockSmashed`, `GoalCardCollected/*` | Marks when an item is visible, when the player collects an item or goal card, and when the player smashes a brick. | All (only `ItemCollected` in *Shinobi III*) |
| Level landmarks and timers | `FlagpoleVisible`, `CastleVisible`, `GoalCardVisible`, `PipeEntered`, `TimerWarningStarted`, `PSwitchStarted`, `PSwitchExpired`, `AutoScrollStarted`, `ShellStartedMoving`, `WeaponPowerupStarted/*` | Marks when a flagpole, castle, or goal card is visible. Other labels mark pipe entry, the start of a timer warning, the start and end of a P Switch effect, and the onset of autoscrolling, shell movement, or a weapon power-up. | Game-specific |
**How to read the labels.**

- An **instantaneous** (point) event marks a moment and has a duration of 0 (a coin, a death). A **sustained** (duration) event lasts from its onset for its duration (button holds, screens, player states, objects on screen).
- `Repetition` rows are containers. There is one per gameplay video, and every other event fits inside a `Repetition`.
- `Screen/*` rows say what the screen shows. They follow each other without gap or overlap from the first to the last frame of a gameplay video, so exactly one is active at any time. `Screen/Gameplay` is the time during which the player controls the character.
- `Action/*` rows are button presses and holds, from press to release, named by what the button does in the game. A brief press can have a duration of 0.

Each game's README lists all its labels with their counts and meanings.


##### Low-level features (`game_replays/*_lowlevel.npy`)

Each low-level feature file contains three features computed on the gameplay video:

- `luminance`, the mean grayscale pixel value of each video frame,
- `optical_flow`, the magnitude of apparent motion between consecutive video frames, estimated with the Farneback method in *OpenCV*,
- `audio_envelope`, an RMS-based audio envelope that estimates loudness at the video frame rate.

The three features are stored together in a `.npy` file as a dictionary:

```python
import numpy as np

features = np.load(path, allow_pickle=True).item()
features["luminance"]        # mean brightness of the frame
features["optical_flow"]     # amount of motion between this frame and the previous one
features["audio_envelope"]   # loudness of the audio during the frame
```

The `.npy` files are found next to the gameplay videos, and have the naming convention `sub-<subject>_ses-<session>_task-<game>_run-<run>_level-<level>_rep-<repetition>_lowlevel.npy`, with the same naming parts as the `.mp4` files.

#### fMRI

The Algonauts 2027 challenge uses fMRI data from five [CNeuroMod](https://www.cneuromod.ca/) subjects (`sub-01`, `sub-02`, `sub-03`, `sub-05` and `sub-06`). For each subject, the data include fMRI responses for the model training games, brain atlases, and the number of fMRI samples for the withheld fMRI responses of the ID test game.

##### fMRI responses (`fmri/*_timeseries.h5`)

The fMRI responses are found at `<game>/fmri/`. They consist of whole-brain fMRI responses recorded while the subjects played the three model training games. The fMRI data were acquired on a Siemens Prisma Fit 3T scanner with a repetition time (TR) of 1.49 s, an echo time (TE) of 37 ms, a flip angle of 52° and a multiband factor of 4. The [CNeuroMod time series extraction pipeline](https://docs.cneuromod.ca/contents/timeseries.html#code) uses the fMRI blood-oxygen-level-dependent (BOLD) signal preprocessed with fMRIPrep in MNI152NLin2009cAsym space, a Montreal Neurological Institute (MNI) spatial template ([Brett et al., 2002](https://doi.org/10.1038/nrn756)), and consists of several steps. Denoising includes a cosine high-pass filter and regression of 24 motion parameters, the mean white matter and cerebrospinal fluid signals, and the global signal. The voxel signals are smoothed with a 5 mm full width at half maximum (FWHM) kernel. Within each run, each voxel's time series is then *z*-scored before the voxel signals are averaged within each of the 1,134 brain parcels (see [Brain atlases](#brain-atlases-atlases)). The resulting parcel time series have a mean of approximately zero within each run, but their standard deviations can differ from one.

The fMRI responses are saved in `.h5` files, one file per subject and model training game, with the naming convention `sub-<subject>_task-<game>_space-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels_timeseries.h5`, where:

- **`subject`:** Number indicating the subject (`01`, `02`, `03`, `05` or `06`).
- **`game`:** String indicating the model training game (`mario`, `mario3` or `shinobi`).

Each `.h5` file consists of multiple time series, one per fMRI run, where every time series is a 2D `float32` array of shape `(N samples, 1,134 parcels)`. The fMRI responses were collected with a repetition time (TR) of 1.49 seconds, meaning that one fMRI sample was recorded every 1.49 seconds. The number of samples varies from run to run, depending on the run's duration. The datasets have the naming convention `ses-<session>_run-<run>`, where:

- **`session`:** Number indicating the scanning session.
- **`run`:** Number indicating the fMRI run within the session.

Each dataset matches the events table of the same session and run one to one, and covers the whole fMRI run, including the pauses between gameplay videos. For example, the dataset `ses-001_run-01` corresponds to `sub-01_ses-001_task-mario_run-01_desc-annotated_events.tsv`:

```python
import h5py

path = (
    "mario/fmri/sub-01_task-mario_space-MNI152NLin2009cAsym_"
    "atlas-cneuromod2026_desc-1134Parcels_timeseries.h5"
)
with h5py.File(path, "r") as fmri:
    responses = fmri["ses-001_run-01"][:]

print(responses.shape)  # (number of samples in the fMRI run, 1134)
```

> [!CAUTION]
> **MISSING fMRI DATA:** A few gameplay videos were acquired at the end of runs that reached the maximum duration allowed by the fMRI sequence (894 s, i.e., 600 fMRI samples acquired every 1.49 s), meaning that the tail end of those gameplay videos does not have corresponding fMRI samples (the play finished after the scanner offset). These gameplay videos, and the number of fMRI samples missing to achieve full gameplay coverage, are listed in the table below. The game, subject, session, run, level, and repetition identify the gameplay video as in its [file name](#gameplay-videos-game_replays_recordingmp4). Section 6 of each game README describes the affected gameplay videos ([*Super Mario Bros.*](mario/README.md#6-data-completeness-and-limitations), [*Super Mario Bros. 3*](mario3/README.md#6-data-completeness-and-limitations), [*Super Mario All-Stars*](mariostars/README.md#6-data-completeness-and-limitations), [*Shinobi III*](shinobi/README.md#6-data-completeness-and-limitations)).

| Game | Subject | Session | Run | Level | Repetition | Missing fMRI samples |
|---|---|---|---|---|---|---|
| shinobi | sub-02 | ses-013 | run-02 | level-1 | rep-002 | 2 |
| mario | sub-05 | ses-011 | run-04 | level-w8l2 | rep-001 | 44 |
| mario3 | sub-01 | ses-016 | run-03 | level-w6l5 | rep-002 | 32 |
| mario3 | sub-01 | ses-017 | run-02 | level-w6l5 | rep-002 | 24 |
| mario3 | sub-02 | ses-019 | run-01 | level-w6l5 | rep-002 | 10 |
| mario3 | sub-05 | ses-002 | run-05 | level-w6l5 | rep-001 | 2 |
| mariostars | sub-05 | ses-003 | run-07 | level-w8l2 | rep-002 | 5 |



##### Brain atlases (`atlases/`)

The [CNeuroMod 2026 atlas](https://docs.cneuromod.ca/contents/timeseries.html#file-details) was used to assign brain voxels to parcels in the fMRI time series. This atlas combines 996 cortical parcels from Schaefer2018 (1000 parcels, 7 networks; [Schaefer et al., 2018](https://doi.org/10.1093/cercor/bhx179)), 50 subcortical parcels from Tian S3 ([Tian et al., 2020](https://doi.org/10.1038/s41593-020-00711-6)), and 88 cerebellar parcels from Nettekoven Asym 128 ([Nettekoven et al., 2024](https://doi.org/10.5281/zenodo.12976154)), providing full grey matter coverage at a high spatial resolution. Time series were extracted using a version of the atlas masked by a subject-specific grey matter mask to exclude low-signal voxels from parcel averaging. 

The brain atlases are found under `atlases/`. The folder contains:

- **`tpl-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels_dseg.nii.gz`:** The CNeuroMod 2026 atlas in MNI152NLin2009cAsym space, a 3D array of shape `(193 voxels, 229 voxels, 193 voxels)` with 1 mm voxels.
- **`sub-<subject>_space-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels_dseg.nii.gz`:** The grey-matter-masked atlas used for each subject. Each atlas file is a 3D array of shape `(97 voxels, 115 voxels, 97 voxels)` with 2 mm voxels, where each voxel inside a parcel is assigned that parcel's label value; zeros represent voxels outside the parcels.
- **`tpl-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels.tsv`:** A parcel table that maps label values to brain region names.

To identify the brain region represented by a given column (i.e., parcel), you can look up the corresponding row in the parcel table. Subject-specific atlases can be used to project a subject's parcel-wise data (e.g., fMRI responses, Pearson's *r* scores) back into a 3D brain volume for plotting.

##### fMRI sample numbers for the ID test game (`mariostars/fmri/submission_template.tsv`)

The submission template is found at `mariostars/fmri/submission_template.tsv`, and indicates the number of fMRI samples for each gameplay video of *Super Mario All-Stars* for each subject. These fMRI responses are withheld for ID testing in the [Development Phase](README.md#challenge-phases) and the Post-Challenge Phase, but the number of samples per gameplay video is disclosed. Each **row** of the template is one gameplay video, and its **columns** consist of:

- **`recording_id`:** Recording ID of the gameplay video (its file name without `.mp4`).
- **`subject`:** The subject, e.g., `sub-01`.
- **`game`:** The game, `mariostars`.
- **`n_rows`:** Number of fMRI samples to predict for this gameplay video.

For each of the five test subjects, you will submit predicted fMRI responses for the *Super Mario All-Stars* gameplay data during the Development Phase and for the OOD gameplay data during the Generalization Phase. The time points are spaced 1.49 seconds apart. At each time point, you will predict one fMRI response value for each of the 1,134 brain parcels. For example, if the template lists 52 time points for a gameplay video, your predictions for that video will have 52 rows in chronological order and 1,134 columns, one per parcel.

The challenge submission section of the [Development Kit](https://colab.research.google.com/drive/1oy6OKt_wQkg9pf4-oJ20FICP-OjpMHde?usp=sharing) shows how to use the submission template and how to format your predictions before submitting them through [Codabench](https://www.codabench.org/competitions/18608/). Because of the latency of the hemodynamic response, the blood-oxygen-level-dependent (BOLD) response measured by fMRI peaks about 5 to 6 seconds after the underlying neural activity. The first fMRI samples of each gameplay video can therefore still reflect neural activity from before the video began. Because of this, Codabench excludes the first 6 fMRI samples (6 repetition times, or TRs, about 9 seconds) of each gameplay video from scoring. See [Evaluation and submission](https://algonautsproject.com/2027/challenge.html#evaluation) for the full scoring procedure.
