# Super Mario Bros. 3 (`mario3`)

*Super Mario Bros. 3* is a side-scrolling platformer released by Nintendo for the Nintendo Entertainment System (NES) in 1988. Five subjects from the Courtois Project on Neural Modelling (CNeuroMod) played 80 levels of the game in the MRI scanner. It was the last of the four games to be acquired, after *Shinobi III*, *Super Mario Bros.*, and *Super Mario All-Stars*.

<p align="center">
  <img src="game_overview_mario3.png" alt="Super Mario Bros. 3 levels and sessions" width="100%">
</p>

*Top, one frame from a sub-01 gameplay video of each included level. Bottom, the levels each subject played in each scanning session, with levels as rows (grouped by world) and sessions as columns. The darkest shade marks the first session in which a level appears, and lighter shades give the number of gameplay videos in that session. The staircase of dark cells is the discovery phase, and the sessions after it are the practice phase (see [Protocol and level sequence](../DATASET.md#protocol-and-level-sequence)). A level's first appearance in the data does not show whether the subject had played it before.*

## Dataset at a glance

| Field | Dataset |
|---|---|
| Game | *Super Mario Bros. 3* (Nintendo, 1988) |
| Game identifier and platform | `SuperMarioBros3-Nes` (Nintendo Entertainment System, NES) |
| Subjects | `sub-01`, `sub-02`, `sub-03`, `sub-05`, `sub-06` |
| Scanning sessions | 89 |
| fMRI runs | 332 |
| Levels | 80 |
| Gameplay videos | 4,031 (one gameplay video = one life; 1,574 level attempts); another 358 were lost during data collection (see [section 6](#6-data-completeness-and-limitations)) |
| Hours of gameplay | 40.7 |
| Hours of fMRI | 47.0 |
| Median gameplay video length | 24 s (from 4 to 395 s) |
| Data streams | Video, audio, controller actions, game event annotations, fMRI |
| Video frame rate | 60.0998 frames per second (the console's native rate) |
| fMRI repetition time (TR) | 1.49 s |
| Event rows | 337,657 |
| Labels | 220 (6 controller actions, 213 game events, and `Repetition`) |

> [!NOTE]
> **What sets *Super Mario Bros. 3* apart**
>
> - **Levels and gameplay videos.** One gameplay video is one life, so one level attempt can span up to three gameplay videos. The game has far more levels than the other games (80), and its gameplay videos are typically short (median 24 s).
> - **Player forms and mechanics.** Suits (Raccoon, Tanooki, Frog, Kuribo's Shoe), P-Switches, levels that scroll on their own or vertically, and the goal card occur in no other game of the dataset.
> - **Annotations.** The largest game event vocabulary of the four games, with 213 labels. 182 of them occur in no other game, so an encoding model trained on the other games has never seen them.
> - **Missing gameplay videos.** 358 gameplay videos have no video file or annotations.

> [!NOTE]
> **Challenge role.** One of the three model training games. Its gameplay data and fMRI responses are released. See [section 7](#7-challenge-split).

---

## 1. About the game

The player controls Mario through a series of themed worlds on his way to confront Bowser and rescue Princess Peach. In the original game, a world map connects the individual levels; within each level, the player navigates platforms and hazards while avoiding or defeating enemies. Running and jumping remain central, but power-ups introduce additional ways to move and attack, including a raccoon form that allows brief flight and a slower descent. Coins and items can be collected along the way, and some objects, such as enemy shells, can be picked up and thrown. Most regular levels end at a goal card or warp zone, while fortresses and airships include boss encounters. Taking damage while small, falling into a pit, or running out of time costs a life.

*Super Mario Bros. 3* shares the character and the core controls of *Super Mario Bros.*; its levels are longer and more varied, and some end in boss fights.

**Controls.** Directional pad (left, right, up, down), a jump button, and a run button. The run button also throws fireballs, carries shells, and, with some suits, attacks with the tail. The game's button-to-action mapping is the same as for *Super Mario Bros.*:

| Button | Action |
|---|:---|
| `A` | Action/Jump |
| `B` | Action/Run |
| `DOWN` | Action/Down |
| `UP` | Action/Up |
| `LEFT` | Action/Left |
| `RIGHT` | Action/Right |

**Player forms.** The player starts small. A mushroom makes the player Super (one extra hit), a fire flower gives fireballs, and a star gives a short period of invincibility to enemies. Suits give their own abilities: Raccoon and Tanooki (flight after a run-up, tail attack, statue form for Tanooki), Frog, and Kuribo's Shoe. A hit removes the power-up, and a hit in a suit brings the player back to Super; a hit when small, or a fall into a pit, costs a life.

**Other mechanics.** P-Switches (temporarily change blocks and coins), levels that scroll on their own, levels that scroll vertically, shells that can be kicked, and a goal card to grab at the end of each level.

## 2. Subjects and gameplay protocol

| Subject | Scanning sessions | fMRI runs | Gameplay videos | Hours of gameplay | Hours of fMRI |
|---|---:|---:|---:|---:|---:|
| sub-01 | 23 | 66 | 643 | 8.1 | 9.4 |
| sub-02 | 19 | 72 | 973 | 8.2 | 9.9 |
| sub-03 | 19 | 73 | 975 | 8.7 | 10.1 |
| sub-05 | 10 | 65 | 996 | 8.6 | 9.4 |
| sub-06 | 18 | 56 | 444 | 7.2 | 8.3 |

Subjects were given minimal instructions to "play *Super Mario Bros. 3*" and no training or familiarization before completing their first session. Within the same fMRI run, a new gameplay attempt (one life) started ~2 s after the end of the previous one, up until the 10-minute mark after which subjects played the ongoing level (one life), filled out a questionnaire, and then the run was stopped. The length of each run varies due to variability in gameplay duration.

> [!NOTE]
> **Questionnaire-filling fMRI data.** The fMRI samples acquired while subjects answered the end-of-run questionnaire are excluded from the fMRI time series released for this challenge.

Game levels were played in two phases.

- **Discovery.** Every level was played in the game's order, with one level attempt per level (starting with three lives). The subject moved on to the next level after that level attempt, whether the level was completed or not. The discovery phase includes 786 gameplay videos.
- **Practice.** Levels were presented in a pseudo-random order, so that every level was played once before any level was repeated. The practice phase includes 3,245 gameplay videos.

The dataset includes a few deviations from this planned order. `sub-03` started the game order again from `w1l1` in their second session, and `sub-05` played the same 7 levels of one fMRI run in two consecutive runs (`ses-002`, `run-05` and `run-06`). Both subjects then resumed playing following the game's order until they played all 80 game levels. During the practice phase, the level order was sometimes restarted (for instance after an interrupted session), so some levels were repeated before all 80 had been played.

Besides their gaming experience from acquiring the *Super Mario Bros.* (about a year earlier) and *Super Mario All-Stars* datasets (a few months earlier), `sub-01` and `sub-02` reported prior gaming experience with games outside the Super Mario series, `sub-03` and `sub-05` reported no or very little prior gaming experience, and `sub-06` reported very little prior gaming experience but a lot of experience with *Super Mario Bros.* as a child.

> [!NOTE]
> **Across games.** All five subjects played the three Mario games. Only `sub-01`, `sub-02`, and `sub-06` also played *Shinobi III*, about a year before *Super Mario Bros.*

## 3. Acquisition and processing

Subjects played the emulated NES game in the scanner. The acquisition and the fMRI preprocessing follow the same protocol for all games and are described in [DATASET.md](../DATASET.md#fmri-responses-fmri_timeseriesh5) and the [main README](../README.md#data-acquisition-and-preprocessing). The specifics of the fMRI runs, videos, and timing of this game are summarized below.

- **Parcellated blood-oxygen-level-dependent (BOLD) signal.** 332 fMRI runs, one array per run. Runs have 21 to 600 fMRI samples (median 325).
- **Videos.** 240 × 224 pixels, 60.0998 frames per second (the console's native rate), with the game's audio (stereo, 44.1 kHz).
- **Timing.** Onsets and durations are computed at 60.0998 frames per second, the rate at which the game was displayed and the rate of the videos.

## 4. Levels, level attempts, and gameplay videos

```text
sub-01                              subject
└── ses-001                         scanning session, one visit to the scanner
    ├── run-01                      fMRI run, one continuous scan
    │   ├── w1l1 rep-000   46 s     gameplay video = one life
    │   ├── w1l2 rep-000    9 s
    │   ├── w1l2 rep-001   24 s
    │   ├── w1l2 rep-002   22 s
    │   ├── w1l3 rep-000   38 s
    │   ├── w1l4 rep-000   64 s
    │   ├── w1l4 rep-001   73 s
    │   └── … 10 gameplay videos of 5 levels
    └── run-02
        ├── w1l5 rep-000    7 s
        ├── w1l6 rep-000   28 s
        ├── w1l6 rep-001   53 s
        └── … 11 gameplay videos of 5 levels
```

| Unit | Meaning |
|---|---|
| Scanning session | One visit to the scanner, containing several fMRI runs |
| fMRI run | One continuous fMRI scan (about 8 minutes at the median), containing several gameplay videos |
| Level | A game environment that can be played repeatedly across fMRI runs and sessions |
| Gameplay video | One `.mp4` file, marked by a `Repetition` row in the events table; one life in this game |

An fMRI run lasts about 8 minutes at the median. Run length varies more than in the other games, and a few runs are very short. **In this game, one gameplay video is one life**, not one level attempt as in the other Mario games. Each separate life has its own video and its own `Repetition` row. Every life starts at the beginning of the level as small Mario, and power-ups are not kept from one life to the next. An fMRI run holds 1 to 25 gameplay videos (median 12).

A level attempt is a series of lives in a row, starting with three lives. It ends when the level is completed or the last life is lost when Mario is killed, falls, or runs out of time. The first life of a level attempt carries a `LevelStarted` event and the following lives a `LevelRestarted` event, which is how lives can be grouped into level attempts (1,574 level attempts in total). `rep-NNN` counts the gameplay videos of a given level within a session.

80 levels across the eight *Super Mario Bros. 3* worlds were used. Each level was loaded directly, i.e., the game's world map was not played. Levels are named `w<world>l<level>` in file names, with names for the special stages (`Fortress`, `Tower`, `Airship`, `PiranhaPlant`, numbered when a world has several). Level IDs therefore have the form `w<world>l<n>`, plus `w<world>lFortress[<n>]`, `w<world>lAirship`, `w5lTower`, and `w7lPiranhaPlant<n>`.

The levels played are listed below, with the total number of gameplay videos indicated between parentheses.

| World | Levels |
|---|---|
| 1 | w1l1 (25), w1l2 (40), w1l3 (37), w1l4 (54), w1l5 (33), w1l6 (55), w1lAirship (50), w1lFortress (41) |
| 2 | w2l1 (51), w2l2 (36), w2l3 (54), w2l4 (47), w2l5 (45), w2lAirship (48), w2lFortress (50) |
| 3 | w3l1 (46), w3l2 (52), w3l3 (48), w3l4 (50), w3l5 (54), w3l6 (51), w3l7 (51), w3l8 (50), w3l9 (51), w3lAirship (54), w3lFortress1 (49), w3lFortress2 (53) |
| 4 | w4l1 (42), w4l2 (48), w4l3 (60), w4l4 (34), w4l5 (52), w4l6 (53), w4lAirship (52), w4lFortress1 (51), w4lFortress2 (49) |
| 5 | w5l1 (48), w5l2 (55), w5l3 (49), w5l4 (51), w5l5 (54), w5l6 (54), w5l7 (53), w5l8 (54), w5l9 (56), w5lAirship (58), w5lFortress1 (56), w5lFortress2 (50), w5lTower (44) |
| 6 | w6l1 (51), w6l10 (51), w6l2 (53), w6l3 (56), w6l4 (56), w6l5 (61), w6l6 (51), w6l7 (55), w6l8 (49), w6l9 (54), w6lAirship (64), w6lFortress1 (55), w6lFortress2 (48), w6lFortress3 (49) |
| 7 | w7l1 (52), w7l2 (48), w7l3 (51), w7l4 (53), w7l5 (48), w7l6 (50), w7l7 (57), w7l8 (54), w7l9 (36), w7lAirship (60), w7lFortress1 (54), w7lFortress2 (52), w7lPiranhaPlant1 (46), w7lPiranhaPlant2 (54) |
| 8 | w8l1 (57), w8l2 (53), w8lFortress (55) |

Fortresses and airships include boss fights.

> [!NOTE]
> **Across games.** In *Super Mario Bros. 3*, one gameplay video is one life. In *Shinobi III*, one gameplay video is one level attempt, which has a single life. In *Super Mario Bros.* and *Super Mario All-Stars*, one gameplay video is one level attempt that starts with three lives. Use gameplay or fMRI duration to compare data amounts across games; gameplay video counts use different units.

## 5. Controller actions and game events

Each `events.tsv` file lists timed occurrences like gameplay videos, controller actions, and game events within an fMRI run, sorted by their onset. Occurrence types are specified under the `trial_type` column. These types fall under one of three categories:

- **`Repetition` rows** mark a gameplay video within the run, its start time (`onset`), its duration (`duration`), and the path to its video file (`stim_file`).
- **Controller actions** indicate the subject's button presses and holds, including directional input. Their labels begin with `Action/`, for example `Action/Jump`, and their duration gives the time the button was held for.
- **Game events** indicate events that happened during play, such as `ItemCollected/Coin`, `EnemyDefeated/Stomp/Goomba`, `PlayerDamaged`, or `LevelCompleted`. There are 213 game event labels in *Super Mario Bros. 3*, documented in `gamelogs/task-mario3_events.json`.

The conventions of the `trial_type` labels are described under "Event labels" in [DATASET](../DATASET.md#event-labels) at the root of this repository. The tables below list every label in the *Super Mario Bros. 3* game. For labels written with `<enemy>` or `<item>`, the placeholder is filled with the name of an object, e.g. `EnemyOnScreen/Goomba`.

**Container**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Repetition` | 4,389 | duration | One gameplay video (one life). Carries the path of its video in `stim_file`; every other event falls inside a `Repetition`. |

**Screen**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Screen/Death` | 3,683 | duration | The death animation plays after the player dies. |
| `Screen/Gameplay` | 5,968 | duration | The player controls the character during gameplay. |
| `Screen/LevelEnd` | 277 | duration | The level-clear sequence plays after the player finishes the stage. |
| `Screen/Transition` | 1,939 | duration | The game shows travel between areas or a fade into play. |

**Actions**

Actions log the onset and duration of subjects' button presses. The button-to-action mapping for *Super Mario Bros. 3* is described in [section 1](#1-about-the-game).

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Action/Down` | 4,432 | duration | The player holds down to crouch, enter pipes or slide down slopes. |
| `Action/Jump` | 87,918 | duration | The player presses jump to leap or swim, or fly and float with Raccoon or Tanooki powers. |
| `Action/Left` | 44,009 | duration | The player holds left to move or steer left. |
| `Action/Right` | 60,943 | duration | The player holds right to move or steer right. |
| `Action/Run` | 15,615 | duration | The player presses run to move faster, carry shells, throw fireballs, or swing a tail. |
| `Action/Up` | 5,876 | duration | The player holds up to enter doors or climb vines. |

**Level progress**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `LevelStarted` | 1,574 | point | A new level attempt begins at the start of the level. |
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
| `ItemCollected/Powerup` | 1,709 | point | The player picks up a power-up such as a mushroom, flower, or leaf. |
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

> [!NOTE]
> **Across games.** *Super Mario Bros. 3* has more game event labels than the other games, including detailed enemy and projectile categories. Use an explicit vocabulary mapping or shared representation when combining games.

## 6. Data completeness and limitations

**Missing gameplay videos.** 358 gameplay videos have no video file. A bug affected the exportation of some gameplay states into gym-retro replay files (`.bk2`) during data acquisition. As the gameplay videos, controller actions, and game events are reconstructed from `.bk2` files, these gameplay videos have no annotations listed in their run's `.tsv` file, no video, and no low-level features (`*_lowlevel.npy`). These missing gameplay videos are identified with the `Missing File` tag under the `stim_file` column in the events tables.

**Missing fMRI samples.** A few gameplay videos were acquired at the end of runs that reached the maximum duration allowed by the fMRI sequence (894 s, i.e., 600 fMRI samples acquired every 1.49 s), meaning that the tail end of those gameplay videos does not have corresponding fMRI samples (the play finished after the scanner offset). These gameplay videos, and the number of fMRI samples missing to achieve full gameplay coverage, are listed in the table below.

| Subject | Session | Run | Level | Repetition | Missing fMRI samples |
|---|---|---|---|---|---|
| sub-01 | ses-016 | run-03 | level-w6l5 | rep-002 | 32 |
| sub-01 | ses-017 | run-02 | level-w6l5 | rep-002 | 24 |
| sub-02 | ses-019 | run-01 | level-w6l5 | rep-002 | 10 |
| sub-05 | ses-002 | run-05 | level-w6l5 | rep-001 | 2 |

**Annotation limitations.** The game events were extracted by [random-access memory (RAM) mining](../DATASET.md#memory-ram-mining) and are not ground truth (see the note on annotation accuracy in [DATASET](../DATASET.md#events-tables-game_events_desc-annotated_eventstsv)). Known issues in the current *Super Mario Bros. 3* annotations include:

- The level is completed when the goal card is collected (`LevelCompleted`, with `GoalCardCollected/*` naming the card). Most gameplay videos end with a death, and 277 of 4,031 end with the level cleared. `GoalCardCollected/...` has the right onset but the wrong card names. 
- `EnemyDefeated` event is logged twice for some enemies (e.g., piranha, stomped goombas). The manner of defeating enemies includes many errors, for example `EnemyDefeated/Projectile/*` includes stomps and star kills.
- A `LevelCompleted` event records a logged completion. It can be missed when a gameplay video ends without a goal card being collected, for example through a warp zone or after a boss fight, so the absence of this event does not establish that the player failed. 71 gameplay videos that ended with a warp zone or a boss fight rather than by collecting a goal card were cleared without a `LevelCompleted` event being logged.
- Only a fraction of bossfights are annotated.
- Because the game scrolls vertically, an object counts as on screen only when it is inside the picture both horizontally and vertically.
- The suit rows (`PlayerState/Small`, `Super`, `Fire`, `Raccoon`, `Frog`, `Tanooki`) are mutually exclusive; `PlayerState/Flying`, `Statue`, `KuriboShoe`, `Star`, and `HitRecovery` can overlap them.
- `Action/...` player inputs, `Screen/...`, and `PlayerDied/...` events have no known issues. `PlayerState/...` has no known issues except for `PlayerState/Flying` which tracks large jumps as well as flight. `PlayerDamaged` has many misses. `ItemCollected/Coin` has no know issues but `ItemCollected/Powerup` misses many stars.

## 7. Challenge split

**Challenge role.** *Super Mario Bros. 3* is one of the three model training games, together with *Super Mario Bros.* and *Shinobi III*. Its gameplay data and fMRI responses are released.

## 8. References and related documentation

### References

- **Challenge paper.** Bersch D, Gifford AT, St-Laurent M, Harel Y, Pinsard B, Boyle J, Lam C, Delhaye H, Oliva A, Bellec L, Roig G, Cichy RM (2026). The Algonauts Project 2027 Challenge: How the Human Brain Makes Sense of Video Games. *arXiv*. [https://arxiv.org/abs/2612.12155](https://arxiv.org/abs/2612.12155)
- **CNeuroMod paper.** Boyle JA, Pinsard B, St-Laurent M, et al. (2026). The CNeuroMod Dataset: Intensive Neuroimaging Across Diverse Tasks to Build Omnimodal Models of Individual Brains and Behaviour. *bioRxiv*. [https://doi.org/10.64898/2026.12.02.770826](https://doi.org/10.64898/2026.12.02.770826)
- **Original NES game.** Nintendo (1988). *Super Mario Bros. 3* [Video game]. Nintendo.

### Related documentation

- [Main README](../README.md) and [DATASET.md](../DATASET.md) compare all four games and detail the challenge split.
- [Challenge website](https://algonautsproject.com/2027/)
- [Development Kit](https://colab.research.google.com/drive/1oy6OKt_wQkg9pf4-oJ20FICP-OjpMHde?usp=sharing)
- [Courtois Project on Neural Modelling (CNeuroMod) website](https://www.cneuromod.ca/)
