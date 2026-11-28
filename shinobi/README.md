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

## Files of this game

The folder layout, the file formats and the columns are the same for the four games: see "Data format" in the [main README](../README.md). What is specific to this game:

- **Parcellated BOLD.** 153 runs, one array per run. Runs have 169 to 551 volumes (median 443).
- **Videos.** 320 × 224 pixels, 60 frames per second, with the game's audio (stereo, 44.1 kHz).
- **Timing.** Onsets and durations are computed at 60 frames per second, the rate at which the game was displayed and the rate of the videos.
- **Extra column in the events files.** `logged_duration`: on a `Repetition` row, the duration of the repetition logged by the task during the scan; also set when the recording is missing. Empty on the other rows.
- **Repetitions without a recording.** 114 repetitions have `Missing File` in `stim_file` (see the main README).
- **Repetition summaries.** Besides the fields common to all games, the summary files of this game have:

  | Field | Meaning |
  |---|---|
  | `ScoreGained` | Points gained during the repetition. |
  | `HealthLost` | Health lost during the repetition. |
  | `ShurikensThrown` | Number of shurikens thrown. |
  | `EnemiesDefeated` | Number of enemies defeated. |

  `Phase` is always `null` (no phases). `Outcome` counts in this dataset: `cleared` 403, `failed/fall` 73, `failed/killed` 8.

## Annotations

The conventions of the labels (families, point and duration events, `Repetition`, `Screen/*` and `Action/*` rows) are described under "Annotations" in the [main README](../README.md). The tables below list every label of this game. **Count** is the number of events with that label in this dataset. In the labels written with `<enemy>`, `<item>`, `<projectile>` or `<card>`, that part is replaced by the name of an object, e.g. `EnemyOnScreen/Goomba`.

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
