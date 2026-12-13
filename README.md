# The Algonauts Project 2027 Challenge

![The Algonauts Project 2027 Challenge: How the Human Brain Makes Sense of Video Games](images/algonauts2027_banner_no_label.png)

This GitHub repository contains data and code for the Algonauts Project 2027 challenge. For general inquiries about the Algonauts Project, please contact [algonauts.mit@gmail.com](mailto:algonauts.mit@gmail.com). For specific questions about the Algonauts Project 2027 challenge, please use the [Codabench Forum](https://www.codabench.org/forums/18296/).

**For a detailed description of the Algonauts 2027 dataset, see [DATASET.md](DATASET.md).**

## Table of contents

- [Overview](#-overview)
- [The Algonauts 2027 dataset](#-the-algonauts-2027-dataset)
- [Data download](#-data-download)
- [Code](#-code)
- [Citations](#citations)

## 🔍 Overview

### The Algonauts Project

The [Algonauts Project](https://algonautsproject.com/), first launched in 2019, is on a mission to bring biological and machine intelligence researchers together on a common platform to exchange ideas and pioneer the intelligence frontier. Inspired by the astronauts' exploration of space, "algonauts" explore human and artificial intelligence with state-of-the-art algorithmic tools, thus advancing both fields.

### The 2027 challenge

Understanding how the human brain works is one of the key challenges that science and society face. The goal of the Algonauts Project is to provide a platform for researchers in biological and artificial intelligence to cooperate and compete in developing encoding models that predict brain responses to perception and action. By comparing these predicted responses with those measured from the human brain, the challenge provides an open and quantitative way to assess progress in explaining human brain activity.

Earlier Algonauts challenges asked how well encoding models could predict brain responses during passive perception. The 2027 challenge takes the next step from passive perception to active interaction. During gameplay, perception and action form a closed loop: what players see and hear guides their decisions and actions, and those actions shape what they see and hear next.

Challenge participants train encoding models that predict human functional magnetic resonance imaging (fMRI) responses during gameplay and that generalize across games. In collaboration with the [Courtois Project on Neural Modelling (CNeuroMod)](https://www.cneuromod.ca/), we provide the following resources:

- Gameplay data from three model training games: [*Super Mario Bros.*](mario/), [*Super Mario Bros. 3*](mario3/), and [*Shinobi III: Return of the Ninja Master*](shinobi/). The gameplay data include video, audio, controller actions, and game event annotations.
- fMRI responses recorded while subjects played the three model training games. The encoding models use the gameplay data to predict these fMRI responses across 1,134 brain parcels that cover the entire grey matter, including in the cerebellum.
- A [Development Kit](https://colab.research.google.com/drive/1oy6OKt_wQkg9pf4-oJ20FICP-OjpMHde?usp=sharing) and video tutorial showing how to explore the data, train the challenge baseline encoding model, and prepare a submission.

Open to all, this challenge provides transparent, directly comparable results through public leaderboards. For more details on the challenge, you can visit the [website](https://algonautsproject.com/2027/), read the [paper](https://arxiv.org/abs/2612.12155), or watch [this video](https://youtu.be/PQc-sn6AQFA).

![Figure 1: Overview of the Algonauts Project 2027 challenge](images/algonauts_2027_challenge_overview.png)

**Figure 1 | Overview of the Algonauts Project 2027 challenge.** **(A-B)** Challenge participants receive gameplay data in the form of video, audio, controller actions, and game events from four challenge games: *Super Mario Bros.* (SMB), *Super Mario Bros. 3* (SMB3), *Shinobi III: Return of the Ninja Master*, and *Super Mario All-Stars*. **(C)** This data serves as input to encoding models that predict fMRI responses across 1,134 brain parcels. **(D)** During the challenge Development Phase, models are trained on released fMRI data from SMB, SMB3, and Shinobi III, and tested on all recorded levels from *Super Mario All-Stars* for in-distribution (ID) generalization. The brain maps show the prediction accuracy of the challenge baseline model on the ID test data, measured as Pearson's *r* for each brain parcel and averaged across the five test subjects. **(E)** During the Generalization Phase, models are tested on out-of-distribution (OOD) games for OOD generalization, with performance determining the final challenge ranking. **(D,E)** All gameplay data are released for both ID and OOD test sets, while the corresponding fMRI responses remain hidden. **(F)** During the Post-Challenge Phase, both ID and OOD testing continue as public benchmarks.

### Challenge phases

We host the challenge on [Codabench](https://www.codabench.org/competitions/18608/). The challenge has two competition phases. During the Development Phase, challenge participants train their encoding models and test them in-distribution (ID). During the Generalization Phase, the encoding models are tested out-of-distribution (OOD), and the resulting scores determine the final challenge ranking. Both ID and OOD generalization tests will remain available after the challenge is over in the Post-Challenge Phase.

| Phase | Dates | Test data (fMRI withheld) | Submissions per team |
|---|---|---|---|
| Development Phase | Dec 14, 2026 – Jun 13, 2027 | ID game (*Super Mario All-Stars*) | Unlimited |
| Generalization Phase | Jun 14 – Jun 20, 2027 | OOD games (hidden) | Up to 10 |
| Post-Challenge Phase | Jun 21, 2027 – Indefinite | ID and OOD games, separate leaderboards | Unlimited |

#### Development Phase (6 months)

**Model training.** The three model training games are [*Super Mario Bros.*](mario/), [*Super Mario Bros. 3*](mario3/), and [*Shinobi III: Return of the Ninja Master*](shinobi/). We provide approximately 25 to 33 hours of gameplay data per subject. We also release the corresponding fMRI responses for model training.

**ID testing.** ID testing is based on the version of *Super Mario Bros.* included in [*Super Mario All-Stars*](mariostars/), a collection of four Mario remakes. The remake updates the graphics and sounds while preserving the original game's levels and basic actions. We release approximately 4 to 8 hours of gameplay data per subject across all 22 recorded levels. The corresponding fMRI responses remain hidden. Challenge participants [submit predicted fMRI responses](https://algonautsproject.com/2027/challenge.html#submission) for the ID game through Codabench, where they are scored against the hidden responses (see [Evaluation and submission](https://algonautsproject.com/2027/challenge.html#evaluation)). Participants can use the ID scores to compare model variants during this phase.

#### Generalization Phase (1 week)

**OOD testing.** At the start of this phase, we will reveal the [OOD games](https://algonautsproject.com/2027/data.html#ood-games) and release approximately 2 hours of gameplay data per test subject. We provide the same gameplay data modalities as during the Development Phase and keep the corresponding fMRI responses hidden. Note that the OOD games may introduce new controller actions and game events, so models should not rely on a fixed set of action or event labels. The updated lists of controller actions and game events will be released together with the OOD gameplay data. To limit game-specific preparation, we will withhold the game identities until this phase begins. Challenge participants submit predicted fMRI responses for the OOD games through Codabench, where they are scored against the hidden responses. The resulting OOD generalization scores will determine the final challenge ranking.

#### Post-Challenge Phase (indefinite)

Following the competition phases, the ID and OOD generalization tests will remain open as public benchmarks. Challenge participants will be able to submit predictions for the same ID and OOD test gameplay data to compare future encoding models with submissions from the official challenge. The corresponding fMRI responses will remain hidden.

### Important dates

| Event | Date |
|---|---|
| Development Phase | Dec 14, 2026 – Jun 13, 2027 |
| Generalization Phase | Jun 14 – Jun 20, 2027 |
| Report and code deadline | Jun 30, 2027 |
| Results announced | Jul 7, 2027 |
| [CCN 2027](https://2027.ccneuro.org/), Edinburgh | Jul 26–29, 2027 |

Submission deadlines are at 23:59 Anywhere on Earth (AoE, UTC−12) on the dates listed. This also applies to the report and code deadline.

The challenge concludes with a session at the 2027 Cognitive Computational Neuroscience (CCN) conference in Edinburgh, featuring an overview of the challenge results, presentations by the invited teams, and discussion. The session date, time, and room will be announced.

### Prizes

The Algonauts challenge 2027 Prizes are sponsored by [Karavela](https://karavela.ai/en):

- €7,500 (1st place)
- €4,500 (2nd place)
- €3,000 (3rd place)

Each of the top three teams will also receive €1,500 travel reimbursement from the [Hessian Center for Artificial Intelligence (hessian.AI)](https://hessian.ai/) to present at CCN 2027.

### Challenge Development Kit

The [Development Kit](https://colab.research.google.com/drive/1oy6OKt_wQkg9pf4-oJ20FICP-OjpMHde?usp=sharing) is an interactive Python notebook that runs on Google Colab or locally as a Jupyter Notebook, and includes the following sections:

1. **Setup:** Install the required libraries and access the tutorial data.
2. **Data familiarization:** Explore the gameplay videos, controller actions, and game events alongside the corresponding fMRI responses.
3. **Feature extraction:** Convert gameplay video, audio, controller actions, and game event annotations into model features.
4. **Encoding model training:** Train the challenge baseline model to predict fMRI responses from gameplay features, then compare its predictions with the measured responses.
5. **Challenge submission:** Prepare and format your predicted fMRI responses before submitting them through Codabench.

### Challenge rules

1. Challenge participants can use any encoding model derived from any source and may use [external training data](https://algonautsproject.com/2027/data.html#external-data). However, training encoding models on any neural responses corresponding to the ID or OOD test gameplay data is prohibited.
2. Each team can make an unlimited number of submissions during the Development Phase and a maximum of ten submissions during the Generalization Phase. Each team can only compete using one account. **Violation of either rule 1 or rule 2 will result in disqualification from the challenge.**
3. To promote open science, challenge participants who wish to be considered for the final ranking must publish a short report (approximately 4–8 pages) describing their encoding model and methodology on a preprint server (e.g., *arXiv* or *bioRxiv*). Participants must send the preprint link to the organizers by [filling out this form](https://docs.google.com/forms/d/e/1FAIpQLSdZY-8LlFRP8UwApTOud4abFKHYZJWoLZtYmwor3snr8cguFA/viewform) by June 30, 2027.
4. The three highest-ranked teams must make their code openly available (e.g., on GitHub) and submit the code repository link to the organizers using [the same form](https://docs.google.com/forms/d/e/1FAIpQLSdZY-8LlFRP8UwApTOud4abFKHYZJWoLZtYmwor3snr8cguFA/viewform) by June 30, 2027. In the spirit of open science, all teams are encouraged to make their code openly available.

### Challenge resources

- [Website](https://algonautsproject.com/2027/)
- [Challenge Paper](https://arxiv.org/abs/2612.12155)
- [Challenge overview video](https://youtu.be/PQc-sn6AQFA)
- [Challenge Data](https://algonautsproject.com/2027/data.html)
- [Data access form](https://docs.google.com/forms/d/e/1FAIpQLSetRtM00-cdlf_z0j2h44NewoeKhaDXNgZ1WZmFvmXC32bWTw/viewform)
- [Development Kit](https://colab.research.google.com/drive/1oy6OKt_wQkg9pf4-oJ20FICP-OjpMHde?usp=sharing)
- [Development Kit tutorial video](https://youtu.be/MfnjPVeFlUQ)
- [Codabench](https://www.codabench.org/competitions/18608/)
- [Codabench submission walkthrough](https://youtu.be/MbkGq4xVBY4)
- [CNeuroMod](https://www.cneuromod.ca/)


## 🧠 The Algonauts 2027 dataset

The Courtois Project on Neural Modelling (CNeuroMod) recorded gameplay, controller actions, and game events while five subjects played the four retro video games [*Super Mario Bros.*](mario/) (NES), [*Super Mario Bros. 3*](mario3/) (NES), [*Shinobi III: Return of the Ninja Master*](shinobi/) (Sega Genesis), and [*Super Mario All-Stars*](mariostars/) (SNES). Functional magnetic resonance imaging (fMRI) measured their brain responses while they played. In total, the dataset contains over 190 hours of fMRI responses, including the withheld fMRI responses for *Super Mario All-Stars*.

### Data overview

**Model training games.** Across all recorded levels of the three model training games, we provide approximately 25 to 33 hours of gameplay per subject and corresponding fMRI responses. In [*Super Mario Bros.*](mario/) (SMB) and [*Super Mario Bros. 3*](mario3/) (SMB3), subjects navigate platform levels by running, jumping, and avoiding or defeating enemies. [*Shinobi III*](shinobi/) combines platform navigation with ninja combat.

**In-distribution test game.** For ID testing, we use the version of *Super Mario Bros.* included in [*Super Mario All-Stars*](mariostars/), a collection of four Mario remakes. The remake updates the graphics and sounds while preserving the original game's levels and basic actions. We release gameplay data for all 22 recorded levels, comprising approximately 4 to 8 hours per subject, and keep the corresponding fMRI responses hidden.

**OOD games.** The Generalization Phase tests the encoding models' generalization to out-of-distribution (OOD) games. We will provide approximately 2 hours of gameplay data per subject, with the same gameplay data modalities, and keep the corresponding fMRI responses hidden. Model performance on these games determines the final challenge ranking.

> [!IMPORTANT]
> **Important note.** The OOD games are entirely new games, distinct from the model training games and the ID test game. Their gameplay data may therefore contain controller actions and game events that do not occur in the released games, and the set of action and event labels may grow or change. Encoding models should not assume that the same actions and events occur across all games. The updated lists of controller actions and game events will be released together with the OOD gameplay data.

**Subjects.** Subject coverage differs across games. All five subjects have gameplay data for the three Mario games. Three of them (`sub-01`, `sub-02`, and `sub-06`) also have data for *Shinobi III*. All have data for both the ID and OOD test games.

See [DATASET.md](./DATASET.md) for a detailed description of the Algonauts 2027 dataset. 

## 📥 Data download

### License and access

The CNeuroMod data used in the Algonauts 2027 challenge are shared openly under a [Creative Commons CC0 license](https://creativecommons.org/public-domain/cc0/) by five CNeuroMod subjects through the Canadian Open Neuroscience Platform (CONP), funded by Brain Canada and based at McGill University, Canada. Subjects provided informed consent both to participate in the CNeuroMod study conducted at CIUSSS du Centre-Sud-de-l’île-de-Montréal and, separately, to share their data through the CONP. The CC0 license enables the Algonauts 2027 team to freely create and distribute derivative works, without restrictions, and the Algonauts 2027 challenge data are likewise distributed under a CC0 license. Third-party video game material remains subject to its original copyright. See the game READMEs and [CNeuroMod's licensing documentation](https://docs.cneuromod.ca/contents/license.html) for details. For information about ethics oversight and participant consent documentation, see [CNeuroMod's ethics documentation](https://docs.cneuromod.ca/contents/ethics.html).

1. If you have not done so already, fill out the [data access form](https://docs.google.com/forms/d/e/1FAIpQLSetRtM00-cdlf_z0j2h44NewoeKhaDXNgZ1WZmFvmXC32bWTw/viewform).
2. After filling out the form, you receive the link to this repository with the full challenge data, and another link with a subset of the challenge data used in the Development Kit.
3. Follow the [Development Kit](https://colab.research.google.com/drive/1oy6OKt_wQkg9pf4-oJ20FICP-OjpMHde?usp=sharing) to explore the tutorial data.

### Step 1: Install DataLad and git-annex

To download the challenge data, you first need to install [`DataLad`](https://www.datalad.org/), a tool for versioning large data structures in a git repository available for Linux, macOS, and Windows. `DataLad` requires [`git-annex`](https://git-annex.branchable.com/), which some installation methods (for example, `conda`) do not install automatically. Please make sure that both are installed, following the [DataLad installation instructions](https://handbook.datalad.org/en/latest/intro/installation.html) for your operating system. You can check that `git-annex` is installed with `git annex version`.

### Step 2: Install the dataset

Once you have `DataLad`, you can use it to install the Algonauts 2027 challenge repository using:

```shell
datalad install -r -s https://github.com/courtois-neuromod/algonauts_2027.competitors.git
```

### Step 3: Download the challenge dataset

To download the data, first change directory to the challenge repository you just installed:

```shell
cd algonauts_2027.competitors
```

You can now download the full challenge dataset (about 27.8 GB) using the `datalad get` command:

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


## 💻 Code

### Data acquisition and preprocessing

Tasks and data acquisition were managed with the PsychoPy library (https://www.psychopy.org/). Gameplay was acquired with a retro console emulator generated with OpenAI's gym-retro library (Nichol et al., 2018, [doi.org/10.48550/arXiv.1804.03720](https://doi.org/10.48550/arXiv.1804.03720)), a Python-based platform. Gym-retro integrates console emulators via the [Libretro API](https://www.libretro.com/index.php/api/). This setup allows playing retro games from saved states and provides access to the game's random-access memory (RAM) through a Python API. Button presses were recorded with a custom [MRI-compatible video game controller](https://doi.org/10.1371/journal.pone.0290158).

<p align="left">
  <img src="images/controller.png" alt="MRI-compatible controller" width="40%">
</p>

The [CNeuroMod time series extraction pipeline](https://docs.cneuromod.ca/contents/timeseries.html#code) was used to extract time series from fMRI signal preprocessed with the fMRIPrep pipeline (versions `20.2.3` for shinobi, `20.2.5` for mario, and `20.2.6` for mariostars and mario3; https://doi.org/10.1038/s41592-018-0235-4). Game annotations and gameplay videos were produced with the CNeuroMod [videogames_utils](https://github.com/courtois-neuromod/videogames_utils) library.

All [CNeuroMod](https://www.cneuromod.ca/) data acquisition and data preprocessing scripts are available on the CNeuroMod GitHub (https://github.com/courtois-neuromod).

### Challenge baseline encoding model

The [`code/challenge_baseline_model`](code/challenge_baseline_model/) folder contains the code used to build the challenge baseline encoding model, divided into the following subfolders:

- **[`01_stimulus_feature_extraction/`](code/challenge_baseline_model/01_stimulus_feature_extraction/):** extract the gameplay features used to train the encoding models.
- **[`02_encoding_model_training/`](code/challenge_baseline_model/02_encoding_model_training/):** train the encoding models, and save their weights.
- **[`03_encoding_model_testing/`](code/challenge_baseline_model/03_encoding_model_testing/):** test the encoding models.


### Citations

If you use the resources provided by the Algonauts Project 2027 challenge, please cite the following papers:

> - Bersch D, Gifford AT, St-Laurent M, Harel Y, Pinsard B, Boyle J, Lam C, Delhaye H, Oliva A, Bellec L, Roig G, Cichy RM (2026). The Algonauts Project 2027 Challenge: How the Human Brain Makes Sense of Video Games. *arXiv*. [https://arxiv.org/abs/2612.12155](https://arxiv.org/abs/2612.12155)
> - Boyle JA, Pinsard B, St-Laurent M, et al. (2026). The CNeuroMod Dataset: Intensive Neuroimaging Across Diverse Tasks to Build Omnimodal Models of Individual Brains and Behaviour. *bioRxiv*. [https://doi.org/10.64898/2026.12.02.770826](https://doi.org/10.64898/2026.12.02.770826)

The *Super Mario Bros.* and *Shinobi III* datasets and the video game controller are described in the following papers. 

> - Harel Y, Pinsard B, Boyle J, et al. (2026). Gamer in the scanner: Event-related analysis of fMRI activity during retro videogame play guided by automated annotations of game content. *Imaging Neuroscience*. [https://doi.org/10.1162/IMAG.a.1256](https://doi.org/10.1162/IMAG.a.1256) (*Shinobi III* dataset)
> - Paugam F, Pinsard B, St-Laurent M, Lajoie G, Bellec L (2025). Training neural networks from scratch in a videogame leads to brittle brain encoding. *bioRxiv*. [https://doi.org/10.1101/2025.11.28.691119](https://doi.org/10.1101/2025.11.28.691119) (*Super Mario Bros.* datasets)
> - Harel Y, Cyr A, Boyle J, et al. (2023). Open design of a reproducible videogame controller for MRI and MEG. *PLOS ONE*. [https://doi.org/10.1371/journal.pone.0290158](https://doi.org/10.1371/journal.pone.0290158) (game controller)

See also CNeuroMod's [citation and acknowledgement instructions](https://docs.cneuromod.ca/HOWTOCITE.html).