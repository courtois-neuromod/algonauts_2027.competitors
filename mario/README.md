# Super Mario Bros. (`mario`)

*Super Mario Bros.* is a side-scrolling platformer released by Nintendo for the Nintendo Entertainment System (NES) in 1985. Five subjects of the Courtois NeuroMod Project (CNeuroMod) played 22 levels of the game in the MRI scanner.

<p align="center">
  <img src="game_overview_mario.png" alt="Super Mario Bros. levels and sessions" width="100%">
</p>

*Top, one frame from a sub-01 gameplay video of each included level. Bottom, the levels each subject played in each scanning session, with levels as rows (grouped by world) and sessions as columns. The darkest shade marks the first session in which a level appears, and lighter shades give the number of gameplay videos in that session. A level's first appearance in the data does not show whether the subject had played it before.*

## Dataset at a glance

| Field | Dataset |
|---|---|
| Game | *Super Mario Bros.* (Nintendo, 1985) |
| Game identifier and platform | `SuperMarioBros-Nes` (Nintendo Entertainment System, NES) |
| Subjects | `sub-01`, `sub-02`, `sub-03`, `sub-05`, `sub-06` |
| Scanning sessions | 119 |
| fMRI runs | 463 |
| Levels | 22 |
| Gameplay videos with a recording | 3,215 (one gameplay video = one level attempt) |
| Hours of gameplay | 80.4 |
| Hours of fMRI | 85.7 |
| Median gameplay video length | 80 s (from 28 to 487 s) |
| Data streams | Gameplay video with audio, controller actions, game events, fMRI |
| Video frame rate | 60 frames per second (in the later sessions the game was displayed at 60.0998 Hz, see section 3) |
| fMRI repetition time (TR) | 1.49 s |
| Event rows | 577,702 |
| Labels | 73 (6 controller actions, 66 game events, and `Repetition`) |

> [!IMPORTANT]
> **MISSING INFORMATION (TO DO):**
>
> - Please confirm the video frame rate above. The four games currently give three different rates (60, 60.0988 and 60.0998 frames per second), and the NES and SNES both run at about 60.0988 Hz.

> [!NOTE]
> **What sets *Super Mario Bros.* apart**
>
> - **Levels.** The same 22 levels as *Super Mario All-Stars*, which remakes this game.
> - **Size.** *Super Mario Bros.* is the largest game in the dataset by gameplay time.
>
> **Is anything missing here? Please add further differences from the other games.**

> [!NOTE]
> **Challenge role.** One of the three model training games. Its gameplay data and fMRI responses are released. See [section 8](#8-challenge-split).

---

## 1. About the game

The player controls Mario as he makes his way through the Mushroom Kingdom to rescue Princess Peach from Bowser. Each level is a course of platforms, gaps, pipes and enemies, and the immediate goal is to reach the end before the timer runs out. Mario can walk, run and jump, using well-timed jumps both to cross obstacles and to defeat many enemies by landing on them. Coins and hidden items reward exploration, while power-ups can make Mario larger or let him throw fireballs. Taking damage while small, falling into a pit or running out of time costs a life. In the levels included in this dataset, reaching the flagpole marks the end of the level.

- **Controls.** Directional pad (left, right, up, down), a jump button and a run button. The run button also throws fireballs when the player is Fire Mario.
- **Player forms.** The player starts small. A mushroom makes the player Super (one extra hit), a fire flower gives fireballs, and a star gives a short period of invincibility. A hit removes the power-up; a hit when small, or a fall into a pit, costs a life.

## 2. Subjects and gameplay protocol

| Subject | Scanning sessions | fMRI runs | Gameplay videos | Hours of gameplay | Hours of fMRI |
|---|---:|---:|---:|---:|---:|
| sub-01 | 21 | 80 | 757 | 13.1 | 14.3 |
| sub-02 | 22 | 95 | 660 | 16.3 | 17.4 |
| sub-03 | 29 | 92 | 599 | 16.1 | 17.1 |
| sub-05 | 22 | 97 | 616 | 17.4 | 18.3 |
| sub-06 | 25 | 99 | 583 | 17.5 | 18.5 |

The levels were presented in two phases.

- **Discovery.** Levels were played in the game's order. Within an fMRI run, a single level was repeated until the subject completed it at least once; the next fMRI run then moved on to the next level. 871 gameplay videos.
- **Practice.** Each fMRI run presented different levels in a pseudo-random order, and a level was not presented again until all the other levels had been played. 2,344 gameplay videos.

The phase of each gameplay video is given in its summary file (`Phase`).

> [!IMPORTANT]
> **MISSING INFORMATION (TO DO):**
>
> - Please add familiarization (home training, orientation phase).
> - Please add the instructions given to subjects.
> - Please add prior familiarity with the game, if documented.

> [!NOTE]
> **Across games.** All five subjects played the three Mario games. Only `sub-01`, `sub-02` and `sub-06` also played *Shinobi III*.

## 3. Recording and processing

Subjects played the emulated NES game in the scanner. The acquisition and the fMRI preprocessing are the same for all games and are described in the [main README](../README.md). What is specific to this game:

- **Parcellated BOLD.** 463 fMRI runs, one array per run. Runs have 407 to 600 volumes (median 440).
- **Videos.** 240 × 224 pixels, 60 frames per second, with the game's audio (stereo, 44.1 kHz).
- **Timing.** Onsets and durations are computed at 60 frames per second, the rate of the videos. In the later sessions the game was displayed at the console's native rate (60.0998 Hz), so in those sessions an event can come up to about 0.1 s earlier per minute of gameplay video than its onset says.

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

A level attempt starts with three lives and no power-up, and ends when the level is completed or the three lives are lost. After a death, the player resumes at the start of the level, or at its checkpoint when the level has one. An fMRI run holds 3 to 12 gameplay videos (median 7). `rep-NNN` counts the gameplay videos of a level within a session.

22 of the 32 levels of the game were used. Water levels and castle (boss) levels were left out because their mechanics differ from the rest of the game. Levels are named `w<world>l<level>` in file names.

- World 1: `w1l1`, `w1l2`, `w1l3`
- World 2: `w2l1`, `w2l3`
- World 3: `w3l1`, `w3l2`, `w3l3`
- World 4: `w4l1`, `w4l2`, `w4l3`
- World 5: `w5l1`, `w5l2`, `w5l3`
- World 6: `w6l1`, `w6l2`, `w6l3`
- World 7: `w7l1`, `w7l3`
- World 8: `w8l1`, `w8l2`, `w8l3`

> [!NOTE]
> **Across games.** In *Super Mario Bros. 3*, one gameplay video is one life, not one level attempt. Use gameplay or fMRI duration to compare data amounts across games; gameplay video counts use different units.

## 5. Controller actions and game events

Controller actions describe player inputs; game events describe states or changes in the game. The `Repetition` rows mark gameplay videos and are not controller actions or game events. There are 66 game-event labels, documented in `gamelogs/task-mario_events.json`.

The conventions of the labels (families, point and duration events, `Repetition`, `Screen/*` and `Action/*` rows) are described under "Event labels" in the [main README](../README.md). The tables below list every label of this game. **Count** is the number of events with that label in this dataset. In the labels written with `<enemy>` or `<item>`, that part is replaced by the name of an object, e.g. `EnemyOnScreen/Goomba`.

**Container**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Repetition` | 3,215 | duration | One gameplay video, from its first to its last frame. Carries the path of its video in `stim_file`; every other event falls inside one. |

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

**Annotation limitations**

- A `LevelCompleted` event records a logged completion. It can be missed when a gameplay video stops before the fade-out, so the absence of this event does not establish that the player failed.

> [!NOTE]
> **Across games.** *Super Mario All-Stars* uses the same six action labels. *Shinobi III* has `Action/Attack` and `Action/Ninjutsu` but no `Action/Run`.

## 6. Files and naming

The folder layout, the file formats and the columns are the same for the four games (see "Data description" in the [main README](../README.md)). What is specific to this game:

- **Gameplay video summaries.** Besides the fields common to all games, the summary files of this game have the following fields.

  | Field | Meaning |
  |---|---|
  | `ScoreGained` | Points gained during the gameplay video. |
  | `LivesLost` | Net lives lost during the gameplay video: deaths minus extra lives gained (−1 to 3). Negative when the player gained more lives than they lost. |
  | `HitsTaken` | Hits that cost a power-up or a life. Falls and timeouts are not hits. |
  | `EnemiesDefeated` | Number of enemies defeated. |
  | `CoinsCollected` | Number of coins collected. |
  | `PowerupsCollected` | Number of power-ups collected. |
  | `BricksSmashed` | Number of bricks smashed. |
  | `DistanceTraveled` | Horizontal distance covered in the level, in pixels. |
  | `AverageSpeed` | `DistanceTraveled` / `Duration`, in pixels per second. |

  `Phase` is `discovery` or `practice`. `Outcome` counts in this dataset are `cleared` 1,943, `failed/killed` 777, `failed/fall` 349 and `incomplete/warp` 146.

## 7. Data completeness and limitations

- Two levels (`w1l2` and `w4l2`) contain a warp zone. A gameplay video that left the level through a warp pipe has the outcome `incomplete/warp` and a `LevelExited/Warp` event; it is not counted as cleared.
- A death by falling into a pit (`PlayerDied/Fall`) is a durational event. It starts when the player leaves the screen and lasts until the game takes the life away, about 4 s later.
- A Piranha Plant counts as on screen only while it is out of its pipe.
- `FlagpoleVisible` and `CastleVisible` mark the moment the object enters the game's memory near the end of the level, which can be slightly before it is visible on screen.

> [!IMPORTANT]
> **MISSING INFORMATION (TO DO): MISSING DATA.** The main README points here for the list of missing data. Please add, for each subject, the fMRI runs and gameplay videos that are missing or incomplete (for example, gameplay without fMRI or fMRI without gameplay), with the reason where known, and any other known data issues.

## 8. Challenge split

**Challenge role.** *Super Mario Bros.* is one of the three model training games, together with *Super Mario Bros. 3* and *Shinobi III*. Its gameplay data and fMRI responses are released. The in-distribution (ID) test game, *Super Mario All-Stars*, is a visually enhanced remake of *Super Mario Bros.* that updates the graphics while preserving the original levels and basic actions.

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
> - Please add a gameplay reference for the original NES game.
> - Please add the release version.