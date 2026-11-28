# Mario 3

Five subjects of the Courtois NeuroMod project played 80 levels of *Super Mario Bros. 3* (Nintendo, 1988; NES) in the MRI scanner. It was the last of the four games to be acquired, after Mario and Mario All-Stars.

Role in the challenge: **model training**: gameplay data and fMRI responses are released.

## At a glance

| | |
|---|---|
| Game | *Super Mario Bros. 3* (Nintendo, 1988) |
| Console | Nintendo Entertainment System (NES) |
| Subjects | 01, 02, 03, 05, 06 |
| Sessions | 89 |
| Runs | 332 |
| Levels | 80 |
| Repetitions with a recording | 4,031 |
| Repetitions without a recording | 358 |
| Hours of gameplay | 40.7 |
| Median repetition length | 24 s (from 4 to 395 s) |
| Event rows | 337,657 |
| Labels | 220 (6 actions, 213 game events, and `Repetition`) |

| Subject | Sessions | Runs | Repetitions | Hours of gameplay |
|---|---:|---:|---:|---:|
| sub-01 | 23 | 66 | 643 | 8.1 |
| sub-02 | 19 | 72 | 973 | 8.2 |
| sub-03 | 19 | 73 | 975 | 8.7 |
| sub-05 | 10 | 65 | 996 | 8.6 |
| sub-06 | 18 | 56 | 444 | 7.2 |

## The game

Super Mario Bros. 3 keeps the character and the core controls of Super Mario Bros. and adds new mechanics, longer and more varied levels, and boss fights.

- **Controls.** Directional pad (left, right, up, down), a jump button and a run button. The run button also throws fireballs, carries shells and, with some suits, attacks with the tail.
- **Player forms.** Besides Small, Super, Fire and the star, the game has suits with their own abilities: Raccoon and Tanooki (flight after a run-up, tail attack, statue form for Tanooki), Frog, and Kuribo's Shoe. A hit in a suit brings the player back to Super.
- **Other new mechanics.** P-Switches (temporarily change blocks and coins), levels that scroll on their own, levels that scroll vertically, shells that can be kicked, and a goal card to grab at the end of each level.
- **Levels.** 80 levels across the eight worlds. Each level was loaded directly: the world map is not played. Levels are named `w<world>l<level>` in file names, with names for the special stages (`Fortress`, `Tower`, `Airship`, `PiranhaPlant`, numbered when a world has several):

  | World | Levels |
  |---|---|
  | 1 | 1–6, Fortress, Airship |
  | 2 | 1–5, Fortress, Airship |
  | 3 | 1–9, Fortress 1–2, Airship |
  | 4 | 1–6, Fortress 1–2, Airship |
  | 5 | 1–9, Fortress 1–2, Tower, Airship |
  | 6 | 1–10, Fortress 1–3, Airship |
  | 7 | 1–9, Fortress 1–2, Piranha Plant 1–2, Airship |
  | 8 | 1–2, Fortress |

  Fortresses and airships include their boss fights.

## Protocol

A **run** is one continuous fMRI acquisition (about 8 minutes at the median; run length varies more than in the other games, and a few runs are very short). **In this dataset one repetition is one life**, not one attempt as in the other games: each life has its own video, its own summary file and its own `Repetition` row. Every life starts at the beginning of the level as small Mario: power-ups are not kept from one life to the next. A run holds 1 to 25 repetitions (median 12).

An **attempt** at a level is a series of up to three lives in a row; it ends when the level is completed or the third life is lost. The first life of an attempt carries a `LevelStarted` event and the following lives a `LevelRestarted` event, which is how lives can be grouped into attempts (1,574 attempts in total).

The levels were presented in two phases:

- **Discovery.** Every level was played in the game's order, with one attempt per level: the subject moved on to the next level after the attempt, whether or not the level was completed. 786 repetitions.
- **Practice.** Levels were presented in a pseudo-random order, so that every level was played once before any level was repeated. 3,245 repetitions.

The phase of each repetition is given in its summary file (`Phase`). A few deviations exist: during discovery, sub-03 replayed the first 13 levels in their second session and sub-05 replayed 7 levels in one run; during practice, the level order was sometimes restarted (for instance after an interrupted session), so some levels were repeated before all 80 had been played.

## Files

```
mario3/
├── fmri/                                        parcellated BOLD, one file per subject
│   └── sub-XX_task-mario3_space-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels_timeseries.h5
└── gamelogs/
    ├── task-mario3_events.json                  description of the columns and of every label
    └── sub-XX/ses-XXX/
        ├── game_events/                         one file per run
        │   └── sub-XX_ses-XXX_task-mario3_run-XX_desc-annotated_events.tsv
        └── game_replays/                        three files per repetition
            ├── sub-XX_ses-XXX_task-mario3_run-XX_level-XX_rep-XXX_recording.mp4
            ├── sub-XX_ses-XXX_task-mario3_run-XX_level-XX_rep-XXX_lowlevel.npy
            └── sub-XX_ses-XXX_task-mario3_run-XX_level-XX_rep-XXX_summary.json
```

File names carry the subject (`sub-`), the session (`ses-`), the run (`run-`), the level (`level-`) and the repetition (`rep-`). `rep-` counts the repetitions of that level within the session, from `000`.

### Parcellated BOLD (`fmri/*.h5`)

One HDF5 file per subject, with one array per run. The arrays are named `ses-XXX_run-XX` (for example `ses-001_run-01`) and match the runs of the events files one to one (332 runs).

- Shape: (volumes, 1134 parcels), `float32`. One volume every 1.49 s (TR). Runs have 21 to 600 volumes (median 325).
- Parcels: 996 cortical (Schaefer 2018), 50 subcortical (Tian 2020) and 88 cerebellar (Nettekoven 2024) parcels. The atlas and the table of its parcels are in `atlases/` at the root of the repository.
- Preprocessing: fMRIPrep, MNI space (MNI152NLin2009cAsym), spatial smoothing (5 mm), then for each run: high-pass filtering, regression of motion (24 parameters), white matter, cerebrospinal fluid and global signals, and z-scoring. The signal is averaged within each parcel, inside the subject's grey matter mask.

```python
import h5py
with h5py.File("mario3/fmri/sub-01_task-mario3_space-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels_timeseries.h5") as f:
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

Onsets and durations are computed at 60.0998 frames per second, the rate at which the game was displayed and the rate of the videos.

**Repetitions without a recording.** The recordings of 358 repetitions were lost during acquisition. Their `Repetition` row is kept, with `Missing File` in `stim_file`, its onset, and no video, no summary file and no event inside it. The fMRI volumes of that period exist, but what happened in the game is unknown.

### Videos (`game_replays/*_recording.mp4`)

One video per repetition: the game exactly as the subject saw and heard it. 240 × 224 pixels, 60.0998 frames per second (the console's native rate), with the game's audio (stereo, 44.1 kHz). Frame `k` of the video is `frame_start` = `k` in the events file.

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
| `Outcome` | How the repetition ended: `cleared` (level completed), `failed/killed` (killed by an enemy), `failed/fall` (fell into a pit), `failed/timeout` (time ran out), `incomplete/interrupted` (the recording stopped before the end). |
| `Duration`, `FrameCount` | Length of the repetition, in seconds and in video frames. |
| `ScoreGained` | Points gained during the repetition. |
| `HitsTaken` | Hits that cost a power-up or a life. Falls and timeouts are not hits. |
| `EnemiesStomped` | Number of enemies defeated by jumping on them. |
| `CoinsCollected` | Number of coins collected. |
| `PowerupsCollected` | Number of power-ups collected. |
| `StarsCollected` | Number of stars collected. |
| `BricksSmashed` | Number of bricks smashed. |
| `DistanceTraveled` | Horizontal distance covered in the level, in pixels. |
| `AverageSpeed` | `DistanceTraveled` / `Duration`, in pixels per second. |
| `FinalTimer` | Value of the level timer at the end of the repetition. |
| `FinalForm` | Form of the player at the end of the repetition (e.g. `small`). |
| `FlightsActivated` | Number of flights started. |
| `KuriboShoeUses` | Number of times Kuribo's Shoe was used. |
| `MaxPMeter` | Highest value reached by the run-up meter that allows flight. |

Outcomes in this dataset: `failed/killed` 2,738, `failed/fall` 926, `cleared` 277, `incomplete/interrupted` 71, `failed/timeout` 19.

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
| `Repetition` | 4,389 | duration | One repetition, from its first to its last frame. Carries the path of its video in `stim_file`; every other event falls inside one. |

**Screens**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Screen/Death` | 3,683 | duration | The death animation plays after the player dies. |
| `Screen/Gameplay` | 5,968 | duration | The player controls the character during gameplay. |
| `Screen/LevelEnd` | 277 | duration | The level-clear sequence plays after the player finishes the stage. |
| `Screen/Transition` | 1,939 | duration | The game shows travel between areas or a fade into play. |

**Actions**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Action/Down` | 4,432 | duration | The player holds down to crouch, enter pipes or slide down slopes. |
| `Action/Jump` | 87,918 | duration | The player presses jump to leap or swim, or fly and float with Raccoon or Tanooki powers. |
| `Action/Left` | 44,009 | duration | The player holds left to move or steer left. |
| `Action/Right` | 60,943 | duration | The player holds right to move or steer right. |
| `Action/Run` | 15,615 | duration | The player presses run to move faster, carry shells, throw fireballs or swing a tail. |
| `Action/Up` | 5,876 | duration | The player holds up to enter doors or climb vines. |

**Level progress**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `LevelStarted` | 1,574 | point | A new attempt begins at the start of the level. |
| `LevelRestarted` | 2,457 | point | The player restarts the level after dying. |
| `LevelCompleted` | 277 | point | The player reaches the goal and completes the level. |

**Player outcomes**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `PlayerDamaged` | 1,122 | point | The player is hit and gets hurt but survives. |
| `PlayerDied/Enemy` | 2,738 | point | The player is killed by an enemy or a harmful object. |
| `PlayerDied/Fall` | 926 | point | The player falls into a pit and dies. |
| `PlayerDied/Timeout` | 19 | point | The player dies because the level timer runs out. |
| `LifeGained` | 64 | point | The player earns an extra life. |

**Player states**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `PlayerState/Fire` | 32 | duration | The player is Fire Mario and can throw fireballs. |
| `PlayerState/Flying` | 708 | duration | The player is flying through the air. |
| `PlayerState/Frog` | 1 | duration | The player wears the Frog suit and swims easily. |
| `PlayerState/HitRecovery` | 1,069 | duration | The player blinks after being hit and is briefly invulnerable. |
| `PlayerState/KuriboShoe` | 7 | duration | The player rides inside Kuribo's Shoe, a giant hopping boot. |
| `PlayerState/Raccoon` | 197 | duration | The player is Raccoon Mario with a tail and can fly. |
| `PlayerState/Small` | 4,915 | duration | The player is small Mario, with no power-up abilities. |
| `PlayerState/Star` | 159 | duration | The player is invincible after touching a star. |
| `PlayerState/Statue` | 3 | duration | The player has turned into a stone statue. |
| `PlayerState/Super` | 1,462 | duration | The player is Super Mario and survives a hit by shrinking. |
| `PlayerState/Tanooki` | 5 | duration | The player wears the Tanooki suit and can fly or turn into a statue. |

**Enemies**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `EnemyOnScreen/<enemy>` | 39,843 | duration | An enemy of the named type is visible on screen, from the frame it appears to the frame it leaves the screen or is defeated. 89 enemies, listed below. |
| `EnemyDefeated/Stomp/<enemy>` | 1,670 | point | The player defeats an enemy of the named type by jumping on it. 12 enemies, listed below. |
| `EnemyDefeated/Projectile/<enemy>` | 2,310 | point | The player defeats an enemy of the named type with a projectile or another attack. 55 enemies, listed below. |
| `ShellStartedMoving` | 2,882 | point | A kicked shell starts sliding along the ground. |

Enemies of this game (89), with the count of each label. The label is the column name with `<enemy>` replaced by the name, e.g. `EnemyOnScreen/GreenPiranha`. An empty cell means the label does not occur.

| Enemy | `EnemyOnScreen/<enemy>` | `EnemyDefeated/Stomp/<enemy>` | `EnemyDefeated/Projectile/<enemy>` |
|---|---:|---:|---:|
| `GreenPiranha` | 3,111 |  | 328 |
| `Podoboo` | 2,093 |  | 4 |
| `RedTroopa` | 1,812 | 499 | 61 |
| `VenusFireTrap` | 1,774 |  | 24 |
| `GreenTroopa` | 1,716 | 249 | 315 |
| `BusterBeetle` | 1,707 |  | 451 |
| `Goomba` | 1,628 | 436 | 50 |
| `BulletBill` | 1,434 |  | 49 |
| `GreenCheep` | 1,299 |  | 2 |
| `RotodiscClockwise` | 1,214 |  |  |
| `GreenPiranhaFire` | 1,178 |  | 12 |
| `RedPiranha` | 1,146 |  | 26 |
| `ParatroopaGreenHop` | 1,003 | 28 | 10 |
| `SpinyEgg` | 840 | 1 | 19 |
| `DryBones` | 829 |  | 1 |
| `RotodiscCounterClockwise` | 820 |  |  |
| `PileDriver` | 764 |  | 224 |
| `RockyWrench` | 707 |  | 97 |
| `RedPiranhaFlipped` | 620 |  | 7 |
| `Spike` | 589 |  | 119 |
| `ParaGoomba` | 505 | 30 | 13 |
| `BobOmb` | 489 |  | 34 |
| `AirshipPropeller` | 469 |  |  |
| `ChainChomp` | 463 |  | 13 |
| `Thwomp` | 456 |  |  |
| `Spiny` | 453 |  | 22 |
| `Nipper` | 431 |  | 27 |
| `GreenPiranhaFlipped` | 423 |  | 6 |
| `ParaBeetle` | 414 |  |  |
| `FlyingRedParatroopa` | 389 |  | 7 |
| `BigRedPiranha` | 363 |  | 10 |
| `Boo` | 350 |  | 1 |
| `FireSnake` | 333 |  | 13 |
| `FireJetUpward` | 311 |  |  |
| `BigGreenTroopa` | 308 | 77 | 14 |
| `BigRedTroopa` | 301 | 138 | 7 |
| `BigGreenHopper` | 296 | 26 | 1 |
| `PiranhaSidewaysLeft` | 293 |  |  |
| `NipperHopping` | 290 |  | 35 |
| `ChargingCheepCheep` | 279 |  | 45 |
| `ParaGoombaWithMicros` | 254 | 3 | 6 |
| `BigGreenPiranha` | 254 |  | 6 |
| `CheepCheepPool2Pool2` | 252 |  | 6 |
| `BuzzyBeetle` | 247 | 56 | 65 |
| `BooStretchFlip` | 243 |  |  |
| `BlooperChildShoot` | 215 |  |  |
| `BigBertha` | 204 |  | 2 |
| `FireJetRight` | 200 |  |  |
| `Lakitu` | 198 |  | 16 |
| `BigGoomba` | 196 | 127 | 16 |
| `BigBerthaBirther` | 194 |  |  |
| `CheepCheepHopper` | 189 |  | 26 |
| `Patooie` | 185 |  | 3 |
| `Blooper` | 181 |  |  |
| `PodobooCeiling` | 159 |  | 1 |
| `BooStretch` | 158 |  |  |
| `PiranhaSpikeBall` | 155 |  | 2 |
| `RotodiscDualCounterClockwise` | 148 |  |  |
| `FireJetLeft` | 145 |  |  |
| `VenusFireTrapCeiling` | 138 |  |  |
| `FireChomp` | 133 |  | 20 |
| `BulletBillHoming` | 125 |  | 6 |
| `RotodiscDualOppose2` | 120 |  |  |
| `LavaLotus` | 119 |  |  |
| `HeavyBro` | 117 |  | 16 |
| `TinyCheepCheep` | 116 |  |  |
| `BoomerangBro` | 112 |  | 25 |
| `FireJetUpsideDown` | 103 |  |  |
| `GoombaInShoe` | 99 |  | 12 |
| `PiranhaSidewaysRight` | 92 |  |  |
| `ThwompLeftSlide` | 89 |  |  |
| `ThwompRightSlide` | 81 |  |  |
| `FlyingGreenParatroopa` | 79 |  |  |
| `SpinyEggDud` | 71 |  | 4 |
| `GreenPiranhaFireCeiling` | 60 |  | 15 |
| `TwirlingPeriodic` | 58 |  |  |
| `CheepCheepPool2Pool` | 52 |  | 7 |
| `EnemySun` | 51 |  |  |
| `BossKoopaling` | 43 |  |  |
| `BoomBoomJump` | 40 |  |  |
| `BoomBoomQBall` | 40 |  |  |
| `RotodiscDual` | 39 |  |  |
| `BoomBoomFly` | 37 |  |  |
| `BlooperWithKids` | 36 |  |  |
| `HotFootShy` | 33 |  |  |
| `TwirlingBuzzy` | 28 |  | 4 |
| `JumpingCheepCheep` | 26 |  | 3 |
| `TwirlingSpiny` | 16 |  | 2 |
| `BossAttack` | 13 |  |  |

**Projectiles**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `ProjectileOnScreen/<projectile>` | 21,937 | duration | A projectile of the named type (thrown by an enemy or a cannon) is visible on screen. 18 projectiles, listed below. |

Projectiles of this game (18), with the count of each label. The label is the column name with `<projectile>` replaced by the name, e.g. `ProjectileOnScreen/BrickDebris`. An empty cell means the label does not occur.

| Projectile | `ProjectileOnScreen/<projectile>` |
|---|---:|
| `BrickDebris` | 6,046 |
| `PiranhaFireball` | 4,169 |
| `Bubble` | 3,925 |
| `CannonBall` | 3,467 |
| `LavaLotusFire` | 750 |
| `Hammer` | 711 |
| `MicroGoomba` | 589 |
| `BlooperKid` | 564 |
| `Wrench` | 410 |
| `ExplosionStar` | 320 |
| `Boomerang` | 260 |
| `WandBlast` | 222 |
| `SpikeBall` | 203 |
| `FireChompFire` | 119 |
| `Poof` | 81 |
| `PoppedOutCoin` | 79 |
| `RecoveredWand` | 17 |
| `KuriboShoe` | 5 |

**Items and blocks**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `ItemOnScreen/<item>` | 2,655 | duration | An item or object of the named type is visible on screen. 5 items, listed below. |
| `ItemCollected/Coin` | 9,357 | point | The player picks up a coin. |
| `ItemCollected/Powerup` | 1,709 | point | The player picks up a power-up such as a mushroom, flower or leaf. |
| `BlockSmashed` | 860 | point | The player smashes a brick block. |
| `GoalCardCollected/<card>` | 277 | point | The player takes the goal card at the end of the level; the name says which card. 3 cards, listed below. |

Items of this game (5), with the count of each label. The label is the column name with `<item>` replaced by the name, e.g. `ItemOnScreen/Mushroom`. An empty cell means the label does not occur.

| Item | `ItemOnScreen/<item>` |
|---|---:|
| `Mushroom` | 1,906 |
| `Starman` | 332 |
| `SuperLeaf` | 269 |
| `1Up` | 96 |
| `FireFlower` | 52 |

Goal cards of this game (3), with the count of each label. The label is the column name with `<card>` replaced by the name, e.g. `GoalCardCollected/1Up`. An empty cell means the label does not occur.

| Card | `GoalCardCollected/<card>` |
|---|---:|
| `1Up` | 139 |
| `Flower` | 86 |
| `Star` | 52 |

**Level landmarks and timers**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `GoalCardVisible` | 284 | point | The goal card at the end of the level comes into view. |
| `PSwitchStarted` | 67 | duration | The player presses a P-Switch and bricks turn into coins. |
| `PSwitchExpired` | 67 | point | The P-Switch effect wears off and the coins turn back into bricks. |
| `AutoScrollStarted` | 955 | point | The screen starts scrolling on its own and pushes the player forward. |

## Good to know

- 358 repetitions have no recording (`Missing File`, see above), so some attempts are incomplete in the files.
- The level is completed when the goal card is collected (`LevelCompleted`, with `GoalCardCollected/*` naming the card). Most repetitions end with a death: 277 of 4,031 are `cleared`.
- 71 repetitions have the outcome `incomplete/interrupted`: the recording stopped before the life ended, usually because the run ended.
- Because the game scrolls vertically, an object counts as on screen only when it is inside the picture both horizontally and vertically.
- The suit rows (`PlayerState/Small`, `Super`, `Fire`, `Raccoon`, `Frog`, `Tanooki`) are mutually exclusive; `PlayerState/Flying`, `Statue`, `KuriboShoe`, `Star` and `HitRecovery` can overlap them.
