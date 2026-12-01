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

## Files of this game

The folder layout, the file formats and the columns are the same for the four games: see "Data format" in the [main README](../README.md). What is specific to this game:

- **Parcellated BOLD.** 332 runs, one array per run. Runs have 21 to 600 volumes (median 325).
- **Videos.** 240 × 224 pixels, 60.0998 frames per second (the console's native rate), with the game's audio (stereo, 44.1 kHz).
- **Timing.** Onsets and durations are computed at 60.0998 frames per second, the rate at which the game was displayed and the rate of the videos.
- **Repetitions without a recording.** 358 repetitions have `Missing File` in `stim_file` (see the main README).
- **Repetition summaries.** Besides the fields common to all games, the summary files of this game have:

  | Field | Meaning |
  |---|---|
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

  `Phase` is `discovery` or `practice`. `Outcome` counts in this dataset: `failed/killed` 2,738, `failed/fall` 926, `cleared` 277, `incomplete/interrupted` 71, `failed/timeout` 19.

## Annotations

The conventions of the labels (families, point and duration events, `Repetition`, `Screen/*` and `Action/*` rows) are described under "Annotations" in the [main README](../README.md). The tables below list every label of this game. **Count** is the number of events with that label in this dataset. In the labels written with `<enemy>`, `<item>`, `<projectile>` or `<card>`, that part is replaced by the name of an object, e.g. `EnemyOnScreen/Goomba`.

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
