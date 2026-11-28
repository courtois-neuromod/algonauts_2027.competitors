# Shinobi

Three subjects of the Courtois NeuroMod project played three levels of *Shinobi III: Return of the Ninja Master* (Sega, 1993; Sega Genesis) in the MRI scanner. It was the first of the four games to be acquired. A fourth subject (sub-04) played only this game and is not part of the challenge data.

Role in the challenge: **model training**: gameplay data and fMRI responses are released.

## At a glance

| | |
|---|---|
| Game | *Shinobi III: Return of the Ninja Master* (Sega, 1993) |
| Console | Sega Genesis |
| Subjects | 01, 02, 06 |
| Sessions | 35 |
| Runs | 153 |
| Levels | 3 |
| Repetitions with a recording | 484 |
| Repetitions without a recording | 114 |
| Hours of gameplay | 22.9 |
| Median repetition length | 162 s (from 25 to 381 s) |
| Event rows | 183,953 |
| Labels | 26 (7 actions, 18 game events, and `Repetition`) |

| Subject | Sessions | Runs | Repetitions | Hours of gameplay |
|---|---:|---:|---:|---:|
| sub-01 | 12 | 53 | 201 | 7.9 |
| sub-02 | 12 | 53 | 183 | 8.0 |
| sub-06 | 11 | 47 | 100 | 7.0 |

## The game

Shinobi III is a side-scrolling action game. The player controls a ninja who moves through a level, defeats enemies with a sword or by throwing shurikens, and avoids their attacks. The player has a health bar: each hit removes some health, and the life is lost when the bar is empty or when the player falls into a pit.

- **Controls.** Directional pad (left, right, up, down), a jump button, an attack button (shuriken throw, or sword when an enemy is close) and a ninjutsu button (a special attack with very few uses, rarely pressed).
- **Levels.** Three levels were selected because their core mechanics are similar. They are named `1`, `4` and `5` in file names:

  | Level | In the original game | Bosses |
  |---|---|---|
  | `1` | Round 1 | one mini-boss and one boss |
  | `4` | beginning of Round 4 | none |
  | `5` | beginning of Round 5 | one mini-boss |

## Protocol

A **run** is one continuous fMRI acquisition (about 11 minutes). A **repetition** is one attempt at a level with a single life (one full health bar): it ends when the level is completed or the life is lost. A run holds 1 to 5 repetitions with a recording (median 3).

Before the first scanning session, the subjects trained on the same three levels at home, at their own pace and with no imposed schedule. Those training sessions are not part of the challenge data.

In the scanner there are no phases. The three levels were played in a fixed order, in a loop: 1 → 4 → 5 → 1 → … A new repetition started right after the previous one ended, on the next level of the loop. A run stopped when the next repetition would have started after the 10-minute mark, so the length of a run varies. `Phase` is empty (`null`) in the summary files.

Repetitions with a recording, per level: level 1: 208, level 4: 158, level 5: 118.

## Files

```
shinobi/
├── fmri/                                        parcellated BOLD, one file per subject
│   └── sub-XX_task-shinobi_space-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels_timeseries.h5
└── gamelogs/
    ├── task-shinobi_events.json                  description of the columns and of every label
    └── sub-XX/ses-XXX/
        ├── game_events/                         one file per run
        │   └── sub-XX_ses-XXX_task-shinobi_run-XX_desc-annotated_events.tsv
        └── game_replays/                        three files per repetition
            ├── sub-XX_ses-XXX_task-shinobi_run-XX_level-XX_rep-XXX_recording.mp4
            ├── sub-XX_ses-XXX_task-shinobi_run-XX_level-XX_rep-XXX_lowlevel.npy
            └── sub-XX_ses-XXX_task-shinobi_run-XX_level-XX_rep-XXX_summary.json
```

File names carry the subject (`sub-`), the session (`ses-`), the run (`run-`), the level (`level-`) and the repetition (`rep-`). `rep-` counts the repetitions of that level within the session, from `000`.

### Parcellated BOLD (`fmri/*.h5`)

One HDF5 file per subject, with one array per run. The arrays are named `ses-XXX_run-XX` (for example `ses-002_run-01`) and match the runs of the events files one to one (153 runs).

- Shape: (volumes, 1134 parcels), `float32`. One volume every 1.49 s (TR). Runs have 169 to 551 volumes (median 443).
- Parcels: 996 cortical (Schaefer 2018), 50 subcortical (Tian 2020) and 88 cerebellar (Nettekoven 2024) parcels. The atlas and the table of its parcels are in `atlases/` at the root of the repository.
- Preprocessing: fMRIPrep, MNI space (MNI152NLin2009cAsym), spatial smoothing (5 mm), then for each run: high-pass filtering, regression of motion (24 parameters), white matter, cerebrospinal fluid and global signals, and z-scoring. The signal is averaged within each parcel, inside the subject's grey matter mask.

```python
import h5py
with h5py.File("shinobi/fmri/sub-01_task-shinobi_space-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels_timeseries.h5") as f:
    bold = f["ses-002_run-01"][:]      # (volumes, 1134)
```

### Annotated events (`game_events/*_desc-annotated_events.tsv`)

One tab-separated file per run: everything that happened in the game during the run, on the time axis of the fMRI run. Empty cells mean "not applicable".

| Column | Content |
|---|---|
| `trial_type` | The label of the event (see Annotations below). |
| `onset` | Start of the event, in seconds from the start of the fMRI run. Volume `i` of the BOLD array (from 0) covers `i × 1.49` to `(i + 1) × 1.49` seconds. |
| `duration` | Duration in seconds; 0 for an event that marks a moment. On a `Repetition` row, the length of the repetition's video. |
| `logged_duration` | On a `Repetition` row, the duration of the repetition logged by the task during the scan; also set when the recording is missing. Empty on the other rows. |
| `onset_in_video` | Start of the event in the repetition's video, in seconds from its first frame. |
| `frame_start`, `frame_stop` | First and last video frame of the event, counted from the start of its repetition. |
| `button` | For an `Action/*` event, the controller button that was pressed. |
| `stim_file` | On a `Repetition` row only: the path of the repetition's video, relative to `gamelogs/`. |

Every row other than a `Repetition` row belongs to the repetition whose window (`onset` to `onset + duration`) contains it. The BOLD array covers the whole run, including the pauses between repetitions.

Onsets and durations are computed at 60 frames per second, the rate at which the game was displayed and the rate of the videos.

**Repetitions without a recording.** The recordings of 114 repetitions were lost during acquisition. Their `Repetition` row is kept, with `Missing File` in `stim_file`, its onset, and no video, no summary file and no event inside it. The fMRI volumes of that period exist, but what happened in the game is unknown.

### Videos (`game_replays/*_recording.mp4`)

One video per repetition: the game exactly as the subject saw and heard it. 320 × 224 pixels, 60 frames per second, with the game's audio (stereo, 44.1 kHz). Frame `k` of the video is `frame_start` = `k` in the events file.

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
| `Phase` | Protocol phase: always `null` (no phases). |
| `Outcome` | How the repetition ended: `cleared` (level completed), `failed/killed` (killed by an enemy), `failed/fall` (fell into a pit). |
| `Duration`, `FrameCount` | Length of the repetition, in seconds and in video frames. |
| `ScoreGained` | Points gained during the repetition. |
| `HealthLost` | Health lost during the repetition. |
| `ShurikensThrown` | Number of shurikens thrown. |
| `EnemiesDefeated` | Number of enemies defeated. |

Outcomes in this dataset: `cleared` 403, `failed/fall` 73, `failed/killed` 8.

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
| `Repetition` | 598 | duration | One repetition, from its first to its last frame. Carries the path of its video in `stim_file`; every other event falls inside one. |

**Screens**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Screen/Death` | 81 | duration | The death animation plays after the player dies. |
| `Screen/GameOver` | 6 | duration | The GAME OVER screen appears after the last life is lost. |
| `Screen/Gameplay` | 898 | duration | The player controls the character during gameplay. |
| `Screen/LevelEnd` | 403 | duration | The level-clear sequence plays after the player finishes the stage. |
| `Screen/Transition` | 470 | duration | The game shows travel between areas or a fade into play. |

**Actions**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Action/Attack` | 42,043 | duration | The player presses attack to strike nearby enemies or throw shuriken; holding it guards. |
| `Action/Down` | 17,706 | duration | The player holds down to crouch or presses down with jump to drop from overhead supports. |
| `Action/Jump` | 36,768 | duration | The player presses jump to leap, double-jump or kick off a wall. |
| `Action/Left` | 9,611 | duration | The player holds left to move or steer left. |
| `Action/Ninjutsu` | 19 | duration | The player presses ninjutsu to cast the selected ninja spell. |
| `Action/Right` | 38,575 | duration | The player holds right to move or steer right. |
| `Action/Up` | 4,728 | duration | The player presses up with jump to grab a ceiling, rope or overhead beam. |

**Level progress**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `LevelStarted` | 484 | point | A new attempt begins at the start of the level. |
| `LevelCompleted` | 403 | point | The player reaches the goal and completes the level. |

**Player outcomes**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `PlayerDamaged` | 1,489 | point | The player is hit and gets hurt but survives. |
| `PlayerDied/Enemy` | 8 | point | The player dies after running out of energy. |
| `PlayerDied/Fall` | 73 | duration | The player falls into a pit or into water and dies. |
| `LifeGained` | 131 | point | The player earns an extra life. |
| `HealthGained` | 491 | point | The player picks up a recovery item and heals. |

**Player states**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `PlayerState/HitRecovery` | 1,489 | duration | The player blinks after being hit and is briefly invulnerable. |
| `PlayerState/Normal` | 540 | duration | The player controls the ninja in his usual form. |

**Enemies**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `EnemyDefeated` | 13,931 | point | The player defeats an enemy during combat. |

**Projectiles**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `ProjectileAppeared/Shuriken` | 10,682 | point | The player throws a shuriken through the air. |

**Items and blocks**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `ItemCollected/Shurikens` | 2,318 | point | The player collects shuriken ammunition to replenish the supply. |

**Level landmarks and timers**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `WeaponPowerupStarted/Ninjutsu` | 8 | point | The player casts ninjutsu magic using an available spell. |

## Good to know

- **The annotations of this game are less detailed than those of the Mario games**, because much less is known about how the game stores its state. In particular there is no information on which enemies are on screen: there is no `EnemyOnScreen` label.
- `EnemyDefeated` does not say which enemy was defeated. It is detected from the points the game awards and covers only the four documented enemy values, so about a third of the scoring events (bosses and bonuses among them) have no row.
- `LevelCompleted` is detected from the fade at the end of the level. A cleared repetition whose recording stopped just before that fade has no `LevelCompleted` row, although its summary file says `cleared`.
- 114 repetitions have no recording (`Missing File`, see above). Their `Repetition` row keeps the duration logged by the task in `logged_duration`, a column that exists only in this dataset.
- `PlayerState/Normal` covers every stretch of play in which the player is alive; it is present so that every game has a player state for every frame of play.
