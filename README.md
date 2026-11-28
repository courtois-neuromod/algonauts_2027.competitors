# The Algonauts Project 2027 Challenge

This GitHub repository contains data and code for the Algonauts Project 2027 challenge. If you experience problems with the data or code, please get it touch with the Algonauts Team at (algonauts.mit@gmail.com).


## 🔍 Overview

### The Algonauts Project

The [Algonauts Project](https://algonautsproject.com/), first launched in 2019, is on a mission to bring biological and machine intelligence researchers together on a common platform to exchange ideas and pioneer the intelligence frontier. Inspired by the astronauts' exploration of space, "algonauts" explore biological and artificial intelligence with state-of-the-art algorithmic tools, thus advancing both fields.

## Games in the Algonauts 2027 dataset

**The 2027 challenge.** Participants build models that predict brain activity during video game play. For each run they receive the video of what the subject saw and heard, the annotated game events and, for the training games, the fMRI responses in 1,134 brain parcels. Models are trained on three games (Mario, Mario 3, Shinobi) and tested on a fourth one (Mario All-Stars), whose fMRI responses are withheld.

Subjects of the Courtois NeuroMod project played four retro video games in the MRI scanner. Each game has its own README with the same sections, linked from the game names below; this page compares them.

| [Mario](mario/) | [Mario All-Stars](mariostars/) | [Mario 3](mario3/) | [Shinobi](shinobi/) |
|---|---|---|---|
| ![Mario](mario/game_overview_mario.png) | ![Mario All-Stars](mariostars/game_overview_mariostars.png) | ![Mario 3](mario3/game_overview_mario3.png) | ![Shinobi](shinobi/game_overview_shinobi.png) |

### Comparison

| | [Mario](mario/) | [Mario All-Stars](mariostars/) | [Mario 3](mario3/) | [Shinobi](shinobi/) |
|---|---|---|---|---|
| Game and platform | *Super Mario Bros.*, NES | *Super Mario All-Stars* (SMB remake), SNES | *Super Mario Bros. 3*, NES | *Shinobi III*, Sega Genesis |
| Subjects | 01, 02, 03, 05, 06 | 01, 02, 03, 05, 06 | 01, 02, 03, 05, 06 | 01, 02, 06 |
| Sessions | 119 | 49 | 89 | 35 |
| Runs | 463 | 178 | 332 | 153 |
| Levels | 22 | 22 (same as Mario) | 80 | 3 |
| Repetitions | 3,215 | 1,212 | 4,031 | 484 |
| One repetition (.mp4) is | one attempt (three lives) | one attempt (three lives) | **one life** (1,574 attempts) | one attempt (one full healthbar)|
| Median repetition length | 80 s | 83 s | 24 s | 162 s |
| Hours of gameplay | 80.4 | 30.7 | 40.7 | 22.9 |
| Action labels | 6 | 6 | 6 | 7 (+ `Attack`, `Ninjutsu`; no `Run`) |
| Game-event labels | 66 | 65 | 213 | 18 |
| Challenge role | model training | ID test (fMRI withheld) | model training | model training |

Repetition counts, lengths and gameplay hours cover the repetitions that have a recording; 358 Mario 3 and 114 Shinobi repetitions have none (`Missing File` in the events files). All games share the acquisition (TR = 1.49 s), the fMRI preprocessing (1,134 parcels) and the recording format (one video per repetition at about 60 frames per second, one events file per run).

### Differences that matter when using the data

- **Repetition counts are not comparable across games.** In Mario 3 one repetition is one life; in the other games it is one attempt. Compare data amounts in hours.
- **Subjects differ by game.** Shinobi has three subjects (sub-01, sub-02, sub-06): sub-03 and sub-05 did not play it. Only sub-01, sub-02 and sub-06 played all four games.
- **Mario and Mario All-Stars share their levels.** The same 22 levels appear in NES and SNES versions, with different graphics and sound.
- **Vocabularies differ in size.** The Mario games share most labels, but 182 of Mario 3's labels occur in no other game. Shinobi has its own action buttons (`Attack`, `Ninjutsu`).
- **Frame rates differ slightly.** Mario and Shinobi videos and events are at 60 frames per second; Mario All-Stars and Mario 3 are at the consoles' native rate, about 60.1 frames per second.

### Protocol and level sequence

The sequence of the levels played differed across phases and games. Each repetition's phase is stored as `Phase` in its `game_replays/*_summary.json`.

- **Mario** had a `discovery` phase, in which the levels were played in the game's order and each level was retried until it was completed before moving to the next one, followed by a `practice` phase, in which the levels were selected randomly (871 / 2,344 repetitions).
- **Mario All-Stars** had a `practice` phase only.
- **Mario 3** also had a `discovery` phase, but the player moved on to the next level after each attempt (three lives) whether or not the level was completed; it was followed by a `practice` phase (786 / 3,245 repetitions).
- **Shinobi** had a self-paced training phase outside the scanner. In the scanner, the three levels were played in a fixed order, in a loop (levels 1, 4, 5); its `Phase` field is empty.

The datasets were acquired in this order: Shinobi, Mario, Mario All-Stars, Mario 3.

### Annotations

During the scan, the task recorded the controller inputs of each repetition. Each repetition was then played back in the game emulator, which reproduces the repetition frame by frame and gives access to the game's memory (position, lives, score, objects on screen, etc.) at every frame. Game-specific rules turn these frame-by-frame variables and the recorded button presses into events, which are placed on the timeline of the fMRI run and written to one `*_desc-annotated_events.tsv` file per run. Each dataset lists its labels in `task-<game>_events.json` and documents them in its own README.

**Categories.** Labels are hierarchical: the part before the first `/` is the family. Some families are filled with the name of an object, e.g. `EnemyOnScreen/Goomba`.

| Category | Labels | What it marks | Games |
|---|---|---|---|
| Container | `Repetition` | One row per repetition, with the path of its video; every other event falls inside one | all |
| Screens | `Screen/*` | What the screen shows; exactly one is active at any frame (`Gameplay`, `LevelIntro`, `Death`, `LevelEnd`, `Transition`, `GameOver`) | all |
| Actions | `Action/*` | Button holds, named by their function in the game | all |
| Level progress | `LevelStarted`, `LevelRestarted`, `LevelCompleted`, `LevelExited/*` | Start, restart after a death, completion, exit through a warp | all |
| Player outcomes | `PlayerDamaged`, `PlayerDied/*`, `LifeGained`, `HealthGained` | Hits, deaths by cause (`Enemy`, `Fall`, `Timeout`), extra lives, health | all |
| Player states | `PlayerState/*` | The form or power-up of the player (`Small`, `Super`, `Fire`, `Star`, the Mario 3 suits) and the recovery after a hit | all |
| Enemies | `EnemyOnScreen/*`, `EnemyDefeated/*` | An enemy type is visible; an enemy is defeated (by `Stomp`, `Projectile` or `Shell` in the Mario games) | all (`EnemyOnScreen`: Mario games only) |
| Projectiles | `ProjectileOnScreen/*`, `ProjectileAppeared/*` | Projectiles visible (Mario 3) or thrown (Shinobi) | Mario 3, Shinobi |
| Items and blocks | `ItemOnScreen/*`, `ItemCollected/*`, `BlockSmashed`, `GoalCardCollected/*` | Items visible or picked up, bricks smashed | all (only `ItemCollected` in Shinobi) |
| Level landmarks and timers | `FlagpoleVisible`, `CastleVisible`, `GoalCardVisible`, `PipeEntered`, `TimerWarningStarted`, `PSwitchStarted`, `PSwitchExpired`, `AutoScrollStarted`, `ShellStartedMoving`, `WeaponPowerupStarted/*` | Game-specific moments of a level | game-specific |

Point events (a coin, a death) have a duration of 0; durational events (button holds, screens, player states, objects on screen) span the frames they last.

### Challenge split

The three model training games are Mario, Mario 3 and Shinobi; their gameplay data and fMRI responses are released. For in-distribution (ID) testing, we use Mario All-Stars, the visually enhanced remake of Mario that updates the graphics while preserving the original levels and basic actions. Its gameplay data are released and its fMRI responses are withheld.

### Shared documentation

**Parcels.** The 1,134 columns of the BOLD arrays are the parcels of the `cneuromod2026` atlas: 996 cortical (Schaefer 2018), 50 subcortical (Tian 2020) and 88 cerebellar (Nettekoven 2024) parcels. The atlas image and the table of parcel names are in [`atlases/`](atlases/).

**Challenge.** Website of the Algonauts Project: <https://algonautsproject.com/>.

**Source datasets.** The challenge data are a curated subset of four datasets of the [Courtois NeuroMod project](https://www.cneuromod.ca/) ([documentation](https://docs.cneuromod.ca)): [mario](https://github.com/courtois-neuromod/mario), [mariostars](https://github.com/courtois-neuromod/mariostars), [mario3](https://github.com/courtois-neuromod/mario3) and [shinobi](https://github.com/courtois-neuromod/shinobi).

**Citations.**
- Shinobi dataset: Harel et al. (2026), *Gamer in the scanner: Event-related analysis of fMRI activity during retro videogame play guided by automated annotations of game content*, Imaging Neuroscience, [doi:10.1162/IMAG.a.1256](https://doi.org/10.1162/IMAG.a.1256).
- Mario dataset: Paugam et al. (2025), bioRxiv, [doi:10.1101/2025.11.28.691119](https://doi.org/10.1101/2025.11.28.691119).
- Game controller: Harel et al. (2023), PLOS ONE, [doi:10.1371/journal.pone.0290158](https://doi.org/10.1371/journal.pone.0290158).

**Missing information**
- Add link to the Development Kit
- Add link to the challenge paper
- Add the column order of the parcels
- Add full titles and years of the citations, and the atlas references
