# Super Mario All-Stars (`mariostars`)

*Super Mario All-Stars* is a 1993 Nintendo compilation for the Super Nintendo Entertainment System (SNES) that remakes the NES Mario games with new graphics and sound. This dataset uses its version of *Super Mario Bros.* Five subjects of the Courtois NeuroMod Project (CNeuroMod) played the 22 levels of the *Super Mario Bros.* dataset in this remake in the MRI scanner. The subjects had completed these levels before in *Super Mario Bros.* The level layouts are the same, while the graphics and the sound are redone.

<p align="center">
  <img src="game_overview_mariostars.png" alt="Super Mario All-Stars levels and sessions" width="100%">
</p>

*Top, one frame from a sub-01 gameplay video of each included level. Bottom, the levels each subject played in each scanning session, with levels as rows (grouped by world) and sessions as columns. The darkest shade marks the first session in which a level appears, and lighter shades give the number of gameplay videos in that session. A level's first appearance in the data does not show whether the subject had played it before.*

## Dataset at a glance

| Field | Dataset |
|---|---|
| Game | The *Super Mario Bros.* remake of *Super Mario All-Stars* (Nintendo, 1993) |
| Game identifier and platform | `SuperMarioAllStars-Snes` (Super Nintendo Entertainment System, SNES) |
| Subjects | `sub-01`, `sub-02`, `sub-03`, `sub-05`, `sub-06` |
| Scanning sessions | 49 |
| fMRI runs | 178 (fMRI withheld, ID test) |
| Levels | 22 |
| Gameplay videos with a recording | 1,212 (one gameplay video = one level attempt) |
| Hours of gameplay | 30.7 |
| Hours of fMRI | 32.7 (withheld, ID test) |
| Median gameplay video length | 83 s (from 32 to 363 s) |
| Data streams | Gameplay video with audio, controller actions, game events; fMRI (withheld, ID test) |
| Video frame rate | 60.0988 frames per second (the console's native rate) |
| fMRI repetition time (TR) | 1.49 s |
| Event rows | 208,224 |
| Labels | 72 (6 controller actions, 65 game events, and `Repetition`) |

> [!IMPORTANT]
> **MISSING INFORMATION (TO DO):**
>
> - Please confirm the video frame rate above. The four games currently give three different rates (60, 60.0988 and 60.0998 frames per second), and the NES and SNES both run at about 60.0988 Hz.

> [!NOTE]
> **What sets *Super Mario All-Stars* apart**
>
> - **Levels.** The same 22 levels as *Super Mario Bros.*, with 16-bit graphics and sound.
> - **Protocol.** Only a practice phase. The subjects had learned the levels in *Super Mario Bros.* before.
>
> **Is anything missing here? Please add further differences from the other games.**

> [!NOTE]
> **Challenge role.** The in-distribution (ID) test game. Its gameplay data are released and its fMRI responses are withheld. See [section 8](#8-challenge-split).

---

## 1. About the game

The player controls Mario on his journey to rescue Princess Peach, guiding him through courses of platforms, pipes, gaps and enemies. The immediate goal is to reach the flagpole at the end of each included level before the timer runs out. Mario can walk, run and jump, avoid enemies or defeat many of them by landing on them, and collect coins and power-ups along the way. Taking damage while small, falling into a pit or running out of time costs a life. The game revisits the original *Super Mario Bros.* levels with redesigned graphics and sound, making it a closely related gameplay environment with a different audiovisual presentation.

- **Controls.** Directional pad (left, right, up, down), a jump button and a run button. The run button also throws fireballs when the player is Fire Mario.
- **Player forms.** The player starts small. A mushroom makes the player Super (one extra hit), a fire flower gives fireballs, and a star gives a short period of invincibility. A hit removes the power-up; a hit when small, or a fall into a pit, costs a life.

**Differences from the NES original (*Super Mario Bros.*)**

- **Graphics.** Sprites and tiles are redrawn, with detailed backgrounds and parallax scrolling in place of flat colours. The picture is slightly wider (256 instead of 240 pixels).
- **Sound.** The music is re-arranged and most sound effects are different. When little time remains, a warning plays and the music speeds up.
- **Gameplay.** Level layouts, enemies and items are the same. Small changes include Mario briefly rising after breaking a brick and the upper half of Piranha Plants hurting Mario.

## 2. Subjects and gameplay protocol

| Subject | Scanning sessions | fMRI runs | Gameplay videos | Hours of gameplay | Hours of fMRI |
|---|---:|---:|---:|---:|---:|
| sub-01 | 6 | 25 | 237 | 4.1 | 4.5 |
| sub-02 | 12 | 32 | 229 | 5.5 | 5.8 |
| sub-03 | 12 | 35 | 217 | 6.0 | 6.4 |
| sub-05 | 6 | 40 | 255 | 7.2 | 7.6 |
| sub-06 | 13 | 46 | 274 | 7.9 | 8.4 |

There is only one phase, **practice**, because the subjects had learned the levels in *Super Mario Bros.* Levels were presented in a pseudo-random order, so that every level was played once before any level was repeated. All 1,212 gameplay videos have `Phase` = `practice` in their summary file.

> [!IMPORTANT]
> **MISSING INFORMATION (TO DO):**
>
> - Please add familiarization (home training, orientation phase).
> - Please add the instructions given to subjects.
> - Please add progression across sessions, including when *Super Mario All-Stars* was played relative to *Super Mario Bros.*
> - Please add prior familiarity with the game, if documented.

> [!NOTE]
> **Across games.** All five subjects played the three Mario games. Only `sub-01`, `sub-02` and `sub-06` also played *Shinobi III*.

## 3. Recording and processing

Subjects played the emulated SNES game in the scanner. The acquisition and the fMRI preprocessing are the same for all games and are described in the [main README](../README.md). What is specific to this game:

- **Parcellated BOLD.** 178 fMRI runs, one array per run. Runs have 407 to 600 volumes (median 439). The fMRI responses of this game are the ID test set of the challenge and are not given to participants during the challenge.
- **Videos.** 256 × 224 pixels, 60.0988 frames per second (the console's native rate), with the game's audio (stereo, 44.1 kHz).
- **Timing.** Onsets and durations are computed at 60.0988 frames per second, the rate at which the game was displayed and the rate of the videos.

> [!IMPORTANT]
> **MISSING INFORMATION (TO DO):**
>
> - Please confirm whether the acquisition, the fMRI preprocessing or the emulator settings of this game differ from the other games.
> - Please add the in-scanner controller.
> - Please add how the videos and annotations were produced.

## 4. Levels, attempts, and gameplay videos

```text
sub-01                              subject
└── ses-001                         scanning session, one visit to the scanner
    ├── run-01                      fMRI run, one continuous scan
    │   ├── w7l3 rep-000   55 s     gameplay video
    │   ├── w4l1 rep-000   46 s
    │   ├── w8l2 rep-000   58 s
    │   └── … 9 gameplay videos of 9 levels
    └── run-02
        ├── w4l3 rep-000   71 s
        ├── w1l2 rep-000   61 s
        └── … 11 gameplay videos of 11 levels
```

| Unit | Meaning |
|---|---|
| Scanning session | One visit to the scanner, containing several fMRI runs |
| fMRI run | One continuous fMRI scan (about 11 minutes), containing several gameplay videos |
| Level | A game environment that can be played repeatedly across fMRI runs and sessions |
| Gameplay video | One `.mp4` file, marked by a `Repetition` row in the events table; one level attempt in this game |

A level attempt starts with three lives and no power-up, and ends when the level is completed or the three lives are lost. After a death, the player resumes at the start of the level, or at its checkpoint when the level has one. An fMRI run holds 4 to 11 gameplay videos (median 7). `rep-NNN` counts the gameplay videos of a level within a session.

The 22 levels are those of the *Super Mario Bros.* dataset, all levels of the eight worlds except the water levels (2-2, 7-2) and the castle levels (x-4). Levels are named `w<world>l<level>` in file names (`w1l1`, `w1l2`, `w1l3`, `w2l1`, `w2l3`, `w3l1` … `w8l3`), identical to *Super Mario Bros.*

> [!NOTE]
> **Across games.** In *Super Mario Bros. 3*, one gameplay video is one life, not one level attempt. Use gameplay or fMRI duration to compare data amounts across games; gameplay video counts use different units.

## 5. Controller actions and game events

Controller actions describe player inputs; game events describe states or changes in the game. The `Repetition` rows mark gameplay videos and are not controller actions or game events. There are 65 game-event labels, documented in `gamelogs/task-mariostars_events.json`.

The conventions of the labels (families, point and duration events, `Repetition`, `Screen/*` and `Action/*` rows) are described under "Event labels" in the [main README](../README.md). The tables below list every label of this game. **Count** is the number of events with that label in this dataset. In the labels written with `<enemy>` or `<item>`, that part is replaced by the name of an object, e.g. `EnemyOnScreen/Goomba`.

**Container**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Repetition` | 1,212 | duration | One gameplay video, from its first to its last frame. Carries the path of its video in `stim_file`; every other event falls inside one. |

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

**Annotation limitations**

- A `LevelCompleted` event records a logged completion. It can be missed when a gameplay video stops before the fade-out, so the absence of this event does not establish that the player failed.

> [!NOTE]
> **Across games.** *Super Mario Bros.* and *Super Mario All-Stars* share the same six action labels and most event labels, but their vocabularies are not identical (66 and 65 game-event labels). Check both event dictionaries before aligning features across games.

## 6. Files and naming

The folder layout, the file formats and the columns are the same for the four games (see "Data description" in the [main README](../README.md)). What is specific to this game:

- **Gameplay video summaries.** Besides the fields common to all games, the summary files of this game have the following fields.

  | Field | Meaning |
  |---|---|
  | `ScoreGained` | Points gained during the gameplay video. |
  | `LivesLost` | Net lives lost during the gameplay video: deaths minus extra lives gained (−2 to 3). Negative when the player gained more lives than they lost. |
  | `HitsTaken` | Hits that cost a power-up or a life. Falls and timeouts are not hits. |
  | `EnemiesDefeated` | Number of enemies defeated. |
  | `CoinsCollected` | Number of coins collected. |
  | `PowerupsCollected` | Number of power-ups collected. |
  | `StarsCollected` | Number of stars collected. |
  | `BricksSmashed` | Number of bricks smashed. |
  | `DistanceTraveled` | Horizontal distance covered in the level, in pixels. |
  | `AverageSpeed` | `DistanceTraveled` / `Duration`, in pixels per second. |
  | `FinalTimer` | Value of the level timer at the end of the gameplay video. |
  | `FinalForm` | Form of the player at the end of the gameplay video (e.g. `small`). |

  `Phase` is always `practice`. `Outcome` counts in this dataset are `cleared` 871, `failed/killed` 188, `incomplete/warp` 81 and `failed/fall` 72.

## 7. Data completeness and limitations

- Two levels (`w1l2` and `w4l2`) contain a warp zone. A gameplay video that left the level through a warp pipe has the outcome `incomplete/warp` and a `LevelExited/Warp` event; it is not counted as cleared.
- A death by falling into a pit (`PlayerDied/Fall`) is a durational event. It starts when the player leaves the screen (estimated within 0.4 s) and lasts until the game takes the life away, about 4 s later.
- The start and end of the level's title card (`Screen/LevelIntro`) are accurate to about 0.5 s, because this version fades the screen in and out.
- About 10% of the `EnemyOnScreen/BulletBill` events are expected to be the cannon that fires the bullets and not a bullet. A Piranha Plant counts as on screen during its whole cycle, including while it is hidden in its pipe. Both differ from *Super Mario Bros.*, where these cases are handled.
- `TimerWarningStarted` has as many rows as there are gameplay videos here (1,212), against a few hundred in *Super Mario Bros.* The two versions do not start the warning at the same moment, so this label is not comparable between them.

> [!IMPORTANT]
> **MISSING INFORMATION (TO DO): MISSING DATA.** The main README points here for the list of missing data. Please add, for each subject, the fMRI runs and gameplay videos that are missing or incomplete (for example, gameplay without fMRI or fMRI without gameplay), with the reason where known, and any other known data issues.

## 8. Challenge split

**Challenge role.** *Super Mario All-Stars* is the in-distribution (ID) test game. It is the visually enhanced remake of *Super Mario Bros.* from the game collection *Super Mario All-Stars*, which updates the graphics while preserving the original levels and basic actions. Gameplay data are released for all recorded levels, and the fMRI responses are withheld. Encoding models are trained on the three model training games, *Super Mario Bros.*, *Super Mario Bros. 3* and *Shinobi III*.

**Testing.** Challenge participants submit predicted fMRI responses for the five test subjects (`sub-01`, `sub-02`, `sub-03`, `sub-05`, `sub-06`) to Codabench during the Development Phase, where they are scored against the hidden responses and shown on a public leaderboard. The submission template is `fmri/submission_template.tsv` (see the [main README](../README.md)), and the scoring procedure is described under [Evaluation and submission](https://algonautsproject.com/2027/challenge.html#evaluation).

**Baseline.** On *Super Mario All-Stars*, the challenge baseline model achieves a prediction accuracy score of *r* = 0.209.

## 9. References and related documentation

- [Main README](../README.md) of the release, with the comparison of all four games and the challenge split
- [Challenge website](https://algonautsproject.com/2027/)
- **Challenge paper.** Bersch D, Gifford AT, St-Laurent M, Harel Y, Pinsard B, Boyle J, Lam C, Delhaye H, Oliva A, Bellec L, Roig G, Cichy RM. *The Algonauts Project 2027 Challenge: How the Human Brain Makes Sense of Video Games.* [Paper](TODO: paper link)
- [Development Kit](TODO: Development Kit link)
- **Source project.** [Courtois NeuroMod (CNeuroMod)](https://www.cneuromod.ca/)
- **Dataset paper.** Paugam F, Pinsard B, St-Laurent M, Lajoie G, Bellec L (2025). Training neural networks from scratch in a videogame leads to brittle brain encoding. *bioRxiv*. [https://doi.org/10.1101/2025.11.28.691119](https://doi.org/10.1101/2025.11.28.691119)

> [!IMPORTANT]
> **MISSING INFORMATION (TO DO):**
>
> - Please add the CNeuroMod source dataset and its citation.
> - Please add a gameplay reference for *Super Mario All-Stars*.
> - Please add the release version.