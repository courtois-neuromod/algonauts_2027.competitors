# Shinobi III: Return of the Ninja Master (`shinobi`)

*Shinobi III: Return of the Ninja Master* is a side-scrolling action game released by Sega for the Sega Genesis (Mega Drive) in 1993. Three subjects of the Courtois NeuroMod Project (CNeuroMod) played three levels of the game in the MRI scanner. It was the first of the four games to be acquired.

<p align="center">
  <img src="game_overview_shinobi.png" alt="Shinobi III levels and sessions" width="100%">
</p>

*Top, one frame from a sub-01 gameplay video of each included level. Bottom, the levels each subject played in each scanning session, with levels as rows and sessions as columns. The darkest shade marks the first session in which a level appears, and lighter shades give the number of gameplay videos in that session. A level's first appearance in the data does not show whether the subject had played it before.*

## Dataset at a glance

| Field | Dataset |
|---|---|
| Game | *Shinobi III: Return of the Ninja Master* (Sega, 1993) |
| Game identifier and platform | `ShinobiIIIReturnOfTheNinjaMaster-Genesis` (Sega Genesis) |
| Subjects | `sub-01`, `sub-02`, `sub-06` |
| Scanning sessions | 35 |
| fMRI runs | 153 |
| Levels | 3 |
| Gameplay videos with a recording | 484 (one gameplay video = one level attempt) |
| Gameplay videos without a recording | 114 |
| Hours of gameplay | 22.9 |
| Hours of fMRI | 27.3 |
| Median gameplay video length | 162 s (from 25 to 381 s) |
| Data streams | Gameplay video with audio, controller actions, game events, fMRI |
| Video frame rate | 60 frames per second |
| fMRI repetition time (TR) | 1.49 s |
| Event rows | 183,953 |
| Labels | 26 (7 controller actions, 18 game events, and `Repetition`) |

> [!IMPORTANT]
> **MISSING INFORMATION (TO DO):**
>
> - Please confirm the video frame rate above. The four games currently give three different rates (60, 60.0988 and 60.0998 frames per second), and the NES and SNES both run at about 60.0988 Hz.

> [!NOTE]
> **What sets *Shinobi III* apart**
>
> - **Levels and gameplay videos.** Only three levels, with long gameplay videos (median 162 s). One level attempt has a single life (one full health bar).
> - **Subject coverage.** Only `sub-01`, `sub-02` and `sub-06` played *Shinobi III*; `sub-03` and `sub-05` did not.
> - **Annotations.** Less detailed than in the Mario games, with no `EnemyOnScreen` label and enemy defeats that do not name the enemy.
> - **Missing gameplay videos.** 114 gameplay videos have no recording.
>
> **Is anything missing here? Please add further differences from the other games.**

> [!NOTE]
> **Challenge role.** One of the three model training games. Its gameplay data and fMRI responses are released. See [section 8](#8-challenge-split).

---

## 1. About the game

The player controls Joe Musashi, a ninja fighting his way through enemy-filled stages to stop the Neo Zeed organization. The immediate task is to advance through each stage, cross obstacles and survive encounters with enemies. Movement includes running, jumping and a second jump in mid-air, while combat combines throwing stars called shurikens with close-range attacks. Special techniques called ninjutsu provide additional abilities, such as damaging enemies or temporarily protecting the player. Enemy attacks reduce a health bar, and collecting health items restores it; losing all health or suffering a fatal fall costs a life. The gameplay therefore combines navigating the environment with choosing when to attack, avoid danger or recover health.

*Shinobi III* is a side-scrolling action game. The player controls a ninja who moves through a level, defeats enemies with a sword or by throwing shurikens, and avoids their attacks. The player has a health bar. Each hit removes some health, and the life is lost when the bar is empty or when the player falls into a pit.

- **Controls.** Directional pad (left, right, up, down), a jump button, an attack button (shuriken throw, or sword when an enemy is close) and a ninjutsu button (a special attack with very few uses, rarely pressed).

## 2. Subjects and gameplay protocol

| Subject | Scanning sessions | fMRI runs | Gameplay videos | Hours of gameplay | Hours of fMRI |
|---|---:|---:|---:|---:|---:|
| sub-01 | 12 | 53 | 201 | 7.9 | 9.7 |
| sub-02 | 12 | 53 | 183 | 8.0 | 10.0 |
| sub-06 | 11 | 47 | 100 | 7.0 | 7.6 |

Before the first scanning session, the subjects trained on the same three levels at home, at their own pace and with no imposed schedule. Those training sessions are not part of the challenge data.

In the scanner there are no phases. The three levels were played in a fixed order, in a loop (1 → 4 → 5 → 1 → …). A new gameplay video started right after the previous one ended, on the next level of the loop. An fMRI run stopped when the next gameplay video would have started after the 10-minute mark, so the length of a run varies. `Phase` is empty (`null`) in the summary files.

> [!IMPORTANT]
> **MISSING INFORMATION (TO DO):**
>
> - Please add the instructions given to subjects.
> - Please add prior familiarity with the game, if documented.

> [!NOTE]
> **Across games.** `sub-03` and `sub-05` did not play *Shinobi III*, so they do not appear here.

## 3. Recording and processing

Subjects played the emulated Sega Genesis game in the scanner. The acquisition and the fMRI preprocessing are the same for all games and are described in the [main README](../README.md). What is specific to this game:

- **Parcellated BOLD.** 153 fMRI runs, one array per run. Runs have 169 to 551 volumes (median 443).
- **Videos.** 320 × 224 pixels, 60 frames per second, with the game's audio (stereo, 44.1 kHz).
- **Timing.** Onsets and durations are computed at 60 frames per second, the rate at which the game was displayed and the rate of the videos.

> [!IMPORTANT]
> **MISSING INFORMATION (TO DO):**
>
> - Please confirm whether the acquisition, the fMRI preprocessing or the emulator settings of this game differ from the other games.
> - Please add the in-scanner controller.
> - Please add how the videos and annotations were produced.

## 4. Levels, attempts, and gameplay videos

```text
sub-01                              subject
└── ses-002                         scanning session, one visit to the scanner
    ├── run-01                      fMRI run, one continuous scan
    │   ├── 1 rep-000  165 s        gameplay video
    │   ├── 4 rep-000  159 s
    │   ├── 5 rep-000  151 s
    │   └── 1 rep-001  170 s
    └── run-02
        ├── 4 rep-001  130 s
        ├── 5 rep-001  147 s
        └── 1 rep-002  163 s
```

| Unit | Meaning |
|---|---|
| Scanning session | One visit to the scanner, containing several fMRI runs |
| fMRI run | One continuous fMRI scan (about 11 minutes), containing several gameplay videos |
| Level | A game environment that can be played repeatedly across fMRI runs and sessions |
| Gameplay video | One `.mp4` file, marked by a `Repetition` row in the events table; one level attempt in this game |

A level attempt has a single life (one full health bar). It ends when the level is completed or the life is lost. An fMRI run holds 1 to 5 gameplay videos with a recording (median 3). `rep-NNN` counts the gameplay videos of a level within a session.

Three levels were selected because their core mechanics are similar. They are named `1`, `4` and `5` in file names.

| Level | In the original game | Bosses |
|---|---|---|
| `1` | Round 1 | one mini-boss and one boss |
| `4` | beginning of Round 4 | none |
| `5` | beginning of Round 5 | one mini-boss |

Gameplay videos with a recording, per level, are 208 for level 1, 158 for level 4 and 118 for level 5.

> [!NOTE]
> **Across games.** In *Super Mario Bros. 3*, one gameplay video is one life, not one level attempt. Use gameplay or fMRI duration to compare data amounts across games; gameplay video counts use different units.

## 5. Controller actions and game events

Controller actions describe player inputs; game events describe states or changes in the game. The `Repetition` rows mark gameplay videos and are not controller actions or game events. There are 18 game-event labels, documented in `gamelogs/task-shinobi_events.json`.

The conventions of the labels (families, point and duration events, `Repetition`, `Screen/*` and `Action/*` rows) are described under "Event labels" in the [main README](../README.md). The tables below list every label of this game. **Count** is the number of events with that label in this dataset.

**Container**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Repetition` | 598 | duration | One gameplay video, from its first to its last frame. Carries the path of its video in `stim_file`; every other event falls inside one. |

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

**Annotation limitations**

- **The annotations of this game are less detailed than those of the Mario games**, because much less is known about how the game stores its state. In particular there is no information on which enemies are on screen, and there is no `EnemyOnScreen` label.
- `EnemyDefeated` does not say which enemy was defeated. It is detected from the points the game awards and covers only the four documented enemy values, so about a third of the scoring events (bosses and bonuses among them) have no row.
- `LevelCompleted` is detected from the fade at the end of the level. A cleared gameplay video whose recording stopped just before that fade has no `LevelCompleted` row, although its summary file says `cleared`.
- `PlayerState/Normal` covers every stretch of play in which the player is alive. It is present so that every game has a player state for every frame of play.

> [!NOTE]
> **Across games.** `Action/Attack` and `Action/Ninjutsu` exist only in *Shinobi III*, and *Shinobi III* has no `Action/Run`.

## 6. Files and naming

The folder layout, the file formats and the columns are the same for the four games (see "Data description" in the [main README](../README.md)). What is specific to this game:

- **Gameplay videos without a recording.** 114 gameplay videos have `Missing File` in `stim_file` (see the main README).
- **Gameplay video summaries.** Besides the fields common to all games, the summary files of this game have the following fields.

  | Field | Meaning |
  |---|---|
  | `ScoreGained` | Points gained during the gameplay video. |
  | `HealthLost` | Health lost during the gameplay video. |
  | `ShurikensThrown` | Number of shurikens thrown. |
  | `EnemiesDefeated` | Number of enemies defeated. |

  `Phase` is always `null` (no phases). `Outcome` counts in this dataset are `cleared` 403, `failed/fall` 73 and `failed/killed` 8.

## 7. Data completeness and limitations

- 114 gameplay videos have no recording (`Missing File`, see above).
- See also the annotation limitations in [section 5](#5-controller-actions-and-game-events).

> [!IMPORTANT]
> **MISSING INFORMATION (TO DO): MISSING DATA.** The main README points here for the list of missing data. Please add, for each subject, the 114 gameplay videos without a recording and the fMRI runs that are missing or incomplete (for example, gameplay without fMRI or fMRI without gameplay), with the reason where known, and any other known data issues.

## 8. Challenge split

**Challenge role.** *Shinobi III* is one of the three model training games, together with *Super Mario Bros.* and *Super Mario Bros. 3*. Its gameplay data and fMRI responses are released. *Shinobi III* combines platform navigation with ninja combat, broadening the training data beyond the Mario games with different audiovisual content, controller actions and game events.

**Cross-game validation.** Before submitting your predictions, you can assess your model's cross-game generalization by dividing the released model training data by game. For example, you can train your model on *Super Mario Bros.* and *Super Mario Bros. 3*, and then assess its prediction accuracy on *Shinobi III*. This cross-game generalization is only possible for `sub-01`, `sub-02` and `sub-06`.

## 9. References and related documentation

- [Main README](../README.md) of the release, with the comparison of all four games and the challenge split
- [Challenge website](https://algonautsproject.com/2027/)
- **Challenge paper.** Bersch D, Gifford AT, St-Laurent M, Harel Y, Pinsard B, Boyle J, Lam C, Delhaye H, Oliva A, Bellec L, Roig G, Cichy RM. *The Algonauts Project 2027 Challenge: How the Human Brain Makes Sense of Video Games.* [Paper](TODO: paper link)
- [Development Kit](TODO: Development Kit link)
- **Source project.** [Courtois NeuroMod (CNeuroMod)](https://www.cneuromod.ca/)
- **Dataset paper.** Harel Y, Pinsard B, Boyle J, et al. (2026). Gamer in the scanner: Event-related analysis of fMRI activity during retro videogame play guided by automated annotations of game content. *Imaging Neuroscience*. [https://doi.org/10.1162/IMAG.a.1256](https://doi.org/10.1162/IMAG.a.1256)

> [!IMPORTANT]
> **MISSING INFORMATION (TO DO):**
>
> - Please add the CNeuroMod source dataset and its citation.
> - Please add a gameplay reference for the original Sega Genesis game.
> - Please add the release version.