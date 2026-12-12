# Super Mario All-Stars (`mariostars`)

*Super Mario All-Stars* is a 1993 Nintendo compilation for the Super Nintendo Entertainment System (SNES) that remakes the Mario games of the Nintendo Entertainment System (NES). This dataset uses its version of *Super Mario Bros.*, which updates the graphics and sounds while preserving the original game's levels and basic actions. Five subjects from the Courtois Project on Neural Modelling (CNeuroMod) played 22 levels of the *Super Mario Bros.* remake in the MRI scanner. All subjects had played these levels before in their original form when acquiring the *Super Mario Bros.* dataset. In the Algonauts 2027 challenge, *Super Mario All-Stars* is the in-distribution (ID) test game.

<p align="center">
  <img src="game_overview_mariostars.png" alt="Super Mario All-Stars levels and sessions" width="100%">
</p>

*Left, one frame from a sub-01 gameplay video of each included level. Right, the levels each subject played in each scanning session, with levels as rows (grouped by world) and sessions as columns. The darkest shade marks the first session in which a level appears, and lighter shades give the number of gameplay videos in that session. All sessions belong to the practice phase (see [Protocol and level sequence](../DATASET.md#protocol-and-level-sequence)). A level's first appearance in the data does not show whether the subject had played it before.*

## Dataset at a glance

| Field | Dataset |
|---|---|
| Game | The *Super Mario Bros.* remake from *Super Mario All-Stars* (Nintendo, 1993) |
| Game identifier and platform | `SuperMarioAllStars-Snes` (Super Nintendo Entertainment System, SNES) |
| Subjects | `sub-01`, `sub-02`, `sub-03`, `sub-05`, `sub-06` |
| Scanning sessions | 49 |
| fMRI runs | 178 (fMRI withheld, ID test) |
| Levels | 22 |
| Gameplay videos | 1,212 (one gameplay video = one level attempt starting with three lives) |
| Hours of gameplay | 30.7 |
| Hours of fMRI | 32.7 (withheld, ID test) |
| Median gameplay video length | 83 s (from 32 to 363 s) |
| Data streams | Video, audio, controller actions, game event annotations; fMRI (withheld, ID test) |
| Video frame rate | 60.0988 frames per second (the console's native rate) |
| fMRI repetition time (TR) | 1.49 s |
| Event rows | 208,224 |
| Labels | 72 (6 controller actions, 65 game events, and `Repetition`) |

> [!NOTE]
> **What sets *Super Mario All-Stars* apart**
>
> - **Levels.** The same 22 levels as *Super Mario Bros.*, in a 16-bit remake that updates the graphics and sounds while preserving the original game's levels and basic actions.
> - **Button-to-action mapping.** The button-to-action mapping differs between *Super Mario All-Stars* and *Super Mario Bros.* for the `Action/Run` and `Action/Jump` actions.
> - **Protocol.** Only a practice phase. All subjects had learned the levels before while acquiring the *Super Mario Bros.* dataset.

> [!NOTE]
> **Challenge role.** The ID test game. Its gameplay data are released and its fMRI responses are withheld. See [section 7](#7-challenge-split).

---

## 1. About the game

The player controls Mario on his journey to rescue Princess Peach, guiding him through courses of platforms, pipes, gaps, and enemies. The immediate goal is to reach the flagpole (most levels) or warp zone (two levels) at the end of the level before the timer runs out. Mario can walk, run, and jump, avoid enemies or defeat many of them by landing on them, and collect coins and power-ups along the way. Taking damage while small, falling into a pit, or running out of time costs a life. The remake updates the graphics and sounds while preserving the original game's levels and basic actions, making it a similar gameplay environment with a different audiovisual presentation.

**Controls.** Directional pad (left, right, up, down), a jump button, and a run button. The run button also throws fireballs when the player is Fire Mario. Due to controller differences between NES and SNES games, the button-to-action mapping differs from the original *Super Mario Bros.* game for the `Action/Run` and `Action/Jump` actions, and is the following:

| Button | Action |
|---|:---|
| `B` | Action/Jump |
| `Y` | Action/Run |
| `DOWN` | Action/Down |
| `UP` | Action/Up |
| `LEFT` | Action/Left |
| `RIGHT` | Action/Right |

**Player forms.** The player starts small. A mushroom makes the player Super (one extra hit), a fire flower gives fireballs, and a star gives a short period of invincibility to enemies. A hit removes the power-up; a hit when small, or a fall into a pit, costs a life.

**Differences from the NES original (*Super Mario Bros.*)**

- **Graphics.** Sprites and tiles are redrawn, with detailed backgrounds and parallax scrolling in place of flat colours. The picture is slightly wider (256 instead of 240 pixels).
- **Sound.** The music is re-arranged and most sound effects are different. When little time remains, a warning plays and the music speeds up.
- **Gameplay.** Level layouts, enemies, and items are the same. Small changes include Mario briefly rising after breaking a brick and the upper half of Piranha Plants hurting Mario.

## 2. Subjects and gameplay protocol

| Subject | Scanning sessions | fMRI runs | Gameplay videos | Hours of gameplay | Hours of fMRI |
|---|---:|---:|---:|---:|---:|
| sub-01 | 6 | 25 | 237 | 4.1 | 4.5 |
| sub-02 | 12 | 32 | 229 | 5.5 | 5.8 |
| sub-03 | 12 | 35 | 217 | 6.0 | 6.4 |
| sub-05 | 6 | 40 | 255 | 7.2 | 7.6 |
| sub-06 | 13 | 46 | 274 | 7.9 | 8.4 |

Subjects were given minimal instructions to "play the *Super Mario All-Stars* remake of *Super Mario Bros.*". Within the same fMRI run, a new gameplay attempt started ~5 s after the end of the previous one, up until the 10-minute mark after which subjects finished the ongoing level attempt, filled out a questionnaire, and then the run was stopped. The length of each run varies due to variability in gameplay duration.

> [!NOTE]
> **Questionnaire-filling fMRI data.** The fMRI samples acquired while subjects answered the end-of-run questionnaire are excluded from the fMRI time series, which are withheld for this game.

All five subjects were familiar with the 22 game levels from acquiring the *Super Mario Bros.* dataset about a year earlier. There was only one phase, **practice**, for which different levels were presented in a pseudo-random order during each fMRI run. Every level was played once before any level was repeated. The dataset includes 1,212 gameplay videos.

> [!NOTE]
> **Across games.** All five subjects played the three Mario games. Only `sub-01`, `sub-02`, and `sub-06` also played *Shinobi III*, about a year before *Super Mario Bros.*

## 3. Acquisition and processing

Subjects played the emulated SNES game in the scanner. The acquisition and the fMRI preprocessing follow the same protocol for all games and are described in [DATASET.md](../DATASET.md#fmri-responses-fmri_timeseriesh5) and the [main README](../README.md#data-acquisition-and-preprocessing). The specifics of the fMRI runs, videos, and timing of this game are summarized below.

- **Parcellated blood-oxygen-level-dependent (BOLD) signal.** 178 fMRI runs, one array per run. Runs have 407 to 600 fMRI samples (median 439). The fMRI responses of this game are the ID test set of the challenge and are withheld.
- **Videos.** 256 × 224 pixels, 60.0988 frames per second (the console's native rate), with the game's audio (stereo, 44.1 kHz).
- **Timing.** Onsets and durations are computed at 60.0988 frames per second, the rate at which the game was displayed and the rate of the videos.

## 4. Levels, level attempts, and gameplay videos

```text
sub-01                              subject
└── ses-001                         scanning session, one visit to the scanner
    ├── run-01                      fMRI run, one continuous scan
    │   ├── w7l3 rep-000   55 s     gameplay video
    │   ├── w4l1 rep-000   46 s
    │   ├── w8l2 rep-000   58 s
    │   └── … 9 gameplay videos for 9 different levels
    └── run-02
        ├── w4l3 rep-000   71 s
        ├── w1l2 rep-000   61 s
        └── … 11 gameplay videos of 11 different levels
```

| Unit | Meaning |
|---|---|
| Scanning session | One visit to the scanner, containing several fMRI runs |
| fMRI run | One continuous fMRI scan (about 11 minutes), containing several gameplay videos |
| Level | A game environment that can be played repeatedly across fMRI runs and sessions |
| Gameplay video | One `.mp4` file, marked by a `Repetition` row in the events table; one level attempt in this game |

A level attempt starts with three lives and no power-up, and ends when the level is completed or the last life is lost when Mario is killed, falls, or runs out of time. After a death, the player resumes at the start of the level, or at its checkpoint when the level has one. An fMRI run holds 4 to 11 gameplay videos (median 7). `rep-NNN` counts the gameplay videos of a given level within a session.

The 22 levels match those of the *Super Mario Bros.* dataset: all levels from the eight worlds except the water levels (2-2, 7-2) and the castle levels (x-4). Levels are named `w<world>l<level>` in file names. The levels played are listed below, with the total number of gameplay videos indicated between parentheses.

- World 1: `w1l1` (55), `w1l2` (56), `w1l3` (55)
- World 2: `w2l1` (58), `w2l3` (54)
- World 3: `w3l1` (53), `w3l2` (56), `w3l3` (56)
- World 4: `w4l1` (55), `w4l2` (52), `w4l3` (57)
- World 5: `w5l1` (57), `w5l2` (57), `w5l3` (53)
- World 6: `w6l1` (54), `w6l2` (55), `w6l3` (54)
- World 7: `w7l1` (56), `w7l3` (53)
- World 8: `w8l1` (57), `w8l2` (55), `w8l3` (54)

> [!NOTE]
> **Across games.** In *Super Mario Bros. 3*, one gameplay video is one life. In *Shinobi III*, one gameplay video is one level attempt, which has a single life. In *Super Mario Bros.* and *Super Mario All-Stars*, one gameplay video is one level attempt that starts with three lives. Use gameplay or fMRI duration to compare data amounts across games; gameplay video counts use different units.

## 5. Controller actions and game events

Each `events.tsv` file lists timed occurrences like gameplay videos, controller actions, and game events within an fMRI run, sorted by their onset. Occurrence types are specified under the `trial_type` column. These types fall under one of three categories:

- **`Repetition` rows** mark a gameplay video within the run, its start time (`onset`), its duration (`duration`), and the path to its video file (`stim_file`).
- **Controller actions** indicate the subject's button presses and holds, including directional input. Their labels begin with `Action/`, for example `Action/Jump`, and their duration gives the time the button was held for.
- **Game events** indicate events that happened during play, such as `ItemCollected/Coin`, `EnemyDefeated/Stomp/Goomba`, `PlayerDamaged`, or `LevelCompleted`. There are 65 game event labels in *Super Mario All-Stars*, documented in `gamelogs/task-mariostars_events.json`.

The conventions of the `trial_type` labels are described under "Event labels" in [DATASET](../DATASET.md#event-labels) at the root of this repository. The tables below list every label in the *Super Mario All-Stars* game. For labels written with `<enemy>` or `<item>`, the placeholder is filled with the name of an object, e.g. `EnemyOnScreen/Goomba`.

**Container**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Repetition` | 1,212 | duration | One gameplay video (one level attempt, starting with three lives). Carries the path of its video in `stim_file`; every other event falls inside a `Repetition`. |

**Screen**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Screen/Death` | 1,402 | duration | The death animation plays after the player dies. |
| `Screen/Gameplay` | 2,699 | duration | The player controls the character during gameplay. |
| `Screen/LevelEnd` | 871 | duration | The level-clear sequence plays after the player finishes the stage. |
| `Screen/LevelIntro` | 2,355 | duration | The world and level number appear before gameplay begins. |
| `Screen/Transition` | 425 | duration | The game shows travel between areas or a fade into play. |

**Actions**

Actions log the onset and duration of subjects' button presses. The button-to-action mapping for *Super Mario All-Stars* is described in [section 1](#1-about-the-game).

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
| `LevelStarted` | 1,212 | point | A new level attempt begins at the start of the level. |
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
| `ItemCollected/Powerup` | 1,191 | point | The player picks up a mushroom, flower, or star power-up. |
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

> [!NOTE]
> **Across games.** *Super Mario Bros.* and *Super Mario All-Stars* share the same six action labels (with different button-to-action mapping) and most event labels, but their vocabularies are not identical (66 and 65 game event labels). Check both event dictionaries before aligning features across games.

## 6. Data completeness and limitations

**Missing fMRI samples.** One gameplay video, `sub-05_ses-003_task-mariostars_run-07_level-w8l2_rep-002_recording.mp4`, was acquired at the end of a run that reached the maximum duration allowed by the fMRI sequence (894 s, i.e., 600 fMRI samples acquired every 1.49 s), meaning that the tail end of that gameplay video is missing 5 fMRI samples to achieve full coverage (the play finished after the scanner offset).

**Annotation limitations.** The game events were inferred by interpreting the [random-access memory (RAM)](../DATASET.md#memory-ram-mining) following a set of crafted rules. They are susceptible to errors and edge cases, and should not be considered ground truth (see the note on annotation accuracy in [DATASET](../DATASET.md#events-tables-game_events_desc-annotated_eventstsv)). Known limitations in the current *Super Mario All-Stars* annotations include:

- `EnemyOnScreen` event records when the enemy is loaded in memory before it appears on screen (sometimes for several seconds). About 10% of the `EnemyOnScreen/BulletBill` events are expected to be the cannon that fires the bullets rather than the bullet. A Piranha Plant counts as on screen during its whole cycle, including while it is hidden in its pipe. Both events are handled differently in the *Super Mario Bros.* annotations.
- `CastleVisible` event onset is before the castle appears on screen.
- `EnemyDefeated/Shell/*` event is a kicked shell that stops being airbone without causing enemy defeat.
- `EnemyDefeated/Projectile/*` event tracks a real kill, but has errors in enemy names and the cause of death.
- A `LevelCompleted` event records a logged completion. It can be missed when a gameplay video stops before reaching the end-of-level castle, so the absence of this event does not establish that the player failed. In particular, two levels (`w1l2` and `w4l2`) contain a warp zone: a level cleared by reaching a warp zone rather than a castle is marked with a `LevelExited/Warp` event rather than a `LevelCompleted` event despite being cleared.
- A death by falling into a pit (`PlayerDied/Fall`) is a sustained event. It starts when the player leaves the screen (estimated within 0.4 s) and lasts until the game takes the life away, about 4 s later.
- The start and end of the level's title card (`Screen/LevelIntro`) are accurate to about 0.5 s, because this version fades the screen in and out.
- `TimerWarningStarted` has as many rows as there are gameplay videos here (1,212), against a few hundred in *Super Mario Bros.* The two versions do not start the warning at the same moment, so this label is not comparable between the two games.
- `Action/...` player inputs, `Screen/...`, `PlayerState/...`, `PlayerDamaged` and `PlayerDied/...` events have no known issues. `ItemCollected/...` has no known issues except for when Fire Mario acquires another fire flower (no event logged). 


## 7. Challenge split

**Challenge role.** *Super Mario All-Stars* is the in-distribution (ID) test game. We use the version of *Super Mario Bros.* included in *Super Mario All-Stars*, a collection of four Mario remakes. The remake updates the graphics and sounds while preserving the original game's levels and basic actions. Gameplay data are released for all recorded levels, and the fMRI responses are withheld. Encoding models are trained on the three model training games, *Super Mario Bros.*, *Super Mario Bros. 3*, and *Shinobi III*.

**Testing.** Challenge participants submit predicted fMRI responses for the five test subjects (`sub-01`, `sub-02`, `sub-03`, `sub-05`, `sub-06`) to Codabench during the Development Phase, where they are scored against the hidden responses and shown on a public leaderboard. The submission template is `fmri/submission_template.tsv` (see [DATASET](../DATASET.md#fmri-sample-numbers-for-the-id-test-game-mariostarsfmrisubmission_templatetsv)), and the scoring procedure is described under [Evaluation and submission](https://algonautsproject.com/2027/challenge.html#evaluation).

**Baseline.** On *Super Mario All-Stars*, the challenge baseline model achieves a prediction accuracy score of *r* = 0.209.

## 8. References and related documentation

### References

- **Challenge paper.** Bersch D, Gifford AT, St-Laurent M, Harel Y, Pinsard B, Boyle J, Lam C, Delhaye H, Oliva A, Bellec L, Roig G, Cichy RM (2026). The Algonauts Project 2027 Challenge: How the Human Brain Makes Sense of Video Games. *arXiv*. [https://arxiv.org/abs/2612.12155](https://arxiv.org/abs/2612.12155)
- **CNeuroMod paper.** Boyle JA, Pinsard B, St-Laurent M, et al. (2026). The CNeuroMod Dataset: Intensive Neuroimaging Across Diverse Tasks to Build Omnimodal Models of Individual Brains and Behaviour. *bioRxiv*. [https://doi.org/10.64898/2026.12.02.770826](https://doi.org/10.64898/2026.12.02.770826)
- **Original SNES game.** Nintendo (1993). *Super Mario All-Stars* [Video game]. Nintendo of America Inc. (Super Nintendo Entertainment System)

### Related documentation

- [Main README](../README.md) and [DATASET.md](../DATASET.md) compare all four games and detail the challenge split.
- [Challenge website](https://algonautsproject.com/2027/)
- [Development Kit](https://colab.research.google.com/drive/1oy6OKt_wQkg9pf4-oJ20FICP-OjpMHde?usp=sharing)
- [Courtois Project on Neural Modelling (CNeuroMod) website](https://www.cneuromod.ca/)
