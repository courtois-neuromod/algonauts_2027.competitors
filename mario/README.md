# Super Mario Bros. (`mario`)

*Super Mario Bros.* is a side-scrolling platformer released by Nintendo for the Nintendo Entertainment System (NES) in 1985. Five subjects from the Courtois Project on Neural Modelling (CNeuroMod) played 22 levels of the game in the MRI scanner.

<p align="center">
  <img src="game_overview_mario.png" alt="Super Mario Bros. levels and sessions" width="100%">
</p>

*Left, one frame from a sub-01 gameplay video for each included level. Right, the levels each subject played in each scanning session, with levels as rows (grouped by world) and sessions as columns. The darkest shade marks the first session in which a level appears, and lighter shades give the number of gameplay videos in that session. The staircase of dark cells is the discovery phase, and the sessions after it are the practice phase (see [Protocol and level sequence](../DATASET.md#protocol-and-level-sequence)). A level's first appearance in the data does not show whether the subject had played it before.*

## Dataset at a glance

| Field | Dataset |
|---|---|
| Game | *Super Mario Bros.* (Nintendo, 1985) |
| Game identifier and platform | `SuperMarioBros-Nes` (Nintendo Entertainment System, NES) |
| Subjects | `sub-01`, `sub-02`, `sub-03`, `sub-05`, `sub-06` |
| Scanning sessions | 119 |
| fMRI runs | 463 |
| Levels | 22 |
| Gameplay videos | 3,215 (one gameplay video = one level attempt starting with three lives) |
| Hours of gameplay | 80.4 |
| Hours of fMRI | 85.7 |
| Median gameplay video length | 80 s (from 28 to 487 s) |
| Data streams | Video, audio, controller actions, game event annotations, fMRI |
| Video frame rate | 60 frames per second (in later sessions the game was displayed at 60.0998 Hz; see [section 3](#3-acquisition-and-processing)) |
| fMRI repetition time (TR) | 1.49 s |
| Event rows | 577,702 |
| Labels | 73 (6 controller actions, 66 game events, and `Repetition`) |

> [!NOTE]
> **What sets *Super Mario Bros.* apart**
>
> - **Levels.** The same 22 levels as the *Super Mario All-Stars* remake, which updates the graphics and sounds while preserving the original game's levels and basic actions.
> - **Size.** *Super Mario Bros.* is the largest game in the dataset by gameplay time.

> [!NOTE]
> **Challenge role.** One of the three model training games. Its gameplay data and fMRI responses are released. See [section 7](#7-challenge-split).

---

## 1. About the game

The player controls Mario as he makes his way through the Mushroom Kingdom to rescue Princess Peach from Bowser. Each level is a course of platforms, gaps, pipes, and enemies, and the immediate goal is to reach the end before the timer runs out. Mario can walk, run, and jump, using well-timed jumps both to cross obstacles and to defeat many enemies by landing on them. Coins and hidden items reward exploration, while power-ups can make Mario larger or let him throw fireballs. Taking damage while small, falling into a pit, or running out of time costs a life. In the levels included in this dataset, reaching the flagpole (most levels) or a warp zone (two levels) marks the end of the level.

**Controls.** Directional pad (left, right, up, down), a jump button, and a run button. The run button also throws fireballs when the player is Fire Mario. The game's button-to-action mapping is:

| Button | Action |
|---|:---|
| `A` | Action/Jump |
| `B` | Action/Run |
| `DOWN` | Action/Down |
| `UP` | Action/Up |
| `LEFT` | Action/Left |
| `RIGHT` | Action/Right |

**Player forms.** The player starts small. A mushroom makes the player Super (one extra hit), a fire flower gives fireballs, and a star gives a short period of invincibility to enemies. A hit removes the power-up; a hit when small, or a fall into a pit, costs a life.

## 2. Subjects and gameplay protocol

| Subject | Scanning sessions | fMRI runs | Gameplay videos | Hours of gameplay | Hours of fMRI |
|---|---:|---:|---:|---:|---:|
| sub-01 | 21 | 80 | 757 | 13.1 | 14.3 |
| sub-02 | 22 | 95 | 660 | 16.3 | 17.4 |
| sub-03 | 29 | 92 | 599 | 16.1 | 17.1 |
| sub-05 | 22 | 97 | 616 | 17.4 | 18.3 |
| sub-06 | 25 | 99 | 583 | 17.5 | 18.5 |

Subjects were given minimal instructions to "play *Super Mario Bros.*" and no training or familiarization before completing their first session. Within the same fMRI run, a new gameplay attempt started ~6 s after the end of the previous one (except for sub-05 sessions 017-022 that featured ~3 s intervals), up until the 10-minute mark after which subjects finished the ongoing level attempt, filled out a questionnaire, and then the run was stopped. The length of each run varies due to variability in gameplay duration.

> [!NOTE]
> **Questionnaire-filling fMRI data.** The fMRI samples acquired while subjects answered the end-of-run questionnaire are excluded from the fMRI time series released for this challenge.

The game levels were presented in two phases.

- **Discovery.** The 22 levels selected were played in the game's order. A single level was repeated in a loop within an fMRI run. If the subject completed the level at least once, the next fMRI run moved on to the next level; otherwise, the same level was repeated in the next run. The discovery phase includes 871 gameplay videos.

- **Practice.** Each fMRI run presented different levels in a pseudo-random order, and a level was not presented again until all the other levels had been played. The practice phase includes 2,344 gameplay videos.

`sub-01` and `sub-02` reported prior gaming experience with games other than *Super Mario Bros.*, `sub-03` and `sub-05` reported no or very little prior gaming experience, and `sub-06` reported very little prior gaming experience but a lot of experience with *Super Mario Bros.* as a child.

> [!NOTE]
> **Across games.** All five subjects played the three Mario games. Only `sub-01`, `sub-02`, and `sub-06` also played *Shinobi III*, about a year before *Super Mario Bros.*

## 3. Acquisition and processing

Subjects played the emulated NES game in the scanner. The acquisition and the fMRI preprocessing follow the same protocol for all games and are described in [DATASET.md](../DATASET.md#fmri-responses-fmri_timeseriesh5) and the [main README](../README.md#data-acquisition-and-preprocessing). The specifics of the fMRI runs, videos, and timing of this game are summarized below.

- **Parcellated blood-oxygen-level-dependent (BOLD) signal.** 463 fMRI runs, one array per run. Runs have 407 to 600 fMRI samples (median 440).
- **Videos.** 240 × 224 pixels, 60 frames per second, with the game's audio (stereo, 44.1 kHz).
- **Timing.** Onsets and durations are computed at 60 frames per second, the rate of the gameplay videos (`.mp4`). In later sessions, the game was displayed at the console's native rate (60.0998 Hz), so in those sessions an event can occur up to ~0.1 s earlier per minute of gameplay than its onset indicates in the `events.tsv` file. Given the slow-rise and delayed properties of fMRI signal, this slight temporal misalignment's impact on modelling should be minimal.

## 4. Levels, level attempts, and gameplay videos

```text
sub-01                              subject
└── ses-001                         scanning session, one visit to the scanner
    ├── run-01                      fMRI run, one continuous scan
    │   ├── w1l1 rep-000   80 s     gameplay video
    │   ├── w1l1 rep-001   65 s
    │   ├── w1l1 rep-002   37 s
    │   └── … 11 gameplay videos of w1l1
    └── run-02
        ├── w1l2 rep-000   52 s
        ├── w1l2 rep-001   51 s
        ├── w1l2 rep-002   81 s
        └── … 10 gameplay videos of w1l2
```

| Unit | Meaning |
|---|---|
| Scanning session | One visit to the scanner, containing several fMRI runs |
| fMRI run | One continuous fMRI scan (about 11 minutes), containing several gameplay videos |
| Level | A game environment that can be played repeatedly across fMRI runs and sessions |
| Gameplay video | One `.mp4` file, marked by a `Repetition` row in the events table; one level attempt in this game |

A level attempt starts with three lives and no power-up, and ends when the level is completed or the last life is lost when Mario is killed, falls, or runs out of time. After a death, the player resumes at the start of the level, or at its checkpoint when the level has one. An fMRI run holds 3 to 12 gameplay videos (median 7). `rep-NNN` counts the gameplay videos of a given level within a session.

22 of the 32 levels of the game were used. Water levels and castle (boss) levels were left out because their mechanics differ from the rest of the game. Levels are named `w<world>l<level>` in file names. The levels played are listed below, with the total number of gameplay videos indicated between parentheses.

- World 1: `w1l1` (137), `w1l2` (128), `w1l3` (136)
- World 2: `w2l1` (126), `w2l3` (148)
- World 3: `w3l1` (131), `w3l2` (150), `w3l3` (143)
- World 4: `w4l1` (144), `w4l2` (138), `w4l3` (146)
- World 5: `w5l1` (141), `w5l2` (147), `w5l3` (139)
- World 6: `w6l1` (147), `w6l2` (134), `w6l3` (145)
- World 7: `w7l1` (149), `w7l3` (152)
- World 8: `w8l1` (132), `w8l2` (195), `w8l3` (207)

> [!NOTE]
> **Across games.** In *Super Mario Bros. 3*, one gameplay video is one life. In *Shinobi III*, one gameplay video is one level attempt, which has a single life. In *Super Mario Bros.* and *Super Mario All-Stars*, one gameplay video is one level attempt that starts with three lives. Use gameplay or fMRI duration to compare data amounts across games; gameplay video counts use different units.

## 5. Controller actions and game events

Each `events.tsv` file lists timed occurrences like gameplay videos, controller actions, and game events within an fMRI run, sorted by their onset. Occurrence types are specified under the `trial_type` column. These types fall under one of three categories:

- **`Repetition` rows** mark a gameplay video within the run, its start time (`onset`), its duration (`duration`), and the path to its video file (`stim_file`).
- **Controller actions** indicate the subject's button presses and holds, including directional input. Their labels begin with `Action/`, for example `Action/Jump`, and their duration gives the time the button was held for.
- **Game events** indicate events that happened during play, such as `ItemCollected/Coin`, `EnemyDefeated/Stomp/Goomba`, `PlayerDamaged`, or `LevelCompleted`. There are 66 game event labels in *Super Mario Bros.*, documented in `gamelogs/task-mario_events.json`.

The conventions of the `trial_type` labels are described under "Event labels" in [DATASET](../DATASET.md#event-labels) at the root of this repository. The tables below list every label in the *Super Mario Bros.* game. For labels written with `<enemy>` or `<item>`, the placeholder is filled with the name of an object, e.g. `EnemyOnScreen/Goomba`.

**Container**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Repetition` | 3,215 | duration | One gameplay video (one level attempt, starting with three lives). Carries the path of its video in `stim_file`; every other event falls inside a `Repetition`. |

**Screen**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Screen/Death` | 4,945 | duration | The death animation plays after the player dies. |
| `Screen/Gameplay` | 7,987 | duration | The player controls the character during gameplay. |
| `Screen/LevelEnd` | 1,943 | duration | The level-clear sequence plays after the player finishes the stage. |
| `Screen/LevelIntro` | 6,895 | duration | The world and level number appear before gameplay begins. |
| `Screen/Transition` | 1,099 | duration | The game shows travel between areas or a fade into play. |

**Actions**

Actions log the onset and duration of subjects' button presses. The button-to-action mapping for *Super Mario Bros.* is described in [section 1](#1-about-the-game).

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
| `LevelStarted` | 3,215 | point | A new level attempt begins at the start of the level. |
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
| `ItemCollected/Powerup` | 2,924 | point | The player picks up a mushroom, flower, or star power-up. |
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

> [!NOTE]
> **Across games.** *Super Mario All-Stars* and *Super Mario Bros. 3* use the same six action labels, although *Super Mario All-Stars* has a different button-to-action mapping. *Shinobi III* has `Action/Attack` and `Action/Ninjutsu` but no `Action/Run`.

## 6. Data completeness and limitations

**Wrong level start state.** During the discovery phase, `sub-06` played level `w4l1` from the wrong start state: in all five gameplay videos from `run-04` of `ses-002`, Mario begins level `w4l1` inside a pipe. For all subjects, every gameplay video from level `w4l1` starts without a title screen.

**Missing fMRI samples.** One gameplay video, `sub-05_ses-011_task-mario_run-04_level-w8l2_rep-001_recording.mp4`, was acquired at the end of a run that reached the maximum duration allowed by the fMRI sequence (894 s, i.e., 600 fMRI samples acquired every 1.49 s), meaning that the tail end of that gameplay video is missing 44 fMRI samples to achieve full coverage (the play finished after the scanner offset).

**Annotation limitations.** The game events were inferred by interpreting the [random-access memory (RAM)](../DATASET.md#memory-ram-mining) following a set of crafted rules. They are susceptible to errors and edge cases, and should not be considered ground truth (see the note on annotation accuracy in [DATASET](../DATASET.md#events-tables-game_events_desc-annotated_eventstsv)). Known limitations in the current *Super Mario Bros.* annotations include:

- `EnemyDefeated/...` event typically tracks a defeat, but can mix up the manner in which enemies are defeated, especially per shell. `EnemyDefeated/Stomp` misses stomps for a subset of enemy types.
- `ItemOnScreen/...` onset is shortly before the item becomes visible. 
- `EnemyOnScreen/...` have some inaccuracies with enemy labels and timing. 
- A `LevelCompleted` event records a logged completion. It can be missed when a gameplay video stops before reaching the end-of-level castle, so the absence of this event does not establish that the player failed. In particular, two levels (`w1l2` and `w4l2`) contain a warp zone: a level cleared by reaching a warp zone rather than a castle is marked with a `LevelExited/Warp` event rather than a `LevelCompleted` event despite being cleared.
- A death by falling into a pit (`PlayerDied/Fall`) is a sustained event. It starts when the player leaves the screen and lasts until the game takes the life away, about 4 s later.
- A Piranha Plant counts as on screen only while it is out of its pipe.
- `FlagpoleVisible` and `CastleVisible` mark the moment the object enters the game's memory near the end of the level, which can be slightly before it is visible on screen.
- `Action/...` player inputs, `ItemCollected/...`, `PlayerState/...`, `PlayerDamaged` and `PlayerDied/...` events have no known issues. 


## 7. Challenge split

**Challenge role.** *Super Mario Bros.* is one of the three model training games, together with *Super Mario Bros. 3* and *Shinobi III*. Its gameplay data and fMRI responses are released. For in-distribution (ID) testing, we use the version of *Super Mario Bros.* included in *Super Mario All-Stars*, a collection of four Mario remakes. The remake updates the graphics and sounds while preserving the original game's levels and basic actions.

## 8. References and related documentation

### References

- **Challenge paper.** Bersch D, Gifford AT, St-Laurent M, Harel Y, Pinsard B, Boyle J, Lam C, Delhaye H, Oliva A, Bellec L, Roig G, Cichy RM (2026). The Algonauts Project 2027 Challenge: How the Human Brain Makes Sense of Video Games. *arXiv*. [https://arxiv.org/abs/2612.12155](https://arxiv.org/abs/2612.12155)
- **CNeuroMod paper.** Boyle JA, Pinsard B, St-Laurent M, et al. (2026). The CNeuroMod Dataset: Intensive Neuroimaging Across Diverse Tasks to Build Omnimodal Models of Individual Brains and Behaviour. *bioRxiv*. [https://doi.org/10.64898/2026.12.02.770826](https://doi.org/10.64898/2026.12.02.770826)
- **Dataset paper.** Paugam F, Pinsard B, St-Laurent M, Lajoie G, Bellec L (2025). Training neural networks from scratch in a videogame leads to brittle brain encoding. *bioRxiv*. [https://doi.org/10.1101/2025.11.28.691119](https://doi.org/10.1101/2025.11.28.691119)
- **Original NES game.** Nintendo (1985). *Super Mario Bros.* [Video game]. Nintendo.

### Related documentation

- [Main README](../README.md) and [DATASET.md](../DATASET.md) compare all four games and detail the challenge split.
- [Challenge website](https://algonautsproject.com/2027/)
- [Development Kit](https://colab.research.google.com/drive/1oy6OKt_wQkg9pf4-oJ20FICP-OjpMHde?usp=sharing)
- [Courtois Project on Neural Modelling (CNeuroMod) website](https://www.cneuromod.ca/)
