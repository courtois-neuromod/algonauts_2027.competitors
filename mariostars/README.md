# Mario All-Stars

Five subjects of the Courtois NeuroMod project played 22 levels of the *Super Mario Bros.* remake included in *Super Mario All-Stars* (Nintendo, 1993; SNES) in the MRI scanner. These are the same 22 levels as in the Mario dataset, which the subjects had completed before: the level layouts are the same, the graphics and the sound are redone.

Role in the challenge: **in-distribution (ID) test**: gameplay data are released, fMRI responses are withheld.

## At a glance

| | |
|---|---|
| Game | the *Super Mario Bros.* remake of *Super Mario All-Stars* (Nintendo, 1993) |
| Console | Super Nintendo (SNES) |
| Subjects | 01, 02, 03, 05, 06 |
| Sessions | 49 |
| Runs | 178 |
| Levels | 22 |
| Repetitions with a recording | 1,212 |
| Hours of gameplay | 30.7 |
| Median repetition length | 83 s (from 32 to 363 s) |
| Event rows | 208,224 |
| Labels | 72 (6 actions, 65 game events, and `Repetition`) |

| Subject | Sessions | Runs | Repetitions | Hours of gameplay |
|---|---:|---:|---:|---:|
| sub-01 | 6 | 25 | 237 | 4.1 |
| sub-02 | 12 | 32 | 229 | 5.5 |
| sub-03 | 12 | 35 | 217 | 6.0 |
| sub-05 | 6 | 40 | 255 | 7.2 |
| sub-06 | 13 | 46 | 274 | 7.9 |

## The game

The game is the 16-bit remake of Super Mario Bros.: a side-scrolling platform game in which the player runs and jumps through a level from left to right, avoids or defeats enemies, collects coins and power-ups, and finishes the level by reaching the flagpole at its end.

- **Controls.** Directional pad (left, right, up, down), a jump button and a run button. The run button also throws fireballs when the player is Fire Mario.
- **Player forms.** The player starts small. A mushroom makes the player Super (one extra hit), a fire flower gives fireballs, and a star gives a short period of invincibility. A hit removes the power-up; a hit when small, or a fall into a pit, costs a life.
- **Levels.** The 22 levels of the Mario dataset: all levels of the eight worlds except the water levels (2-2, 7-2) and the castle levels (x-4). Levels are named `w<world>l<level>` in file names (`w1l1`, `w1l2`, `w1l3`, `w2l1`, `w2l3`, `w3l1` … `w8l3`).

**Differences from the NES original (the Mario dataset):**

- **Graphics.** Sprites and tiles are redrawn, with detailed backgrounds and parallax scrolling in place of flat colours. The picture is slightly wider (256 instead of 240 pixels).
- **Sound.** The music is re-arranged and most sound effects are different. When little time remains, a warning plays and the music speeds up.
- **Gameplay.** Level layouts, enemies and items are the same. Small changes include Mario briefly rising after breaking a brick and the upper half of Piranha Plants hurting Mario.

## Protocol

A **run** is one continuous fMRI acquisition (about 11 minutes). A **repetition** is one attempt at a level: it starts with three lives and no power-up, and ends when the level is completed or the three lives are lost. After a death, the player resumes at the start of the level, or at its checkpoint when the level has one. A run holds 4 to 11 repetitions (median 7).

There is only one phase, **practice**: the subjects had learned the levels in the Mario dataset. Levels were presented in a pseudo-random order, so that every level was played once before any level was repeated. All 1,212 repetitions have `Phase` = `practice` in their summary file.

## Files

```
mariostars/
├── fmri/                                        parcellated BOLD, one file per subject
│   └── sub-XX_task-mariostars_space-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels_timeseries.h5
└── gamelogs/
    ├── task-mariostars_events.json                  description of the columns and of every label
    └── sub-XX/ses-XXX/
        ├── game_events/                         one file per run
        │   └── sub-XX_ses-XXX_task-mariostars_run-XX_desc-annotated_events.tsv
        └── game_replays/                        three files per repetition
            ├── sub-XX_ses-XXX_task-mariostars_run-XX_level-XX_rep-XXX_recording.mp4
            ├── sub-XX_ses-XXX_task-mariostars_run-XX_level-XX_rep-XXX_lowlevel.npy
            └── sub-XX_ses-XXX_task-mariostars_run-XX_level-XX_rep-XXX_summary.json
```

File names carry the subject (`sub-`), the session (`ses-`), the run (`run-`), the level (`level-`) and the repetition (`rep-`). `rep-` counts the repetitions of that level within the session, from `000`.

### Parcellated BOLD (`fmri/*.h5`)

> The fMRI responses of this game are the test set of the challenge: they are not given to participants during the challenge. The description below applies to the files as they exist in the repository.

One HDF5 file per subject, with one array per run. The arrays are named `ses-XXX_run-XX` (for example `ses-001_run-01`) and match the runs of the events files one to one (178 runs).

- Shape: (volumes, 1134 parcels), `float32`. One volume every 1.49 s (TR). Runs have 407 to 600 volumes (median 439).
- Parcels: 996 cortical (Schaefer 2018), 50 subcortical (Tian 2020) and 88 cerebellar (Nettekoven 2024) parcels. The atlas and the table of its parcels are in `atlases/` at the root of the repository.
- Preprocessing: fMRIPrep, MNI space (MNI152NLin2009cAsym), spatial smoothing (5 mm), then for each run: high-pass filtering, regression of motion (24 parameters), white matter, cerebrospinal fluid and global signals, and z-scoring. The signal is averaged within each parcel, inside the subject's grey matter mask.

```python
import h5py
with h5py.File("mariostars/fmri/sub-01_task-mariostars_space-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels_timeseries.h5") as f:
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

Onsets and durations are computed at 60.0988 frames per second, the rate at which the game was displayed and the rate of the videos.

### Videos (`game_replays/*_recording.mp4`)

One video per repetition: the game exactly as the subject saw and heard it. 256 × 224 pixels, 60.0988 frames per second (the console's native rate), with the game's audio (stereo, 44.1 kHz). Frame `k` of the video is `frame_start` = `k` in the events file.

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
| `Phase` | Protocol phase: always `practice`. |
| `Outcome` | How the repetition ended: `cleared` (level completed), `failed/killed` (killed by an enemy), `failed/fall` (fell into a pit), `incomplete/warp` (left through a warp zone). |
| `Duration`, `FrameCount` | Length of the repetition, in seconds and in video frames. |
| `ScoreGained` | Points gained during the repetition. |
| `LivesLost` | Lives lost during the repetition (0 to 3). |
| `HitsTaken` | Hits that cost a power-up or a life. Falls and timeouts are not hits. |
| `EnemiesDefeated` | Number of enemies defeated. |
| `CoinsCollected` | Number of coins collected. |
| `PowerupsCollected` | Number of power-ups collected. |
| `StarsCollected` | Number of stars collected. |
| `BricksSmashed` | Number of bricks smashed. |
| `DistanceTraveled` | Horizontal distance covered in the level, in pixels. |
| `AverageSpeed` | `DistanceTraveled` / `Duration`, in pixels per second. |
| `FinalTimer` | Value of the level timer at the end of the repetition. |
| `FinalForm` | Form of the player at the end of the repetition (e.g. `small`). |

Outcomes in this dataset: `cleared` 871, `failed/killed` 188, `incomplete/warp` 81, `failed/fall` 72.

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
| `Repetition` | 1,212 | duration | One repetition, from its first to its last frame. Carries the path of its video in `stim_file`; every other event falls inside one. |

**Screens**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Screen/Death` | 1,402 | duration | The death animation plays after the player dies. |
| `Screen/Gameplay` | 2,699 | duration | The player controls the character during gameplay. |
| `Screen/LevelEnd` | 871 | duration | The level-clear sequence plays after the player finishes the stage. |
| `Screen/LevelIntro` | 2,355 | duration | The world and level number appear before gameplay begins. |
| `Screen/Transition` | 425 | duration | The game shows travel between areas or a fade into play. |

**Actions**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Action/Down` | 764 | duration | The player holds down to crouch or enter a pipe below. |
| `Action/Jump` | 57,336 | duration | The player presses jump to leap or swim upward. |
| `Action/Left` | 19,725 | duration | The player holds left to move or steer left. |
| `Action/Right` | 36,617 | duration | The player holds right to move or steer right. |
| `Action/Run` | 11,319 | duration | The player presses run to move faster or throw fireballs as Fire Mario. |
| `Action/Up` | 211 | duration | The player holds up to climb a vine. |

**Level progress**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `LevelStarted` | 1,212 | point | A new attempt begins at the start of the level. |
| `LevelCompleted` | 871 | point | The player reaches the goal and completes the level. |
| `LevelExited/Warp` | 81 | point | The player leaves the level through a warp pipe to a later world. |

**Player outcomes**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `PlayerDamaged` | 339 | point | The player is hit and gets hurt but survives. |
| `PlayerDied/Enemy` | 911 | point | The player is killed by an enemy or a harmful object. |
| `PlayerDied/Fall` | 491 | duration | The player falls into a pit and dies. |
| `LifeGained` | 238 | point | The player earns an extra life. |

**Player states**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `PlayerState/Fire` | 134 | duration | The player is Fire Mario and can throw fireballs. |
| `PlayerState/HitRecovery` | 540 | duration | The player blinks after being hit and is briefly invulnerable. |
| `PlayerState/Small` | 2,762 | duration | The player is small Mario, with no power-up abilities. |
| `PlayerState/Star` | 204 | duration | The player is invincible after touching a star. |
| `PlayerState/Super` | 853 | duration | The player is Super Mario and survives a hit by shrinking. |

**Enemies**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `EnemyOnScreen/<enemy>` | 35,459 | duration | An enemy of the named type is visible on screen, from the frame it appears to the frame it leaves the screen or is defeated. 16 enemies, listed below. |
| `EnemyDefeated/Stomp/<enemy>` | 2,481 | point | The player defeats an enemy of the named type by jumping on it. 10 enemies, listed below. |
| `EnemyDefeated/Projectile/<enemy>` | 3,273 | point | The player defeats an enemy of the named type with a projectile or another attack. 11 enemies, listed below. |
| `EnemyDefeated/Shell/<enemy>` | 202 | point | The player defeats an enemy of the named type with a moving shell. 2 enemies, listed below. |

Enemies of this game (16), with the count of each label. The label is the column name with `<enemy>` replaced by the name, e.g. `EnemyOnScreen/Goomba`. An empty cell means the label does not occur.

| Enemy | `EnemyOnScreen/<enemy>` | `EnemyDefeated/Stomp/<enemy>` | `EnemyDefeated/Projectile/<enemy>` | `EnemyDefeated/Shell/<enemy>` |
|---|---:|---:|---:|---:|
| `Goomba` | 8,944 | 1,253 | 1,745 |  |
| `BulletBill` | 6,072 | 7 | 27 |  |
| `GreenKoopa` | 4,334 | 713 | 726 | 10 |
| `GreenParatroopaJump` | 3,211 | 73 | 134 |  |
| `PiranhaPlant` | 3,002 |  | 96 |  |
| `FlyingCheepCheep` | 2,732 | 2 | 3 |  |
| `Spiny` | 2,521 |  | 15 |  |
| `RedKoopa` | 1,282 | 321 | 114 | 192 |
| `BuzzyBeetle` | 1,151 | 104 | 73 |  |
| `HammerBro` | 1,096 | 2 | 321 |  |
| `Lakitu` | 433 |  |  |  |
| `RedParatroopa` | 372 | 4 | 19 |  |
| `GreyCheepCheep` | 127 |  |  |  |
| `GreenParatroopaFly` | 116 | 2 |  |  |
| `Blooper` | 56 |  |  |  |
| `RedCheepCheep` | 10 |  |  |  |

**Items and blocks**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `ItemOnScreen/<item>` | 1,953 | duration | An item or object of the named type is visible on screen. 2 items, listed below. |
| `ItemCollected/Coin` | 14,848 | point | The player picks up a coin. |
| `ItemCollected/Powerup` | 1,191 | point | The player picks up a mushroom, flower or star power-up. |
| `BlockSmashed` | 1,966 | point | The player smashes a brick block. |

Items of this game (2), with the count of each label. The label is the column name with `<item>` replaced by the name, e.g. `ItemOnScreen/Fireworks`. An empty cell means the label does not occur.

| Item | `ItemOnScreen/<item>` |
|---|---:|
| `Fireworks` | 1,395 |
| `JumpspringObject` | 558 |

**Level landmarks and timers**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `FlagpoleVisible` | 860 | point | The flagpole at the end of the level comes into view. |
| `CastleVisible` | 860 | point | The castle at the end of the level comes into view. |
| `PipeEntered` | 347 | point | The player enters a pipe. |
| `TimerWarningStarted` | 1,212 | point | The game warns that the level timer is about to run out. |

## Good to know

- Two levels (`w1l2` and `w4l2`) contain a warp zone. A repetition that left the level through a warp pipe has the outcome `incomplete/warp` and a `LevelExited/Warp` event; it is not counted as cleared.
- A death by falling into a pit (`PlayerDied/Fall`) is a durational event: it starts when the player leaves the screen (estimated within 0.4 s) and lasts until the game takes the life away, about 4 s later.
- The start and end of the level's title card (`Screen/LevelIntro`) are accurate to about 0.5 s, because this version fades the screen in and out.
- About 10% of the `EnemyOnScreen/BulletBill` events are expected to be the cannon that fires the bullets and not a bullet. A Piranha Plant counts as on screen during its whole cycle, including while it is hidden in its pipe. Both differ from the Mario dataset, where these cases are handled.
- `TimerWarningStarted` has as many rows as there are repetitions here (1,212), against a few hundred in Mario: the two versions do not start the warning at the same moment, so this label is not comparable between them.
