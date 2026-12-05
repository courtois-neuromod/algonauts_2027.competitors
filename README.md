# The Algonauts Project 2027 Challenge

![The Algonauts Project 2027 Challenge: How the Human Brain Makes Sense of Video Games](images/algonauts2027_banner_no_label.png)

This GitHub repository contains data and code for the Algonauts Project 2027 challenge. For general inquiries about the Algonauts Project, please contact [algonauts.mit@gmail.com](mailto:algonauts.mit@gmail.com). For specific questions about the Algonauts Project 2027 challenge, please use the [Codabench Forum](TODO: Codabench forum link).

## 🔍 Overview

### The Algonauts Project

The [Algonauts Project](https://algonautsproject.com/), first launched in 2019, is on a mission to bring biological and machine intelligence researchers together on a common platform to exchange ideas and pioneer the intelligence frontier. Inspired by the astronauts' exploration of space, "algonauts" explore human and artificial intelligence with state-of-the-art algorithmic tools, thus advancing both fields.

### The 2027 challenge

Understanding how the human brain works is one of the key challenges that science and society face. The goal of the Algonauts Project is to provide a platform for researchers in biological and artificial intelligence to cooperate and compete in developing encoding models that predict brain responses to perception and action. By comparing these predicted responses with those measured from the human brain, the challenge provides an open and quantitative way to assess progress in explaining human brain activity.

Earlier Algonauts challenges asked how well encoding models could predict brain responses during passive perception. The 2027 challenge takes the next step from passive perception to active interaction. When playing video games, perception and action form a closed loop: what players see and hear guides their decisions and actions, and those actions shape what they see and hear next.

Challenge participants train encoding models that predict human fMRI responses during videogame play and that generalize across games. In collaboration with the [Courtois NeuroMod Project (CNeuroMod)](https://www.cneuromod.ca/), we provide the following resources:

- Gameplay data from three model training games: [*Super Mario Bros.*](mario/README.md), [*Super Mario Bros. 3*](mario3/README.md), and [*Shinobi III: Return of the Ninja Master*](shinobi/README.md). The gameplay data include video, audio, controller actions, and game event annotations.
- Brain responses recorded with functional magnetic resonance imaging (fMRI) while subjects played the three model training games. The encoding models use the gameplay data to predict these fMRI responses across 1,134 brain parcels that cover the entire brain, including the cerebellum.
- A [Development Kit](TODO: Development Kit link) and video tutorial showing how to explore the data, train the challenge baseline encoding model, and prepare a submission.

Open to all, this challenge provides transparent, directly comparable results through public leaderboards. For more details on the challenge, you can visit the [website](https://algonautsproject.com/2027/), read the [paper](TODO: paper link), or watch [this video](TODO: video link).

![Figure 1: Overview of the Algonauts Project 2027 challenge](images/algonauts_2027_challenge_overview.png)

**Figure 1 | Overview of the Algonauts Project 2027 challenge.** **(A-B)** Challenge participants receive gameplay data in the form of video, audio, controller actions, and game events from four challenge games: *Super Mario Bros.* (SMB), *Super Mario All-Stars*, *Super Mario Bros. 3* (SMB3), and *Shinobi III: Return of the Ninja Master*. **(C)** This data serves as input to encoding models that predict fMRI responses across 1,134 brain parcels. **(D)** During the challenge Development Phase, models are trained on released fMRI data from SMB, SMB3, and Shinobi III, and tested on all recorded levels from *Super Mario All-Stars* for in-distribution (ID) generalization. The brain maps show the prediction accuracy of the challenge baseline model on the ID test data, measured as Pearson's *r* for each brain parcel and averaged across the five test subjects. **(E)** During the Generalization Phase, models are tested on out-of-distribution (OOD) games for OOD generalization, with performance determining the final challenge ranking. **(D,E)** All gameplay data are released for both ID and OOD test sets, while the corresponding fMRI responses remain hidden. **(F)** During the Post-Challenge Phase, both ID and OOD testing remains available as public benchmarks.

### Challenge phases

The challenge has two competitive phases. During the Development Phase, challenge participants train their encoding models and test them in-distribution (ID). During the Generalization Phase, the encoding models are tested out-of-distribution (OOD), and the resulting scores determine the final challenge ranking. Both ID and OOD generalization tests remain available after the challenge is over in the Post-Challenge Phase.

| Phase | Dates | Test data (fMRI withheld) | Submissions per team |
|---|---|---|---|
| Development Phase | Dec 14, 2026 – Jun 13, 2027 | ID game (*Super Mario All-Stars*) | Unlimited |
| Generalization Phase | Jun 14 – Jun 20, 2027 | OOD games (hidden) | Up to 10 |
| Post-Challenge Phase | Jun 21, 2027 – Indefinite | ID and OOD games, separate leaderboards | Unlimited |

#### Development Phase (6 months)

**Model training.** The three model training games are [*Super Mario Bros.*](mario/README.md), [*Super Mario Bros. 3*](mario3/README.md) and [*Shinobi III: Return of the Ninja Master*](shinobi/README.md). We provide approximately 25 to 33 hours of gameplay data per subject. We also release the corresponding fMRI responses for model training.

**ID testing.** ID testing is based on the visually enhanced remake of *Super Mario Bros.* from [*Super Mario All-Stars*](mariostars/README.md), a collection of four Mario remakes. This remake preserves the original levels and basic actions. We release approximately 4 to 8 hours of gameplay data per subject across all 22 recorded levels. The corresponding fMRI responses remain hidden. Challenge participants [submit predicted fMRI responses](https://algonautsproject.com/2027/challenge.html#submission) for the ID game to Codabench, where they are scored against the hidden responses (see [Evaluation and submission](https://algonautsproject.com/2027/challenge.html#evaluation)). Participants can use the ID scores to compare model variants during this phase.

#### Generalization Phase (1 week)

**OOD testing.** At the start of this phase, we will reveal the [OOD games](https://algonautsproject.com/2027/data.html#ood-games) and release approximately 2 hours of gameplay data per test subject. We provide the same gameplay data modalities as during the Development Phase and keep the corresponding fMRI responses hidden. To limit game-specific preparation, we will withhold the game identities until this phase begins. Challenge participants submit predicted fMRI responses for the OOD games to Codabench, where they are scored against the hidden responses. The resulting OOD generalization scores will determine the final challenge ranking.

#### Post-Challenge Phase (indefinite)

Following the competitive phases, the ID and OOD generalization tests remain open as public benchmarks. Participants can submit predictions for the same ID and OOD test gameplay data to compare future encoding models with submissions from the official challenge. The corresponding fMRI responses remain hidden.

### Important dates

| Event | Date |
|---|---|
| Development Phase | Dec 14, 2026 – Jun 13, 2027 |
| Generalization Phase | Jun 14 – Jun 20, 2027 |
| Report and code deadline | Jun 30, 2027 |
| Results announced | Jul 7, 2027 |
| [CCN 2027](http://2027.ccneuro.org/), Edinburgh | Jul 26–29, 2027 |

Submission deadlines are at 23:59 Anywhere on Earth (AoE, UTC−12) on the dates listed. This also applies to the report and code deadline.

The challenge concludes with a session at CCN 2027 in Edinburgh (UK) featuring an overview of the results, presentations by the invited teams and discussion. The session date, time and room will be announced.

### Prizes

The Algonauts challenge 2027 Prizes are sponsored by [Karavela](https://karavela.ai/en):

- 1st place: €7,500
- 2nd place: €4,500
- 3rd place: €3,000

Each of the top three teams will also receive €1,500 in travel reimbursement from The Hessian Center for Artificial Intelligence (hessian.AI)[https://www.hessian.ai/] to present at CCN 2027.

### Challenge Development Kit

The [Development Kit](TODO: Development Kit link) is an interactive Python notebook that runs on Google Colab or locally as a Jupyter Notebook, and includes the following sections:

1. **Setup:** Install the required libraries and access the tutorial data.
2. **Data familiarization:** Explore the gameplay videos, controller actions and game events alongside the corresponding fMRI responses.
3. **Feature extraction:** Convert gameplay video, audio, controller actions and game event annotations into model features.
4. **Encoding model training:** Train the challenge baseline model to predict fMRI responses from gameplay features, then compare its predictions with the measured responses.
5. **Challenge submission:** Prepare and format your predicted fMRI responses before uploading them to Codabench.

### Challenge rules

1. Challenge participants can use any encoding model derived from any source and may use [external training data](https://algonautsproject.com/2027/data.html#external-data). However, training models on any neural responses corresponding to the ID or OOD test gameplay data is prohibited.
2. Each team can make an unlimited number of submissions during the Development Phase and a maximum of ten submissions during the Generalization Phase. Each team can only compete using one account. **Violation of either rule 1 or rule 2 will result in disqualification from the challenge.**
3. To promote open science, challenge participants who wish to be considered for the final ranking must publish a short report (approximately 4–8 pages) describing their encoding model and methodology on a preprint server (e.g., *arXiv* or *bioRxiv*). Participants must send the preprint link to the organizers by [filling out this form](https://docs.google.com/forms/d/e/1FAIpQLSdZY-8LlFRP8UwApTOud4abFKHYZJWoLZtYmwor3snr8cguFA/viewform) by June 30, 2027.
4. The three highest-ranked teams must make their code openly available (e.g., on GitHub) and submit the code repository link to the organizers using [the same form](https://docs.google.com/forms/d/e/1FAIpQLSdZY-8LlFRP8UwApTOud4abFKHYZJWoLZtYmwor3snr8cguFA/viewform) by June 30, 2027. In the spirit of open science, all teams are encouraged to make their code openly available.

### Challenge resources

- [Website](https://algonautsproject.com/2027/)
- [Challenge Paper](TODO: paper link)
- [Challenge overview video](TODO: video link)
- [Challenge Data](https://algonautsproject.com/2027/data.html)
- [Data access form](https://docs.google.com/forms/d/e/1FAIpQLSetRtM00-cdlf_z0j2h44NewoeKhaDXNgZ1WZmFvmXC32bWTw/viewform)
- [Development Kit](TODO: Development Kit link)
- [Development Kit tutorial video](TODO: video link)
- [Codabench](TODO: Codabench link)
- [Codabench submission walkthrough](TODO: video link)
- [Post-Challenge Phase ID leaderboard](TODO: Codabench ID leaderboard link)
- [Post-Challenge Phase OOD leaderboard](TODO: Codabench OOD leaderboard link)
- [CNeuroMod](https://www.cneuromod.ca/)

### Citation

If you use the resources provided by the Algonauts Project 2027 challenge, please cite the following papers:

> - Bersch D, Gifford AT, St-Laurent M, Harel Y, Pinsard B, Boyle J, Lam C, Delhaye H, Oliva A, Bellec L, Roig G, Cichy RM. The Algonauts Project 2027 Challenge: How the Human Brain Makes Sense of Video Games. *Preprint link to be added.*
> - CNeuroMod publication. *To be added.*

The *Super Mario Bros.* and *Shinobi III* datasets and the videogame controller are described in the following papers. 

> - Harel Y, Pinsard B, Boyle J, et al. (2026). Gamer in the scanner: Event-related analysis of fMRI activity during retro videogame play guided by automated annotations of game content. *Imaging Neuroscience*. [https://doi.org/10.1162/IMAG.a.1256](https://doi.org/10.1162/IMAG.a.1256) (*Shinobi III* dataset)
> - Paugam F, Pinsard B, St-Laurent M, Lajoie G, Bellec L (2025). Training neural networks from scratch in a videogame leads to brittle brain encoding. *bioRxiv*. [https://doi.org/10.1101/2025.11.28.691119](https://doi.org/10.1101/2025.11.28.691119) (*Super Mario Bros.* datasets)
> - Harel Y, Cyr A, Boyle J, et al. (2023). Open design of a reproducible videogame controller for MRI and MEG. *PLOS ONE*. [https://doi.org/10.1371/journal.pone.0290158](https://doi.org/10.1371/journal.pone.0290158) (game controller)

See also CNeuroMod's [citation and acknowledgement instructions](https://docs.cneuromod.ca/HOWTOCITE.html).

## 📥 Data download

### License and access


The CNeuroMod data used in the Algonauts 2027 Challenge are shared openly under a [Creative Commons CC0 license](https://creativecommons.org/public-domain/cc0/) by five CNeuroMod participants through the Canadian Open Neuroscience Platform (CONP), funded by Brain Canada and based at McGill University, Canada. Participants provided informed consent both to participate in the CNeuroMod study conducted at CIUSSS du Centre-Sud-de-l’île-de-Montréal and, separately, to share their data through the CONP. The CC0 license enables the Algonauts 2027 team to freely create and distribute derivative works, without restrictions, and the Algonauts 2027 challenge data is likewise distributed under a CC0 license. Third-party video game material remains subject to its original copyright. See the game READMEs and [CNeuroMod's licensing documentation](https://docs.cneuromod.ca/contents/license.html) for details. For information about ethics oversight and participant consent documentation, see [CNeuroMod's ethics documentation](https://docs.cneuromod.ca/contents/ethics.html).

By downloading and using the Algonauts Project 2027 challenge data, **you confirm that you are 18 or older**, and you understand that the content of certain challenge gameplay videos might be disturbing to some viewers.

1. Fill out the [data access form](https://docs.google.com/forms/d/e/1FAIpQLSetRtM00-cdlf_z0j2h44NewoeKhaDXNgZ1WZmFvmXC32bWTw/viewform).
2. You will receive a link to the repository with the full challenge data, and another link with a subset of the challenge data used in the Development Kit.
3. Follow the [Development Kit](TODO: Development Kit link) to explore the tutorial data.

### Install DataLad

To download the challenge data, you first need to install [`DataLad`](https://www.datalad.org/), a tool for versioning large data structures in a git repository available for Linux, macOS and Windows.

> [!CAUTION]
> **WINDOWS NOT SUPPORTED:** Dataset installation and download using DataLad are currently not supported on [Windows](https://handbook.datalad.org/en/latest/intro/windows.html). Please download the data using Linux or macOS.

### Install the dataset

Once you have `DataLad`, you can use it to install the Algonauts 2027 challenge repository using:

```shell
datalad install -r -s https://github.com/courtois-neuromod/algonauts_2027.competitors.git
```

### Download the challenge dataset

To download the data, first change directory to the challenge repository you just installed:

```shell
cd algonauts_2027.competitors
```

You can now download the challenge dataset using the `datalad get` command:

```shell
datalad get -r -J8 .
```

where:

- **`-r`:** recursive flag, to recursively download all subdatasets.
- **`-J8`:** how many parallel jobs to use for downloading the dataset (here it is 8).
- **`.`:** tells the `datalad get` command to act on the current directory and its contents.

You can also download parts of the challenge dataset by giving the corresponding path as input to `datalad get`. For example, you can download only the *Super Mario Bros.* fMRI responses of `sub-01` using:

```shell
datalad get mario/fmri/sub-01_task-mario_space-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels_timeseries.h5
```

or the fMRI responses of `sub-01` for all games using:

```shell
datalad get -r -J8 */fmri/sub-01*h5
```

### Update the challenge dataset with the data from the Generalization Phase

If you already installed and downloaded the data from the Development Phase, you can install the new data from the Generalization Phase, once it is released, without having to reinstall the entire dataset with:

```shell
datalad update --merge
```

and then download the new data with `datalad get`, as explained above.

## 🧠 The Algonauts 2027 dataset

The Courtois Project on Neural Modelling (CNeuroMod) recorded gameplay, controller actions and game events while five subjects played the four retro video games [*Super Mario Bros.*](mario/README.md) (NES), [*Super Mario Bros. 3*](mario3/README.md) (NES), [*Shinobi III: Return of the Ninja Master*](shinobi/README.md) (Sega Genesis) and [*Super Mario All-Stars*](mariostars/README.md) (SNES). Functional magnetic resonance imaging (fMRI) measured their brain responses while they played. In total, the dataset contains over 190 hours of fMRI responses, including the withheld fMRI responses for *Super Mario All-Stars*.

![Figure 2: Scale and coverage of the gameplay and fMRI data](images/algonauts_2027_dataset_overview.png)

**Figure 2 | Scale and coverage of the gameplay and fMRI data.** **(A)** Recorded gameplay hours for each game, together with the number of levels, level attempts, level completion rate, controller action types, and game event types. A level attempt starts when a subject begins a level with a full set of lives and can span several lives. The level completion rate is the percentage of attempts completed successfully. Controller action types are distinct buttons or directional inputs, while game event types are distinct annotation labels describing player events, visible objects, and game states. **(B)** Available fMRI hours for each subject and game, with totals across games shown for each subject. Grey cells indicate that a game was not recorded for a subject. **(C)** Button presses per minute of recorded gameplay and the total number of annotated game events for each game.

### Data overview

**Model training games.** We provide approximately 25 to 33 hours of gameplay per subject and corresponding fMRI responses across the three training games. In [*Super Mario Bros.*](mario/README.md) (SMB) and [*Super Mario Bros. 3*](mario3/README.md) (SMB3), subjects navigate levels by running, jumping and avoiding or defeating enemies. [*Shinobi III*](shinobi/README.md) combines platform navigation with ninja combat.

**In-distribution test game.** For ID testing, we use the visually enhanced remake of *Super Mario Bros.* from [*Super Mario All-Stars*](mariostars/README.md), a collection of four Mario game remakes. This remake preserves the original levels and their basic structure and actions, with redesigned graphics and updated sounds. We release gameplay data for all 22 recorded levels, comprising approximately 4 to 8 hours per subject, and keep the corresponding fMRI responses hidden.

**OOD games.** The Generalization Phase tests the encoding models' generalization to out-of-distribution (OOD) games. We provide approximately 2 hours of gameplay data per subject, with the same gameplay data modalities, and keep the corresponding fMRI responses hidden. Model performance on these games determines the final challenge ranking.

**Subjects.** Subject coverage differs across games. All five subjects have gameplay data for the three Mario games. Three of them (`sub-01`, `sub-02` and `sub-06`) also have data for *Shinobi III*. All have data for both the ID and OOD test games.

For each game, the number of level attempts shown below is the total across all subjects. An attempt starts when a subject begins a level with a full set of lives and ends when they clear the level or lose their last life. Each game has its own README with game-specific details, such as video size, frame rate and extra summary fields.

| | [*Super Mario Bros.*](mario/README.md) | [*Super Mario Bros. 3*](mario3/README.md) | [*Shinobi III*](shinobi/README.md) | [*Super Mario All-Stars*](mariostars/README.md) |
|---|---|---|---|---|
| Game and platform | *Super Mario Bros.*, NES | *Super Mario Bros. 3*, NES | *Shinobi III: Return of the Ninja Master*, Sega Genesis | *Super Mario All-Stars* (SMB remake), SNES |
| CNeuroMod subjects | 01, 02, 03, 05, 06 | 01, 02, 03, 05, 06 | 01, 02, 06 | 01, 02, 03, 05, 06 |
| Scanning sessions | 119 | 89 | 35 | 49 |
| fMRI runs | 463 | 332 | 153 | 178 |
| Levels | 22 | 80 | 3 | 22 (same as *Super Mario Bros.*) |
| Level attempts | 3,215 | 1,574 | 484 | 1,212 |
| Gameplay videos | 3,215 | 4,031 | 484 | 1,212 |
| One gameplay video (`.mp4`) is | one level attempt (three lives) | **one life** (1,574 level attempts) | one level attempt (one full health bar) | one level attempt (three lives) |
| Median gameplay video length | 80 s | 24 s | 162 s | 83 s |
| Hours of gameplay | 80.4 | 40.7 | 22.9 | 30.7 |
| Controller action labels | 6 | 6 | 7 (+ `Attack`, `Ninjutsu`; no `Run`) | 6 |
| Game event labels | 66 | 213 | 18 | 65 |
| Challenge role | Model training | Model training | Model training | ID test (fMRI withheld) |

Gameplay video counts, lengths and gameplay hours cover the gameplay videos that have a recording; 358 *Super Mario Bros. 3* and 114 *Shinobi III* gameplay videos have none (`Missing File` in the events tables). All games share the acquisition (TR = 1.49 s), the fMRI preprocessing (1,134 parcels) and the recording format (one `.mp4` file per gameplay video at about 60 frames per second, one events table per fMRI run).

#### Differences that matter when using the data

- **Gameplay video counts are not comparable across games.** In *Super Mario Bros. 3*, one gameplay video is one life; in the other games, it is one level attempt. Compare data amounts in hours.
- ***Super Mario Bros.* and *Super Mario All-Stars* share the same levels.** *Super Mario All-Stars* is a visually enhanced remake of *Super Mario Bros.* The remake updates the graphics and sound while preserving the original 22 levels, basic actions and game dynamics.
- **Vocabularies differ in size.** The Mario games share most labels, but 182 of the *Super Mario Bros. 3* labels occur in no other game. *Shinobi III* has its own action buttons (`Attack`, `Ninjutsu`).
- **Frame rates differ slightly.** *Super Mario Bros.* and *Shinobi III* videos and events are at 60 frames per second; *Super Mario All-Stars* and *Super Mario Bros. 3* are at the consoles' native rate, about 60.1 frames per second.

### Data description

The top-level `README.md` (this file) gives an overview of the challenge data. The repository contains one folder per game (`mario/`, `mario3/`, `shinobi/` and `mariostars/`), a shared `atlases/` folder, and the code of the [challenge baseline encoding model](#challenge-baseline-encoding-model) in `code/`. At the top level, `event_vocabulary.json` lists the controller actions and game events of all four games with their descriptions.

Each game uses the same folder layout, file names and file formats. Each game folder contains its own `README.md` and the gameplay data in `gamelogs/`. For the three model training games, `fmri/` contains the corresponding fMRI responses. For the ID test game, *Super Mario All-Stars*, `mariostars/fmri/` contains the submission template. We withhold the corresponding fMRI responses.

```text
algonauts_2027.competitors/
├── README.md
├── event_vocabulary.json                                  # controller actions and game events of all four games
├── code/
│   └── challenge_baseline_model/
├── mario/
│   ├── README.md                                          # game README
│   ├── gamelogs/
│   │   ├── task-mario_events.json                         # description of the columns and of every label
│   │   └── sub-01/ses-001/
│   │       ├── game_events/                               # one events table per fMRI run
│   │       │   └── sub-01_ses-001_task-mario_run-01_desc-annotated_events.tsv
│   │       └── game_replays/                              # three files per gameplay video
│   │           ├── sub-01_ses-001_task-mario_run-01_level-w1l1_rep-000_recording.mp4
│   │           ├── sub-01_ses-001_task-mario_run-01_level-w1l1_rep-000_summary.json
│   │           └── sub-01_ses-001_task-mario_run-01_level-w1l1_rep-000_lowlevel.npy
│   └── fmri/                                              # parcellated BOLD, one file per subject
│       └── sub-01_task-mario_space-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels_timeseries.h5
├── mario3/                                                # same data layout as mario/
├── shinobi/                                               # same data layout as mario/
├── mariostars/                                            # gamelogs/ and fmri/ (submission template only; fMRI hidden, ID test)
└── atlases/                                               # template and per-subject grey-matter-masked atlases, parcel table
```

#### Gameplay data

The gameplay data of the Algonauts 2027 challenge consist of gameplay videos (`.mp4`) that contain audio, and of events tables (`.tsv` ) that list the timestamped controller actions and game events. Each gameplay video also has a summary of game-wise metrics (`.json`), and a series of frame-wise low-level features (`.npy`). The data are organized by subject, scanning session, and fMRI run. An fMRI run is a continuous scan that includes several gameplay videos. For each run, a single events table lists when each gameplay video starts and when controller actions and game events occur.

##### Gameplay videos (`game_replays/*_recording.mp4`)

Each gameplay video is an `.mp4` file containing both video and audio. In *Super Mario Bros.*, *Super Mario All-Stars*, and *Shinobi III*, each gameplay video covers one level attempt, from the start of the level until the subject clears it or runs out of lives. In *Super Mario Bros. 3*, each life is saved as a separate video. For example, if a subject loses their first life and clears the level on their second, the two videos belong to the same attempt. See the game-specific documentation for further information.

The video shows the game screen as the subject saw it. The frame size depends on the game. *Super Mario Bros.* and *Shinobi III* videos are at 60 frames per second; *Super Mario All-Stars* and *Super Mario Bros. 3* videos are at the consoles' native rate, about 60.1 frames per second. The audio is the game sound as the subject heard it, in stereo at 44.1 kHz.

The `.mp4` files are found at `../<game>/gamelogs/sub-<subject>/ses-<session>/game_replays/`, and have the naming convention `sub-<subject>_ses-<session>_task-<game>_run-<run>_level-<level>_rep-<repetition>_recording.mp4`, where:

- **`subject`:** Number indicating the subject (`01`, `02`, `03`, `05` or `06`).
- **`session`:** Number indicating the scanning session. A scanning session is one visit to the MRI scanner and contains several fMRI runs, separated by short breaks.
- **`game`:** String indicating the game (`mario` for *Super Mario Bros.*, `mario3` for *Super Mario Bros. 3*, `shinobi` for *Shinobi III*, `mariostars` for *Super Mario All-Stars*).
- **`run`:** Number indicating the fMRI run within the session.
- **`level`:** String indicating the game level, such as `w1l1` for World 1, Level 1 in the Mario games, or `1` in *Shinobi III*.
- **`repetition`:** Number counting the gameplay videos of this level within the session, across fMRI runs, starting from `000`. Each gameplay video is new gameplay, not a repeat of the same stimulus.

The file name without `.mp4` is the gameplay video's **recording ID** (e.g., `sub-01_ses-001_task-mario_run-01_level-w1l1_rep-000_recording`). It identifies the gameplay video in the events table and in your submission. (TODO: fix for accuracy)


> [!CAUTION]
> **MISSING GAMEPLAY VIDEOS:** In *Super Mario Bros. 3* and *Shinobi III*, some gameplay videos were lost during data collection. For these intervals, the fMRI responses are available, but there is no video, no summary and no game event annotation. The game READMEs list the missing gameplay videos for each game (TODO: fix for accuracy, the game readmes don't include missing level list at the moment):
>
> - [*Super Mario Bros. 3*](mario3/README.md)
> - [*Shinobi III: Return of the Ninja Master*](shinobi/README.md)

##### Events tables (`game_events/*_desc-annotated_events.tsv`)

One `.tsv` events table covers an entire fMRI run, which contains several level attempts. The table lists when each gameplay video starts and when controller actions and game events occur, with all times measured from the beginning of the fMRI run. 

The `.tsv` files are found at `../<game>/gamelogs/sub-<subject>/ses-<session>/game_events/`, and have the naming convention `sub-<subject>_ses-<session>_task-<game>_run-<run>_desc-annotated_events.tsv`, where:

- **`subject`:** Number indicating the subject (`01`, `02`, `03`, `05` or `06`).
- **`session`:** Number indicating the scanning session. A scanning session is one visit to the MRI scanner and contains several fMRI runs, separated by short breaks.
- **`game`:** String indicating the game (`mario` for *Super Mario Bros.*, `mario3` for *Super Mario Bros. 3*, `shinobi` for *Shinobi III*, `mariostars` for *Super Mario All-Stars*).
- **`run`:** Number indicating the fMRI run within the session.

Each **row** of the `.tsv` file indicates a timed occurence within the run that matches one of three types:

- **`Repetition` rows** mark level gameplay videos within the run. Each gameplay video has one `Repetition` row, which gives its start time (`onset`) within the fMRI run, its duration (`duration`) and the path to its video file (`stim_file`). A gameplay with a video that was lost keeps its `Repetition` row to mark its onset, with `Missing File` replacing the video file path under `stim_file`, and no additional events (e.g., controller actions) listed under it (see the note on missing gameplay videos above).
- **Controller actions** indicates the subject's button presses and holds, including directional inputs. Their labels begin with `Action/`, for example `Action/Jump`, and their duration gives the time the button was held for.
- **Game events** indicate events that happened during play, such as `ItemCollected/Coin`, `EnemyDefeated/Stomp/Goomba`, `PlayerDamaged`, or `LevelCompleted`. Some game events are instantaneous; others describe sustained states. In *Super Mario Bros. 3*, where each life is saved as a separate gameplay video, `LevelStarted` marks the start of the level attempt and `LevelRestarted` marks the start of the next life.

The table is sorted by `onset`. Each `Repetition` row is followed by the controller actions and game events from its gameplay, up to the next `Repetition` row. Every row other than a `Repetition` row belongs to the gameplay whose time window (`onset` to `onset + duration`) contains it.

The **columns** of the `.tsv` files are listed below. Empty cells mean "not applicable".

| Column | Content |
|---|---|
| `trial_type` | The label of the event (see the event labels below), or `Repetition` for a level gameplay. |
| `onset` | Start of the event, in seconds from the start of the fMRI run. Time point `i` of the fMRI array (from 0) covers `i × 1.49` to `(i + 1) × 1.49` seconds. |
| `duration` | Duration in seconds; 0 for an event that marks a moment. On a `Repetition` row, the length of the gameplay video. |
| `onset_in_video` | Start of the event in its gameplay video, in seconds from the video's first frame. |
| `frame_start`, `frame_stop` | First and last video frame of the event, counted from the start of its gameplay video, so frame `k` of the video has `frame_start` = `k`. |
| `button` | For an `Action/*` event, the controller button that was pressed, such as `A`. |
| `stim_file` | Path of the gameplay video, populated on a `Repetition` row only, relative to the game's `gamelogs/` folder, or `Missing File` if the video was lost. |

The fMRI run has one continuous timeline, while each gameplay video starts at zero. Each event therefore has two timestamps, both in seconds. `onset` tells you how far into the fMRI run the event begins, and `onset_in_video` tells you how far into the corresponding gameplay video it begins. Each gameplay video has a `Repetition` row in the events table that links the two timelines. Its `onset` gives the video's start time within the fMRI run, and its `duration` gives the video's length. `stim_file` gives the path to the `.mp4` file containing the video and audio, and frame numbers are counted from the start of that video.

###### Event labels

Across the four games, there are 258 distinct game event labels excluding controller actions and rows labeled `Repetition`. Two files describe these events:

- **`event_vocabulary.json`**, at the root of the repository, lists the controller actions and game events of all four games with their descriptions. The challenge baseline model uses it to build controller action and game event features that are shared across games.
- **`task-<game>_events.json`**, at the root of each game's `gamelogs/` folder (`<game>/gamelogs/task-<game>_events.json`), describes the columns, event labels, and controller buttons of that game. Its `button` entry lists which controller button produces each controller action, for example `A` → `Action/Jump` in *Super Mario Bros.* and `B` → `Action/Jump` in *Super Mario All-Stars*. Each game also documents its labels in its own README.

**Categories.** Labels are hierarchical, and the part before the first `/` is the family. Some families are filled with the name of an object, e.g. `EnemyOnScreen/Goomba`.

| Category | Labels | What it marks | Games |
|---|---|---|---|
| Container | `Repetition` | One row per gameplay, with the path to its video; every other event fits inside a `Repetition` | all |
| Screens | `Screen/*` | What the screen shows; exactly one is active at any frame (`Gameplay`, `LevelIntro`, `Death`, `LevelEnd`, `Transition`, `GameOver`) | all |
| Actions | `Action/*` | Button presses and holds, named by their function in the game | all |
| Level progress | `LevelStarted`, `LevelRestarted`, `LevelCompleted`, `LevelExited/*` | Start, restart after a death, completion, exit through a warp | all |
| Player outcomes | `PlayerDamaged`, `PlayerDied/*`, `LifeGained`, `HealthGained` | Hits, deaths by cause (`Enemy`, `Fall`, `Timeout`), extra lives, health | all |
| Player states | `PlayerState/*` | The form or power-up of the player (`Small`, `Super`, `Fire`, `Star`, the *Super Mario Bros. 3* suits) and the recovery after a hit | all |
| Enemies | `EnemyOnScreen/*`, `EnemyDefeated/*` | An enemy type is visible; an enemy is defeated (by `Stomp`, `Projectile` or `Shell` in the Mario games) | all (`EnemyOnScreen` only in the Mario games) |
| Projectiles | `ProjectileOnScreen/*`, `ProjectileAppeared/*` | Projectiles visible (*Super Mario Bros. 3*) or thrown (*Shinobi III*) | *Super Mario Bros. 3*, *Shinobi III* |
| Items and blocks | `ItemOnScreen/*`, `ItemCollected/*`, `BlockSmashed`, `GoalCardCollected/*` | Items visible or picked up, bricks smashed | all (only `ItemCollected` in *Shinobi III*) |
| Level landmarks and timers | `FlagpoleVisible`, `CastleVisible`, `GoalCardVisible`, `PipeEntered`, `TimerWarningStarted`, `PSwitchStarted`, `PSwitchExpired`, `AutoScrollStarted`, `ShellStartedMoving`, `WeaponPowerupStarted/*` | Game-specific moments of a level | game-specific |

**How to read the labels.**

- An **instantaneous** (point) event marks a moment and has a duration of 0 (a coin, a death). A **sustained** (duration) event lasts from its onset for its duration (button holds, screens, player states, objects on screen).
- `Repetition` rows are containers. There is one per gameplay video, and every other event fits inside a `Repetition`.
- `Screen/*` rows say what the screen shows. They follow each other without gap or overlap from the first to the last frame of a gameplay video, so exactly one is active at any time. `Screen/Gameplay` is the time during which the player controls the character.
- `Action/*` rows are button presses and holds, from press to release, named by what the button does in the game. A brief press can have a duration of 0.

Each game's README lists all its labels with their counts and meanings.

##### Gameplay video summaries (`game_replays/*_summary.json`)

Each summary file contains level-wise data for one gameplay video (e.g., level, play outcome). The fields listed here are common to the four games; each game adds its own (such as score or lives lost), listed in its README. 

The `.json` files are found next to the gameplay videos, and have the naming convention `sub-<subject>_ses-<session>_task-<game>_run-<run>_level-<level>_rep-<repetition>_summary.json`, with the same naming parts as the `.mp4` files. 

| Field | Meaning |
|---|---|
| `Subject`, `Session`, `Run` | Labels of the subject, scanning session and fMRI run, e.g., `sub-01`, `ses-002`, `run-01`. |
| `Level` | The level played, as in the file name. |
| `MP4File` | Path of the gameplay video; the same value as `stim_file` on its `Repetition` row. |
| `IndexInRun` | Position of the gameplay video among logged videos in its fMRI run, from 0 (including missing files). |
| `IndexGlobal`, `IndexLevel` | Position among all gameplay videos of the subject, and among those of this level, in the order they were played, from 0. |
| `Phase` | Data collection phase (`discovery`, `practice`, or `null` when the game has no phases; see below). |
| `Outcome` | How play ended in this video, as `cleared` (level completed), `failed/killed` (killed by an enemy), `failed/fall` (fell into a pit), `failed/timeout` (time ran out), `incomplete/warp` (left through a warp zone), `incomplete/interrupted` (the video stopped before the end). |
| `Duration`, `FrameCount` | Length of the gameplay video, in seconds and in video frames. |


###### Protocol and level sequence

The sequence of the levels played differed across phases and games. Each gameplay's phase is stored as `Phase` in its summary. In *Super Mario Bros.* and *Super Mario Bros. 3*, subjects progressed from one level and world to the next during the discovery phase. During the practice phase, they replayed levels they had already encountered.

- ***Super Mario Bros.*** had a `discovery` phase, in which the levels were played in the game's order and each level was retried until it was cleared before moving to the next one, followed by a `practice` phase, in which the levels were presented randomly (871 / 2,344 gameplay videos).
- ***Super Mario All-Stars*** had a `practice` phase only, in which an enhanced version of the 22 *Super Mario Bros.* levels were presented randomly.
- ***Super Mario Bros. 3*** also had a `discovery` phase, but subjects moved on to the next level after each level attempt (three lives), whether or not they cleared it. It was followed by a `practice` phase (786 / 3,245 gameplay videos) of randomly presented levels.
- ***Shinobi III*** had a self-paced training phase outside the scanner. In the scanner, the three levels were played in a fixed order, in a loop (levels 1, 4, 5); its `Phase` field is `null`.

The games were recorded in the order *Shinobi III*, *Super Mario Bros.*, *Super Mario All-Stars*, *Super Mario Bros. 3*.

##### Low-level features (`game_replays/*_lowlevel.npy`)

Each low-level feature file contains three features computed on the gameplay video:
- `luminance`, an averaging of each video frame's grayscale pixel value,
- `optical_flow`, the magnitude of apparent motion between consecutive video frames estimated with the Farneback method using *OpenCV*,
- `audio_envelope`, an RMS-based audio envelope to estimate loudness at the video frame rate

The three features are stored together in a `.npy` file as a dictionary:

```python
import numpy as np

features = np.load(path, allow_pickle=True).item()
features["luminance"]        # mean brightness of the frame
features["optical_flow"]     # amount of motion between this frame and the previous one
features["audio_envelope"]   # loudness of the audio during the frame
```

The `.npy` files are found next to the gameplay videos, and have the naming convention `sub-<subject>_ses-<session>_task-<game>_run-<run>_level-<level>_rep-<repetition>_lowlevel.npy`, with the same naming parts as the `.mp4` files.

#### fMRI

The Algonauts 2027 challenge uses fMRI data from five [CNeuroMod](https://www.cneuromod.ca/) subjects (`sub-01`, `sub-02`, `sub-03`, `sub-05` and `sub-06`). For each subject, the data include fMRI responses for the model training games, brain atlases, and the number of fMRI samples for the withheld fMRI responses of the ID test game.

##### fMRI responses (`fmri/*_timeseries.h5`)

The fMRI responses are found at `../<game>/fmri/`. They consist of whole-brain fMRI responses recorded while the subjects played the three model training games. The fMRI data were acquired on a Siemens Prisma Fit 3T scanner with a repetition time (TR) of 1.49 s, an echo time (TE) of 37 ms, a flip angle of 52° and a multiband factor of 4. The [CNeuroMod time series extraction pipeline](https://docs.cneuromod.ca/contents/timeseries.html#code) uses fMRI BOLD signal preprocessed with fMRIPrep in MNI152NLin2009cAsym space, a Montreal Neurological Institute (MNI) spatial template ([Brett et al., 2002](https://doi.org/10.1038/nrn756)), and consists of several steps. Denoising includes a cosine high-pass filter and regression of 24 motion parameters, the mean white matter and cerebrospinal fluid signals, and the global signal. The voxel signals are smoothed with a 5 mm full width at half maximum (FWHM) kernel. Within each run, each voxel's time series is then *z*-scored before the voxel-signals are averaged within each of the 1,134 brain parcels (see [Brain atlases](#brain-atlases-atlases)). The resulting parcel time series have a mean of approximately zero within each run, but their standard deviations can differ from one.

The fMRI responses are saved in `.h5` files, one file per subject and model training game, with the naming convention `sub-<subject>_task-<game>_space-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels_timeseries.h5`, where:

- **`subject`:** Number indicating the subject (`01`, `02`, `03`, `05` or `06`).
- **`game`:** String indicating the model training game (`mario`, `mario3` or `shinobi`).

Each `.h5` file consists of multiple timeseries, one per fMRI run, where every timeseries is a 2D `float32` array of shape `(N samples, 1,134 parcels)`. The fMRI responses were collected with a repetition time (TR) of 1.49 seconds, meaning that one fMRI sample was recorded every 1.49 seconds. The number of samples varies from run to run, depending on the run's duration. The datasets have the naming convention `ses-<session>_run-<run>`, where:

- **`session`:** Number indicating the scanning session.
- **`run`:** Number indicating the fMRI run within the session.

Each dataset matches the events table of the same session and run one to one, and covers the whole fMRI run, including the pauses between gameplay videos. For example, the dataset `ses-001_run-01` corresponds to `sub-01_ses-001_task-mario_run-01_desc-annotated_events.tsv`:

```python
import h5py

path = (
    "mario/fmri/sub-01_task-mario_space-MNI152NLin2009cAsym_"
    "atlas-cneuromod2026_desc-1134Parcels_timeseries.h5"
)
with h5py.File(path, "r") as fmri:
    responses = fmri["ses-001_run-01"][:]

print(responses.shape)  # (number of samples in the fMRI run, 1134)
```

> [!CAUTION]
> **MISSING fMRI DATA:** 

A few gameplays were acquired at the end of runs that reached the maximum duration allowed by the fMRI sequence (894s, i.e. 600 BOLD samples acquired every 1.49s), meaning that the tail end of those gameplays does not have corresponding BOLD data (the play finished after the scanner offset). These levels, and the number of BOLD samples missing to achieve full game coverage, are listed in the table below.

| Game | Subject | Session | Run | Level | Repetition | Missing BOLD samples |
|---|---|---|---|---|---|---|
| shinobi | sub-02 | ses-013 | run-02 | level-1 | rep-002 | 2 |
| mario | sub-05 | ses-011 | run-04 | level-w8l2 | rep-001 | 44 |
| mario3 | sub-01 | ses-016 | run-03 | level-w6l5 | rep-002 | 32 |
| mario3 | sub-01 | ses-017 | run-02 | level-w6l5 | rep-002 | 24 |
| mario3 | sub-02 | ses-019 | run-01 | level-w6l5 | rep-002 | 10 |
| mario3 | sub-05 | ses-002 | run-05 | level-w6l5 | rep-001 | 2 |
| mariostars | sub-05 | ses-003 | run-07 | level-w8l2 | rep-002 | 5 |



##### Brain atlases (`atlases/`)

The [CNeuroMod 2026 atlas](https://docs.cneuromod.ca/contents/timeseries.html#file-details) was used to assign brain voxels to parcels in the fMRI timeseries. This atlas combines 996 cortical parcels from Schaefer2018 (1000 parcels, 7 networks; [Schaefer et al., 2018](https://doi.org/10.1093/cercor/bhx179)), 50 subcortical parcels from Tian S3 ([Tian et al., 2020](https://doi.org/10.1038/s41593-020-00711-6)), and 88 cerebellar parcels from Nettekoven Asym 128 ([Nettekoven et al., 2024](https://doi.org/10.5281/zenodo.12976154)), providing full grey matter coverage at a high spatial resolution. Timeseries were extracted using a version of the atlas masked by a subject-specific grey matter mask to exclude low-signal voxels from parcel averaging. 

The brain atlases are found under `../atlases/`. The folder contains:

- **`tpl-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels_dseg.nii.gz`:** The CNeuroMod 2026 atlas in MNI152NLin2009cAsym space, a 3D array of shape `(193 voxels, 229 voxels, 193 voxels)` with 1 mm voxels.
- **`sub-<subject>_space-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels_dseg.nii.gz`:** The grey-matter-masked atlas used for each subject. Each atlas file is a 3D array of shape `(97 voxels, 115 voxels, 97 voxels)` with 2 mm voxels, where each voxel inside a parcel is assigned that parcel's label value; zeros represent voxels outside the parcels.
- **`tpl-MNI152NLin2009cAsym_atlas-cneuromod2026_desc-1134Parcels.tsv`:** A parcel table that maps label values to brain region names.

To identify the brain region represented by a given column (i.e., parcel), you can look up the corresponding row in the parcel table. Subject-specific atlases can be used to project a subject's parcel-wise data (e.g., fMRI responses, Pearson's *r* scores) back into a 3D brain volume for plotting.

##### fMRI sample numbers for the ID test game (`mariostars/fmri/submission_template.tsv`)

The submission template is found at `../mariostars/fmri/submission_template.tsv`, and indicates the number of fMRI samples for each gameplay video of *Super Mario All-Stars* for each subject. These fMRI responses are withheld to test model accuracy throughout the Development Phase, but the number of samples per gameplay video is disclosed. Each **row** of the template is one gameplay video, and its **columns** consist of:

- **`recording_id`:** Recording ID of the gameplay video (its file name without `.mp4`).
- **`subject`:** The subject, e.g., `sub-01`.
- **`game`:** The game, `mariostars`.
- **`n_rows`:** Number of fMRI samples to predict for this gameplay video.

For each of the five test subjects, you will submit predicted fMRI responses for the *Super Mario All-Stars* gameplay data during the Development Phase and for the OOD gameplay data during the Generalization Phase. The time points are spaced 1.49 seconds apart. At each time point, you will predict one fMRI response value for each of the 1,134 brain parcels. For example, if the template lists 52 time points for a gameplay video, your predictions for that video will have 52 rows in chronological order and 1,134 columns, one per parcel.

The challenge submission section of the [Development Kit](TODO: Development Kit link) shows how to use the submission template and how to format your predictions before uploading them to Codabench. See [Evaluation and submission](https://algonautsproject.com/2027/challenge.html#evaluation) for the scoring procedure.

## 💻 Code

### Data acquisition and preprocessing

Data were acquired using the PsychoPy library (https://www.psychopy.org/). The [CNeuroMod time series extraction pipeline](https://docs.cneuromod.ca/contents/timeseries.html#code) was used to extract timeseries from fMRI signal preprocessed with the fMRIprep pipeline (versions `20.2.3` for shinobi, `20.2.5` for mario, and `20.2.6` for mariostars and mario3; https://doi.org/10.1038/s41592-018-0235-4). Game annotations and game replays were produced with the CNeuroMod [videogames_utils](https://github.com/courtois-neuromod/videogames_utils) library.

All [CNeuroMod](https://www.cneuromod.ca/) data acquisition and data preprocessing scripts are available on the CNeuroMod GitHub (https://github.com/courtois-neuromod)

### Challenge baseline encoding model

The [`code/challenge_baseline_model`](code/challenge_baseline_model/) folder contains the code used to build the challenge baseline encoding model, divided into the following subfolders:

- **[`01_stimulus_feature_extraction/`](code/challenge_baseline_model/01_stimulus_feature_extraction/):** extract the gameplay features used to train the encoding models.
- **[`02_encoding_model_training/`](code/challenge_baseline_model/02_encoding_model_training/):** train the encoding models, and save their weights.
- **[`03_encoding_model_testing/`](code/challenge_baseline_model/03_encoding_model_testing/):** test the encoding models.