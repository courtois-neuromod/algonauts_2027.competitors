# Shinobi III: Return of the Ninja Master (`shinobi`)

*Shinobi III: Return of the Ninja Master* is a side-scrolling action game released by Sega for the Sega Genesis (Mega Drive) in 1993. Three subjects from the Courtois Project on Neural Modelling (CNeuroMod) played three levels of the game in the MRI scanner. It was the first of the four games to be acquired.

<p align="center">
  <img src="game_overview_shinobi.png" alt="Shinobi III levels and sessions" width="100%">
</p>

*Left, one frame from a sub-01 gameplay video of each included level. Right, the levels each subject played in each scanning session, with levels as rows and sessions as columns. The darkest shade marks the first session in which a level appears, and lighter shades give the number of gameplay videos in that session. A level's first appearance in the data does not show whether the subject had played it before.*

## Dataset at a glance

| Field | Dataset |
|---|---|
| Game | *Shinobi III: Return of the Ninja Master* (Sega, 1993) |
| Game identifier and platform | `ShinobiIIIReturnOfTheNinjaMaster-Genesis` (Sega Genesis) |
| Subjects | `sub-01`, `sub-02`, `sub-06` |
| Scanning sessions | 35 |
| fMRI runs | 153 |
| Levels | 3 |
| Gameplay videos | 484 (one gameplay video = one level attempt with a single life and a full health bar); another 114 were lost during data collection (see [section 6](#6-data-completeness-and-limitations)) |
| Hours of gameplay | 22.9 |
| Hours of fMRI | 27.3 |
| Median gameplay video length | 162 s (from 25 to 381 s) |
| Data streams | Video, audio, controller actions, game event annotations, fMRI |
| Video frame rate | 60 frames per second |
| fMRI repetition time (TR) | 1.49 s |
| Event rows | 183,953 |
| Labels | 26 (7 controller actions, 18 game events, and `Repetition`) |

> [!NOTE]
> **What sets *Shinobi III* apart**
>
> - **Levels and gameplay videos.** Only three levels, with long gameplay videos (median 162 s). One level attempt has a single life (starting with a full health bar).
> - **Subject coverage.** Only `sub-01`, `sub-02`, and `sub-06` played *Shinobi III*; `sub-03` and `sub-05` did not.
> - **Annotations.** Less detailed than in the Mario games, with no `EnemyOnScreen` label and enemy defeats that do not name the enemy.
> - **At-home training.** *Shinobi III* is the only game for which subjects completed at-home training prior to their first fMRI session.

> [!NOTE]
> **Challenge role.** One of the three model training games. Its gameplay data and fMRI responses are released. See [section 7](#7-challenge-split).

---

## 1. About the game

*Shinobi III* is a side-scrolling action game. The player controls Joe Musashi, a ninja fighting his way through enemy-filled stages to stop the Neo Zeed organization. The immediate task is to advance through each stage, cross obstacles, and survive encounters with enemies. Movement includes running, jumping, and a second jump in mid-air, while combat combines throwing stars called shurikens with close-range attacks. Special techniques called ninjutsu provide additional abilities, such as damaging enemies or temporarily protecting the player. Enemy attacks reduce a health bar, and collecting health items restores it; losing all health or suffering a fatal fall costs a life. The gameplay therefore combines navigating the environment with choosing when to attack, avoid danger, or recover health.

**Controls.** Directional pad (left, right, up, down), a jump button, an attack button (shuriken throw, or sword when an enemy is close), and a ninjutsu button (a special attack with very few uses, rarely pressed). The game's button-to-action mapping is:

| Button | Action |
|---|:---|
| `A` | Action/Ninjutsu |
| `B` | Action/Attack |
| `C` | Action/Jump |
| `DOWN` | Action/Down |
| `UP` | Action/Up |
| `LEFT` | Action/Left |
| `RIGHT` | Action/Right |

## 2. Subjects and gameplay protocol

| Subject | Scanning sessions | fMRI runs | Gameplay videos | Hours of gameplay | Hours of fMRI |
|---|---:|---:|---:|---:|---:|
| sub-01 | 12 | 53 | 201 | 7.9 | 9.7 |
| sub-02 | 12 | 53 | 183 | 8.0 | 10.0 |
| sub-06 | 11 | 47 | 100 | 7.0 | 7.6 |

Before the first scanning session, the subjects trained on the same three *Shinobi III* levels at home, at their own pace and with no imposed schedule. Those training sessions are not part of the challenge data. Among the subjects, only `sub-01` had prior experience with the game.

The fMRI runs were not divided into phases. Subjects were given minimal instructions to "play *Shinobi III*". The three practiced levels were played in a loop in a fixed order (1 → 4 → 5 → 1 → …). Within the same fMRI run, a new gameplay attempt started ~6 s after the end of the previous one, up until the 10-minute mark after which the run was stopped once the ongoing level was completed. Due to variability in gameplay duration, the length of each run varies.

> [!NOTE]
> **Across games.** `sub-03` and `sub-05` did not play *Shinobi III*, so they do not have data in this dataset. All five subjects played the three Mario games.

## 3. Acquisition and processing

Subjects played the emulated Sega Genesis game in the scanner. The acquisition and the fMRI preprocessing follow the same protocol for all games and are described in [DATASET.md](../DATASET.md#fmri-responses-fmri_timeseriesh5) and the [main README](../README.md#data-acquisition-and-preprocessing). The specifics of the fMRI runs, videos, and timing of this game are summarized below.

- **Parcellated blood-oxygen-level-dependent (BOLD) signal.** 153 fMRI runs, one array per run. Runs have 169 to 551 fMRI samples (median 443).
- **Videos.** 320 × 224 pixels, 60 frames per second, with the game's audio (stereo, 44.1 kHz).
- **Timing.** Onsets and durations are computed at 60 frames per second, the rate at which the game was displayed and the rate of the videos.

## 4. Levels, level attempts, and gameplay videos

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

A level attempt has a single life (one full health bar). It ends when the level is completed or the life is lost due to a fall or a loss of health. An fMRI run holds 1 to 5 gameplay videos (median 3), not counting lost ones. `rep-NNN` counts the gameplay videos of a given level within a session.

Three levels were selected because their core mechanics are similar. They are labeled `1`, `4`, and `5` in file names.

| Level | In the original game | Bosses |
|---|---|---|
| `1` | Round 1 | one mini-boss and one boss |
| `4` | beginning of Round 4 | none |
| `5` | beginning of Round 5 | one mini-boss |

Gameplay videos per level, not counting lost ones, are 208 for level 1, 158 for level 4, and 118 for level 5. Unfortunately, a number of gameplay states were lost due to a bug in the exportation of gym-retro replay files (`.bk2`) that affected levels 4 and 5 disproportionately.

> [!NOTE]
> **Across games.** In *Super Mario Bros. 3*, one gameplay video is one life. In *Shinobi III*, one gameplay video is one level attempt, which has a single life. In *Super Mario Bros.* and *Super Mario All-Stars*, one gameplay video is one level attempt that starts with three lives. Use gameplay or fMRI duration to compare data amounts across games; gameplay video counts use different units.

## 5. Controller actions and game events

Each `events.tsv` file lists timed occurrences like gameplay videos, controller actions, and game events within an fMRI run, sorted by their onset. Occurrence types are specified under the `trial_type` column. These types fall under one of three categories:

- **`Repetition` rows** mark a gameplay video within the run, its start time (`onset`), its duration (`duration`), and the path to its video file (`stim_file`).
- **Controller actions** indicate the subject's button presses and holds, including directional input. Their labels begin with `Action/`, for example `Action/Jump`, and their duration gives the time the button was held for.
- **Game events** indicate events that happened during play, such as `ItemCollected/Shurikens`, `EnemyDefeated`, `PlayerDamaged`, `HealthGained`, or `LevelCompleted`. There are 18 game event labels in *Shinobi III*, documented in `gamelogs/task-shinobi_events.json`.

The conventions of the `trial_type` labels are described under "Event labels" in [DATASET](../DATASET.md#event-labels) at the root of this repository. The tables below list every label in the *Shinobi III* game.

**Container**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Repetition` | 598 | duration | One gameplay video (one level attempt, one life starting with a full health bar). Carries the path of its video in `stim_file`; every other event falls inside a `Repetition`. |

**Screen**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Screen/Death` | 81 | duration | The death animation plays after the player dies. |
| `Screen/GameOver` | 6 | duration | The GAME OVER screen appears after the last life is lost. |
| `Screen/Gameplay` | 898 | duration | The player controls the character during gameplay. |
| `Screen/LevelEnd` | 403 | duration | The level-clear sequence plays after the player finishes the stage. |
| `Screen/Transition` | 470 | duration | The game shows travel between areas or a fade into play. |

**Actions**

Actions log the onset and duration of subjects' button presses. The button-to-action mapping for *Shinobi III* is described in [section 1](#1-about-the-game).

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `Action/Attack` | 42,043 | duration | The player presses attack to strike nearby enemies or throw shuriken; holding it guards. |
| `Action/Down` | 17,706 | duration | The player holds down to crouch or presses down with jump to drop from overhead supports. |
| `Action/Jump` | 36,768 | duration | The player presses jump to leap, double-jump, or kick off a wall. |
| `Action/Left` | 9,611 | duration | The player holds left to move or steer left. |
| `Action/Ninjutsu` | 19 | duration | The player presses ninjutsu to cast the selected ninja spell. |
| `Action/Right` | 38,575 | duration | The player holds right to move or steer right. |
| `Action/Up` | 4,728 | duration | The player presses up with jump to grab a ceiling, rope, or overhead beam. |

**Level progress**

| Label | Count | Type | Meaning |
|---|---:|---|---|
| `LevelStarted` | 484 | point | A new level attempt begins at the start of the level. |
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

> [!NOTE]
> **Across games.** `Action/Attack` and `Action/Ninjutsu` exist only in *Shinobi III*, while *Shinobi III* has no `Action/Run` like the Mario games.

## 6. Data completeness and limitations

**Missing gameplay videos.** 114 gameplay videos have no video file. A bug affected the exportation of some gameplay states into gym-retro replay files (`.bk2`) during data acquisition. As the gameplay videos, controller actions, and game events are reconstructed from `.bk2` files, these gameplay videos have no annotations listed in their run's `.tsv` file, no video, and no low-level features (`*_lowlevel.npy`). These missing gameplay videos are identified with the `Missing File` tag under the `stim_file` column in the events tables. This data loss affects levels 4 and 5 disproportionately.

**Missing fMRI samples.** One gameplay video, `sub-02_ses-013_task-shinobi_run-02_level-1_rep-002_recording.mp4`, was acquired at the end of a run that reached the maximum duration allowed by the fMRI sequence (894 s, i.e., 600 fMRI samples acquired every 1.49 s), meaning that the tail end of that gameplay video is missing 2 fMRI samples to achieve full coverage (the play finished after the scanner offset).

**Annotation limitations.** The game events were extracted by interpreting the [random-access memory (RAM)](../DATASET.md#memory-ram-mining) following a crafted set of rules. They are susceptible to errors and edge cases, and should not be considered ground truth (see the note on annotation accuracy in [DATASET](../DATASET.md#events-tables-game_events_desc-annotated_eventstsv)). Known issues in the current *Shinobi III* annotations include:

- **The annotations of this game are less detailed than those of the Mario games**, because much less is documented about how the game stores its state. In particular, there is no information on which enemies appear on screen, and there is no `EnemyOnScreen` label.
- `EnemyDefeated` events do not specify which enemy was defeated. Those are detected from the points the game awards and cover only the four documented enemy values, so about a third of the scoring events (bosses and bonuses among them) are not captured.
- `ItemCollected/Shurikens` events are mostly accurate but also include the reset of the shuriken counter to 50 after a life is lost.
- `HealthGained` events are mostly accurate but also include the refill of the health bar after a life is lost.
- `LifeGained` events are mostly lives awarded on the end-of-round bonus screen, not during play.
- `LevelCompleted` is detected from the screen fade out at the end of the level. A gameplay video that stopped just before the fade out has no `LevelCompleted` event despite being cleared.
- `PlayerState/Normal` covers every stretch of play in which the player is alive.
- `Action/...` player inputs, `Screen/...`, `PlayerState/...`, `PlayerDamaged` and `PlayerDied/...` events have no known issues. 


## 7. Challenge split

**Challenge role.** *Shinobi III* is one of the three model training games, together with *Super Mario Bros.* and *Super Mario Bros. 3*. Its gameplay data and fMRI responses are released. *Shinobi III* combines platform navigation with ninja combat, broadening the training data beyond the Mario games with different audiovisual content, controller actions, and game events.

**Cross-game validation.** Before submitting your predictions, you can assess your model's cross-game generalization by dividing the released model training data by game. For example, you can train your model on *Super Mario Bros.* and *Super Mario Bros. 3*, and then assess its prediction accuracy on *Shinobi III*. This cross-game generalization is only possible for `sub-01`, `sub-02`, and `sub-06`.

## 8. References and related documentation

### References

- **Challenge paper.** Bersch D, Gifford AT, St-Laurent M, Harel Y, Pinsard B, Boyle J, Lam C, Delhaye H, Oliva A, Bellec L, Roig G, Cichy RM (2026). The Algonauts Project 2027 Challenge: How the Human Brain Makes Sense of Video Games. *arXiv*. [https://arxiv.org/abs/2612.12155](https://arxiv.org/abs/2612.12155)
- **CNeuroMod paper.** Boyle JA, Pinsard B, St-Laurent M, et al. (2026). The CNeuroMod Dataset: Intensive Neuroimaging Across Diverse Tasks to Build Omnimodal Models of Individual Brains and Behaviour. *bioRxiv*. [https://doi.org/10.64898/2026.12.02.770826](https://doi.org/10.64898/2026.12.02.770826)
- **Dataset paper.** Harel Y, Pinsard B, Boyle J, et al. (2026). Gamer in the scanner: Event-related analysis of fMRI activity during retro videogame play guided by automated annotations of game content. *Imaging Neuroscience*. [https://doi.org/10.1162/IMAG.a.1256](https://doi.org/10.1162/IMAG.a.1256)
- **Original Sega game.** Sega (1993). *Shinobi III: Return of the Ninja Master* [Video game]. Sega. (Sega Genesis)

### Related documentation

- [Main README](../README.md) and [DATASET.md](../DATASET.md) compare all four games and detail the challenge split.
- [Challenge website](https://algonautsproject.com/2027/)
- [Development Kit](https://colab.research.google.com/drive/1oy6OKt_wQkg9pf4-oJ20FICP-OjpMHde?usp=sharing)
- [Courtois Project on Neural Modelling (CNeuroMod) website](https://www.cneuromod.ca/)
