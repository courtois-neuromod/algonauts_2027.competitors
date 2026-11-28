# The Algonauts Project 2027 Challenge

This GitHub repository contains data and code for the Algonauts Project 2027 challenge. If you experience problems with the data or code, please get it touch with the Algonauts Team at (algonauts.mit@gmail.com).


## 🔍 Overview

### The Algonauts Project

The [Algonauts Project](https://algonautsproject.com/), first launched in 2019, is on a mission to bring biological and machine intelligence researchers together on a common platform to exchange ideas and pioneer the intelligence frontier. Inspired by the astronauts' exploration of space, "algonauts" explore biological and artificial intelligence with state-of-the-art algorithmic tools, thus advancing both fields.

## Games in the Algonauts 2027 dataset

**The 2027 challenge.** Participants build models that predict brain activity during video game play. For each run they receive the video of what the subject saw and heard, the annotated game events and, for the training games, the fMRI responses in 1,134 brain parcels. Models are trained on three games (Mario, Mario 3, Shinobi) and tested on a fourth one (Mario All-Stars), whose fMRI responses are withheld.

Subjects of the Courtois NeuroMod project played four retro video games in the MRI scanner. Each game has its own README with the same sections, linked from the game names below; this page compares them.

| [Mario](mario/) | [Mario All-Stars](mariostars/) | [Mario 3](mario3/) | [Shinobi](shinobi/) |
|---|---|---|---|
| ![Mario](mario/game_overview_mario.png) | ![Mario All-Stars](mariostars/game_overview_mariostars.png) | ![Mario 3](mario3/game_overview_mario3.png) | ![Shinobi](shinobi/game_overview_shinobi.png) |

### Comparison

| | [Mario](mario/) | [Mario All-Stars](mariostars/) | [Mario 3](mario3/) | [Shinobi](shinobi/) |
|---|---|---|---|---|
| Game and platform | *Super Mario Bros.*, NES | *Super Mario All-Stars* (SMB remake), SNES | *Super Mario Bros. 3*, NES | *Shinobi III*, Sega Genesis |
| Subjects | 01, 02, 03, 05, 06 | 01, 02, 03, 05, 06 | 01, 02, 03, 05, 06 | 01, 02, 06 |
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
- **Mario and Mario All-Stars share their levels.** The same 22 levels appear in NES and SNES versions, with different graphics and sound.
- **Vocabularies differ in size.** The Mario games share most labels, but 182 of Mario 3's labels occur in no other game. Shinobi has its own action buttons (`Attack`, `Ninjutsu`).
- **Frame rates differ slightly.** Mario and Shinobi videos and events are at 60 frames per second; Mario All-Stars and Mario 3 are at the consoles' native rate, about 60.1 frames per second.

### Protocol and level sequence

The sequence of the levels played differed across phases and games. Each repetition's phase is stored as `Phase` in its `game_replays/*_summary.json`.

- **Mario** had a `discovery` phase, in which the levels were played in the game's order and each level was retried until it was completed before moving to the next one, followed by a `practice` phase, in which the levels were selected randomly (871 / 2,344 repetitions).
- **Mario All-Stars** had a `practice` phase only.
- **Mario 3** also had a `discovery` phase, but the player moved on to the next level after each attempt (three lives) whether or not the level was completed; it was followed by a `practice` phase (786 / 3,245 repetitions).
- **Shinobi** had a self-paced training phase outside the scanner. In the scanner, the three levels were played in a fixed order, in a loop (levels 1, 4, 5); its `Phase` field is empty.

The datasets were acquired in this order: Shinobi, Mario, Mario All-Stars, Mario 3.

### Data format

The four games use the same folder layout, file names and file formats. What is specific to a game (video size, frame rate, extra fields, counts) is in its own README.

A **session** is one visit to the scanner, a **run** is one continuous fMRI acquisition, and a **repetition** is one stretch of play on one level, with its own video (see "One repetition is" in the table above).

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

File names carry the subject (`sub-`), the session (`ses-`), the run (`run-`), the level (`level-`) and the repetition (`rep-`). `rep-` counts the repetitions of that level within the session, from `000`.

#### Parcellated BOLD (`fmri/*.h5`)

One HDF5 file per subject, with one array per run. The arrays are named `ses-XXX_run-XX` and match the runs of the events files one to one.

- Shape: (volumes, 1134 parcels), `float32`. One volume every 1.49 s (TR). The number of volumes varies from run to run.
- Preprocessing: fMRIPrep, MNI space (MNI152NLin2009cAsym), spatial smoothing (5 mm), then for each run: high-pass filtering, regression of motion (24 parameters), white matter, cerebrospinal fluid and global signals, and z-scoring. The signal is averaged within each parcel, inside the subject's grey matter mask.

```python
import h5py
with h5py.File("mario/fmri/sub-01_task-mario_space-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels_timeseries.h5") as f:
    bold = f["ses-001_run-01"][:]      # (volumes, 1134)
```

#### Annotated events (`game_events/*_desc-annotated_events.tsv`)

One tab-separated file per run: everything that happened in the game during the run, on the time axis of the fMRI run. Empty cells mean "not applicable".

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

#### Videos (`game_replays/*_recording.mp4`)

One video per repetition: the game exactly as the subject saw and heard it, with its audio (stereo, 44.1 kHz). Frame `k` of the video is `frame_start` = `k` in the events file. The picture size and the frame rate depend on the game.

#### Low-level features (`game_replays/*_lowlevel.npy`)

Three features computed on the video, one value per video frame. The file holds a dictionary:

```python
import numpy as np
features = np.load(path, allow_pickle=True).item()
features["luminance"]        # mean brightness of the frame
features["optical_flow"]     # amount of motion between this frame and the previous one
features["audio_envelope"]   # loudness of the audio during the frame
```

#### Repetition summaries (`game_replays/*_summary.json`)

One small JSON file per repetition. These fields are common to the four games; each game adds its own (score, hits, enemies defeated, etc.), listed in its README.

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

### Annotations

During the scan, the task recorded the controller inputs of each repetition. Each repetition was then played back in the game emulator, which reproduces the repetition frame by frame and gives access to the game's memory (position, lives, score, objects on screen, etc.) at every frame. Game-specific rules turn these frame-by-frame variables and the recorded button presses into events, which are placed on the timeline of the fMRI run and written to one `*_desc-annotated_events.tsv` file per run. Each dataset lists its labels in `task-<game>_events.json` and documents them in its own README.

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

### Challenge split

The three model training games are Mario, Mario 3 and Shinobi; their gameplay data and fMRI responses are released. For in-distribution (ID) testing, we use Mario All-Stars, the visually enhanced remake of Mario that updates the graphics while preserving the original levels and basic actions. Its gameplay data are released and its fMRI responses are withheld.

### Shared documentation

**Parcels.** The 1,134 columns of the BOLD arrays are the parcels of the `cneuromod2026` atlas: 996 cortical (Schaefer 2018), 50 subcortical (Tian 2020) and 88 cerebellar (Nettekoven 2024) parcels. The atlas image and the table of parcel names are in [`atlases/`](atlases/).

**Challenge.** Website of the Algonauts Project: <https://algonautsproject.com/>.

**Source datasets.** The challenge data are a curated subset of four datasets of the [Courtois NeuroMod project](https://www.cneuromod.ca/) ([documentation](https://docs.cneuromod.ca)): [mario](https://github.com/courtois-neuromod/mario), [mariostars](https://github.com/courtois-neuromod/mariostars), [mario3](https://github.com/courtois-neuromod/mario3) and [shinobi](https://github.com/courtois-neuromod/shinobi).

**Citations.**
- Shinobi dataset: Harel et al. (2026), *Gamer in the scanner: Event-related analysis of fMRI activity during retro videogame play guided by automated annotations of game content*, Imaging Neuroscience, [doi:10.1162/IMAG.a.1256](https://doi.org/10.1162/IMAG.a.1256).
- Mario dataset: Paugam et al. (2025), bioRxiv, [doi:10.1101/2025.11.28.691119](https://doi.org/10.1101/2025.11.28.691119).
- Game controller: Harel et al. (2023), PLOS ONE, [doi:10.1371/journal.pone.0290158](https://doi.org/10.1371/journal.pone.0290158).

**Missing information**
- Add link to the Development Kit
- Add link to the challenge paper
- Add the column order of the parcels
- Add full titles and years of the citations, and the atlas references
