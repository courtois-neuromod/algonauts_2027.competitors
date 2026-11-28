# Mario

Five subjects of the Courtois NeuroMod project played 22 levels of *Super Mario Bros.* (Nintendo, 1985; NES) in the MRI scanner.

Role in the challenge: **model training**: gameplay data and fMRI responses are released.

## At a glance

| | |
|---|---|
| Game | *Super Mario Bros.* (Nintendo, 1985) |
| Console | Nintendo Entertainment System (NES) |
| Subjects | 01, 02, 03, 05, 06 |
| Sessions | 119 |
| Runs | 463 |
| Levels | 22 |
| Repetitions with a recording | 3,215 |
| Hours of gameplay | 80.4 |
| Median repetition length | 80 s (from 28 to 487 s) |
| Event rows | 577,702 |
| Labels | 73 (6 actions, 66 game events, and `Repetition`) |

| Subject | Sessions | Runs | Repetitions | Hours of gameplay |
|---|---:|---:|---:|---:|
| sub-01 | 21 | 80 | 757 | 13.1 |
| sub-02 | 22 | 95 | 660 | 16.3 |
| sub-03 | 29 | 92 | 599 | 16.1 |
| sub-05 | 22 | 97 | 616 | 17.4 |
| sub-06 | 25 | 99 | 583 | 17.5 |

## The game

Super Mario Bros. is a side-scrolling platform game. The player runs and jumps through a level from left to right, avoids or defeats enemies, collects coins and power-ups, and finishes the level by reaching the flagpole at its end.

- **Controls.** Directional pad (left, right, up, down), a jump button and a run button. The run button also throws fireballs when the player is Fire Mario.
- **Player forms.** The player starts small. A mushroom makes the player Super (one extra hit), a fire flower gives fireballs, and a star gives a short period of invincibility. A hit removes the power-up; a hit when small, or a fall into a pit, costs a life.
- **Levels.** 22 of the 32 levels of the game were used. Water levels and castle (boss) levels were left out because their mechanics differ from the rest of the game. Levels are named `w<world>l<level>` in file names:
  - World 1: `w1l1`, `w1l2`, `w1l3`
  - World 2: `w2l1`, `w2l3`
  - World 3: `w3l1`, `w3l2`, `w3l3`
  - World 4: `w4l1`, `w4l2`, `w4l3`
  - World 5: `w5l1`, `w5l2`, `w5l3`
  - World 6: `w6l1`, `w6l2`, `w6l3`
  - World 7: `w7l1`, `w7l3`
  - World 8: `w8l1`, `w8l2`, `w8l3`

## Protocol

A **run** is one continuous fMRI acquisition (about 11 minutes). A **repetition** is one attempt at a level: it starts with three lives and no power-up, and ends when the level is completed or the three lives are lost. After a death, the player resumes at the start of the level, or at its checkpoint when the level has one. A run holds 3 to 12 repetitions (median 7).

The levels were presented in two phases:

- **Discovery.** Levels were played in the game's order. Within a run, a single level was repeated until the player completed it at least once; the next run then moved on to the next level. 871 repetitions.
- **Practice.** Each run presented different levels in a pseudo-random order: a level was not presented again until all the other levels had been played. 2,344 repetitions.

The phase of each repetition is given in its summary file (`Phase`).

## Files

```
mario/
├── fmri/                                        parcellated BOLD, one file per subject
│   └── sub-XX_task-mario_space-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels_timeseries.h5
└── gamelogs/
    ├── task-mario_events.json                  description of the columns and of every label
    └── sub-XX/ses-XXX/
        ├── game_events/                         one file per run
        │   └── sub-XX_ses-XXX_task-mario_run-XX_desc-annotated_events.tsv
        └── game_replays/                        three files per repetition
            ├── sub-XX_ses-XXX_task-mario_run-XX_level-XX_rep-XXX_recording.mp4
            ├── sub-XX_ses-XXX_task-mario_run-XX_level-XX_rep-XXX_lowlevel.npy
            └── sub-XX_ses-XXX_task-mario_run-XX_level-XX_rep-XXX_summary.json
```

File names carry the subject (`sub-`), the session (`ses-`), the run (`run-`), the level (`level-`) and the repetition (`rep-`). `rep-` counts the repetitions of that level within the session, from `000`.

### Parcellated BOLD (`fmri/*.h5`)

One HDF5 file per subject, with one array per run. The arrays are named `ses-XXX_run-XX` (for example `ses-001_run-01`) and match the runs of the events files one to one (463 runs).

- Shape: (volumes, 1134 parcels), `float32`. One volume every 1.49 s (TR). Runs have 407 to 600 volumes (median 440).
- Parcels: 996 cortical (Schaefer 2018), 50 subcortical (Tian 2020) and 88 cerebellar (Nettekoven 2024) parcels. The atlas and the table of its parcels are in `atlases/` at the root of the repository.
- Preprocessing: fMRIPrep, MNI space (MNI152NLin2009cAsym), spatial smoothing (5 mm), then for each run: high-pass filtering, regression of motion (24 parameters), white matter, cerebrospinal fluid and global signals, and z-scoring. The signal is averaged within each parcel, inside the subject's grey matter mask.

```python
import h5py
with h5py.File("mario/fmri/sub-01_task-mario_space-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels_timeseries.h5") as f:
    bold = f["ses-001_run-01"][:]      # (volumes, 1134)
```

### Annotated events (`game_events/*_desc-annotated_events.tsv`)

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

Onsets and durations are computed at 60 frames per second, the rate of the videos. In the later sessions the game was displayed at the console's native rate (60.0998 Hz), so in those sessions an event can come up to about 0.1 s earlier per minute of repetition than its onset says.

### Videos (`game_replays/*_recording.mp4`)

One video per repetition: the game exactly as the subject saw and heard it. 240 × 224 pixels, 60 frames per second, with the game's audio (stereo, 44.1 kHz). Frame `k` of the video is `frame_start` = `k` in the events file.

### Low-level features (`game_replays/*_lowlevel.npy`)

Three features computed on the video, one value per video frame. The file holds a dictionary:

```python
import numpy as np
features = np.load(path, allow_pickle=True).item()
features["luminance"]        # mean brightness of the frame
features["optical_flow"]     # amount of motion between this frame and the previous one
features["audio_envelope"]   # loudness of the audio during the frame
```

### Repetition summaries (`game_replays/*_summary.json`)

One small JSON file per repetition.

| Field | Meaning |
|---|---|
| `Subject`, `Session`, `Run` | Labels of the subject, session and run, e.g. `sub-01`, `ses-002`, `run-01`. |
| `Level` | The level played, as in the file name. |
| `MP4File` | Path of the repetition's video; the same value as `stim_file` on its `Repetition` row. |
| `IndexInRun` | Position of the repetition among those of its run that have a recording, from 0. |
| `IndexGlobal`, `IndexLevel` | Position among all the repetitions of the subject, and among those of this level, in the order they were played, from 0. |
| `Phase` | Protocol phase: `discovery` or `practice`. |
| `Outcome` | How the repetition ended: `cleared` (level completed), `failed/killed` (killed by an enemy), `failed/fall` (fell into a pit), `incomplete/warp` (left through a warp zone). |
| `Duration`, `FrameCount` | Length of the repetition, in seconds and in video frames. |
| `ScoreGained` | Points gained during the repetition. |
| `LivesLost` | Lives lost during the repetition (0 to 3). |
| `HitsTaken` | Hits that cost a power-up or a life. Falls and timeouts are not hits. |
| `EnemiesDefeated` | Number of enemies defeated. |
| `CoinsCollected` | Number of coins collected. |
| `PowerupsCollected` | Number of power-ups collected. |
| `BricksSmashed` | Number of bricks smashed. |
| `DistanceTraveled` | Horizontal distance covered in the level, in pixels. |
| `AverageSpeed` | `DistanceTraveled` / `Duration`, in pixels per second. |

Outcomes in this dataset: `cleared` 1,943, `failed/killed` 777, `failed/fall` 349, `incomplete/warp` 146.

## Annotations

The annotations were extracted automatically. The controller inputs of each repetition were recorded during the scan, and each repetition was then played back in the game emulator, which reproduces it frame by frame and gives access to the state of the game at every frame (lives, score, objects on screen, etc.). Rules written for this game turn that state, and the button presses, into events. The same method and the same label names are used for the four games; see the main README for the labels that the games share.

How to read the labels:

- Names are hierarchical: the part before the first `/` is the family. In some families the last part is the name of an object, written `<enemy>`, `<item>`, `<projectile>` or `<card>` in the tables below, e.g. `EnemyOnScreen/Goomba`.
- **Count** is the number of events with that label in this dataset.
- A **point** event marks a moment and has a duration of 0. A **duration** event lasts from its onset for its duration.
- `Repetition` rows are containers: one per repetition, every other event falls inside one.
- `Screen/*` rows say what the screen shows. They follow each other without gap or overlap from the first to the last frame of a repetition, so exactly one is active at any time. `Screen/Gameplay` is the time during which the player controls the character.
- `Action/*` rows are button holds, from press to release, named by what the button does in the game.

**Container**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Repetition` | 3,215 | duration | One repetition, from its first to its last frame. Carries the path of its video in `stim_file`; every other event falls inside one. |

**Screens**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Screen/Death` | 4,945 | duration | The death animation plays after the player dies. |
| `Screen/Gameplay` | 7,987 | duration | The player controls the character during gameplay. |
| `Screen/LevelEnd` | 1,943 | duration | The level-clear sequence plays after the player finishes the stage. |
| `Screen/LevelIntro` | 6,895 | duration | The world and level number appear before gameplay begins. |
| `Screen/Transition` | 1,099 | duration | The game shows travel between areas or a fade into play. |

**Actions**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Action/Down` | 3,066 | duration | The player holds down to crouch or enter a pipe below. |
| `Action/Jump` | 154,556 | duration | The player presses jump to leap or swim upward. |
| `Action/Left` | 56,133 | duration | The player holds left to move or steer left. |
| `Action/Right` | 106,325 | duration | The player holds right to move or steer right. |
| `Action/Run` | 25,352 | duration | The player presses run to move faster or throw fireballs as Fire Mario. |
| `Action/Up` | 826 | duration | The player holds up to climb a vine. |

**Level progress**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `LevelStarted` | 3,215 | point | A new attempt begins at the start of the level. |
| `LevelCompleted` | 1,943 | point | The player reaches the goal and completes the level. |
| `LevelExited/Warp` | 146 | point | The player leaves the level through a warp pipe to a later world. |

**Player outcomes**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `PlayerDamaged` | 996 | point | The player is hit and gets hurt but survives. |
| `PlayerDied/Enemy` | 3,271 | point | The player is killed by an enemy or a harmful object. |
| `PlayerDied/Fall` | 1,674 | duration | The player falls into a pit and dies. |
| `LifeGained` | 351 | point | The player earns an extra life. |

**Player states**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `PlayerState/Fire` | 268 | duration | The player is Fire Mario and can throw fireballs. |
| `PlayerState/HitRecovery` | 996 | duration | The player blinks after being hit and is briefly invulnerable. |
| `PlayerState/Small` | 8,030 | duration | The player is small Mario, with no power-up abilities. |
| `PlayerState/Star` | 429 | duration | The player is invincible after touching a star. |
| `PlayerState/Super` | 2,141 | duration | The player is Super Mario and survives a hit by shrinking. |

**Enemies**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `EnemyOnScreen/<enemy>` | 112,896 | duration | An enemy of the named type is visible on screen, from the frame it appears to the frame it leaves the screen or is defeated. 16 enemies, listed below. |
| `EnemyDefeated/Stomp/<enemy>` | 6,657 | point | The player defeats an enemy of the named type by jumping on it. 7 enemies, listed below. |
| `EnemyDefeated/Projectile/<enemy>` | 6,319 | point | The player defeats an enemy of the named type with a projectile or another attack. 12 enemies, listed below. |
| `EnemyDefeated/Shell/<enemy>` | 489 | point | The player defeats an enemy of the named type with a moving shell. 3 enemies, listed below. |

Enemies of this game (16), with the count of each label. The label is the column name with `<enemy>` replaced by the name, e.g. `EnemyOnScreen/PiranhaPlant`. An empty cell means the label does not occur.

| Enemy | `EnemyOnScreen/<enemy>` | `EnemyDefeated/Stomp/<enemy>` | `EnemyDefeated/Projectile/<enemy>` | `EnemyDefeated/Shell/<enemy>` |
|---|---:|---:|---:|---:|
| `PiranhaPlant` | 26,550 |  | 197 |  |
| `Goomba` | 21,115 | 3,246 | 3,154 |  |
| `BulletBill` | 11,642 |  | 19 |  |
| `GreenKoopa` | 11,465 | 1,784 | 1,459 | 40 |
| `FlyingCheepCheep` | 10,039 |  | 7 |  |
| `GreenParatroopaJump` | 9,388 | 329 | 196 |  |
| `Spiny` | 8,278 |  | 14 |  |
| `HammerBro` | 4,008 |  | 826 |  |
| `RedKoopa` | 3,911 | 967 | 277 | 448 |
| `BuzzyBeetle` | 3,226 | 303 | 143 | 1 |
| `Lakitu` | 1,587 |  | 2 |  |
| `RedParatroopa` | 925 | 13 | 25 |  |
| `GreenParatroopaFly` | 235 | 15 |  |  |
| `Blooper` | 224 |  |  |  |
| `GreyCheepCheep` | 170 |  |  |  |
| `RedCheepCheep` | 133 |  |  |  |

**Items and blocks**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `ItemOnScreen/<item>` | 5,470 | duration | An item or object of the named type is visible on screen. 4 items, listed below. |
| `ItemCollected/Coin` | 36,706 | point | The player picks up a coin. |
| `ItemCollected/Powerup` | 2,924 | point | The player picks up a mushroom, flower or star power-up. |
| `BlockSmashed` | 5,322 | point | The player smashes a brick block. |

Items of this game (4), with the count of each label. The label is the column name with `<item>` replaced by the name, e.g. `ItemOnScreen/Powerup`. An empty cell means the label does not occur.

| Item | `ItemOnScreen/<item>` |
|---|---:|
| `Powerup` | 4,047 |
| `JumpspringObject` | 867 |
| `Fireworks` | 279 |
| `VineObject` | 277 |

**Level landmarks and timers**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `FlagpoleVisible` | 2,019 | point | The flagpole at the end of the level comes into view. |
| `CastleVisible` | 1,910 | point | The castle at the end of the level comes into view. |
| `PipeEntered` | 965 | point | The player enters a pipe. |
| `TimerWarningStarted` | 223 | point | The game warns that the level timer is about to run out. |

## Good to know

- Two levels (`w1l2` and `w4l2`) contain a warp zone. A repetition that left the level through a warp pipe has the outcome `incomplete/warp` and a `LevelExited/Warp` event; it is not counted as cleared.
- A death by falling into a pit (`PlayerDied/Fall`) is a durational event: it starts when the player leaves the screen and lasts until the game takes the life away, about 4 s later.
- A Piranha Plant counts as on screen only while it is out of its pipe.
- `FlagpoleVisible` and `CastleVisible` mark the moment the object enters the game's memory near the end of the level, which can be slightly before it is visible on screen.
