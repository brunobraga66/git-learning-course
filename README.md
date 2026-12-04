<div align="center">

<img src="./assets/readme-header.svg" alt="Git &amp; GitHub Learning Course — Developer Learning Series, Volume 12; 100 exercises, 13 modules, 10 full projects, 103 PDF pages" width="1080">

[**Practice workbook (PDF)**](./Git_Practice_Workbook.pdf) &nbsp;·&nbsp; [Course roadmap](#02--course-roadmap) &nbsp;·&nbsp; [Getting started](#03--getting-started) &nbsp;·&nbsp; [Exercise index](#06--exercise-index) &nbsp;·&nbsp; [Resources](./resources/)

</div>

---

## 01 / Overview

Build practical version-control habits through focused commits, branches, collaboration, reviews, releases and safe recovery in disposable repositories.

This repository is part of my personal learning portfolio. The aim is to build, test and refine independent solutions, using fictional engineering examples rather than production systems.

| Study format | Environment | Workbook |
| :--- | :--- | :--- |
| Self-paced · English | Git | [103-page PDF](./Git_Practice_Workbook.pdf) |

### Practice workbook

The offline edition contains all 100 exercises, a clickable module index, hints and expected results where provided, space for notes and test evidence, and a resource guide.

**[Open the workbook](./Git_Practice_Workbook.pdf)** · [Download PDF](https://github.com/brunobraga66/git-learning-course/raw/main/Git_Practice_Workbook.pdf) · [Download course ZIP](https://github.com/brunobraga66/git-learning-course/archive/refs/heads/main.zip)

## 02 / Course roadmap

| No. | Module | Exercises | Stage |
| :---: | :--- | :---: | :--- |
| 01 | [Fundamentals](./exercises/01_Fundamentals/) | 01–06 | Foundation |
| 02 | [Working Tree and Index](./exercises/02_Working_Tree_and_Index/) | 07–11 | Foundation |
| 03 | [Branches](./exercises/03_Branches/) | 12–16 | Foundation |
| 04 | [Merging and Conflicts](./exercises/04_Merging_and_Conflicts/) | 17–21 | Core practice |
| 05 | [Remotes](./exercises/05_Remotes/) | 22–26 | Core practice |
| 06 | [History and Recovery](./exercises/06_History_and_Recovery/) | 27–31 | Core practice |
| 07 | [Professional Workflows](./exercises/07_Professional_Workflows/) | 32–36 | Core practice |
| 08 | [GitHub Collaboration](./exercises/08_GitHub_Collaboration/) | 37–40 | Core practice |
| 09 | [Projects](./exercises/09_Projects/) | 41–44 | Core practice |
| 10 | [Advanced Git Workflows](./exercises/10_Advanced_Git_Workflows/) | 45–60 | Advanced practice |
| 11 | [Quality and Recovery](./exercises/11_Quality_and_Recovery/) | 61–75 | Advanced practice |
| 12 | [Collaboration and Resources](./exercises/12_Collaboration_and_Resources/) | 76–90 | Advanced practice |
| 13 | [Full Projects](./exercises/13_Full_Projects/) | 91–100 | Capstone |

## 03 / Getting started

```bash
git clone https://github.com/brunobraga66/git-learning-course.git
cd git-learning-course
```

Install Git. Create a separate disposable repository for experiments; do not perform recovery or history-rewriting exercises in your learning-course repositories. Record commands and outcomes in the matching Markdown solution file.

## 04 / Study workflow

| Step | Practice |
| :---: | :--- |
| 01 | Read the task in `exercises/` and identify the expected result. |
| 02 | Write an independent implementation in the matching `solutions/` file. |
| 03 | Use `resources/` where the exercise specifies an input. |
| 04 | Test normal, boundary and invalid cases; record the results. |
| 05 | Refactor for clarity and commit the improvement. |

```text
git-learning-course/
├── assets/       # README visual identity
├── exercises/    # Original task statements and hints
├── solutions/    # Independent implementations and working copies
├── resources/    # Fictional datasets and practice assets
├── Git_Practice_Workbook.pdf
└── README.md
```

[Browse solutions](./solutions/) · [Resource guide](./resources/README.md)

## 05 / Full projects

Exercises 91–100 combine multiple skills into larger practical deliverables with acceptance criteria. Selected projects:

| No. | Project |
| :---: | :--- |
| 91 | [Feature delivery workflow](./exercises/13_Full_Projects/ex91.md) |
| 94 | [Bug recovery project](./exercises/13_Full_Projects/ex94.md) |
| 100 | [Portfolio workflow toolkit](./exercises/13_Full_Projects/ex100.md) |

[Browse all ten full projects](./exercises/13_Full_Projects/)

## 06 / Exercise index

Expand a module to browse every exercise. The original task files remain the reference.

<details>
<summary><strong>01 / Fundamentals</strong> · 6 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 01 | [Version](./exercises/01_Fundamentals/ex01.md) |
| 02 | [Initialize](./exercises/01_Fundamentals/ex02.md) |
| 03 | [Identity](./exercises/01_Fundamentals/ex03.md) |
| 04 | [Status](./exercises/01_Fundamentals/ex04.md) |
| 05 | [Commit](./exercises/01_Fundamentals/ex05.md) |
| 06 | [History](./exercises/01_Fundamentals/ex06.md) |

</details>

<details>
<summary><strong>02 / Working Tree and Index</strong> · 5 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 07 | [Diff](./exercises/02_Working_Tree_and_Index/ex07.md) |
| 08 | [Staged diff](./exercises/02_Working_Tree_and_Index/ex08.md) |
| 09 | [Unstage](./exercises/02_Working_Tree_and_Index/ex09.md) |
| 10 | [Ignore](./exercises/02_Working_Tree_and_Index/ex10.md) |
| 11 | [Selective staging](./exercises/02_Working_Tree_and_Index/ex11.md) |

</details>

<details>
<summary><strong>03 / Branches</strong> · 5 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 12 | [Create](./exercises/03_Branches/ex12.md) |
| 13 | [Commit](./exercises/03_Branches/ex13.md) |
| 14 | [Switch](./exercises/03_Branches/ex14.md) |
| 15 | [Fast-forward](./exercises/03_Branches/ex15.md) |
| 16 | [Delete](./exercises/03_Branches/ex16.md) |

</details>

<details>
<summary><strong>04 / Merging and Conflicts</strong> · 5 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 17 | [Divergence](./exercises/04_Merging_and_Conflicts/ex17.md) |
| 18 | [Merge commit](./exercises/04_Merging_and_Conflicts/ex18.md) |
| 19 | [Conflict](./exercises/04_Merging_and_Conflicts/ex19.md) |
| 20 | [Resolve](./exercises/04_Merging_and_Conflicts/ex20.md) |
| 21 | [Abort](./exercises/04_Merging_and_Conflicts/ex21.md) |

</details>

<details>
<summary><strong>05 / Remotes</strong> · 5 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 22 | [Bare remote](./exercises/05_Remotes/ex22.md) |
| 23 | [Push](./exercises/05_Remotes/ex23.md) |
| 24 | [Clone](./exercises/05_Remotes/ex24.md) |
| 25 | [Fetch](./exercises/05_Remotes/ex25.md) |
| 26 | [Pull](./exercises/05_Remotes/ex26.md) |

</details>

<details>
<summary><strong>06 / History and Recovery</strong> · 5 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 27 | [Revert](./exercises/06_History_and_Recovery/ex27.md) |
| 28 | [Restore](./exercises/06_History_and_Recovery/ex28.md) |
| 29 | [Stash](./exercises/06_History_and_Recovery/ex29.md) |
| 30 | [Reflog](./exercises/06_History_and_Recovery/ex30.md) |
| 31 | [Cherry-pick](./exercises/06_History_and_Recovery/ex31.md) |

</details>

<details>
<summary><strong>07 / Professional Workflows</strong> · 5 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 32 | [Messages](./exercises/07_Professional_Workflows/ex32.md) |
| 33 | [Tags](./exercises/07_Professional_Workflows/ex33.md) |
| 34 | [Rebase](./exercises/07_Professional_Workflows/ex34.md) |
| 35 | [Bisect](./exercises/07_Professional_Workflows/ex35.md) |
| 36 | [Review](./exercises/07_Professional_Workflows/ex36.md) |

</details>

<details>
<summary><strong>08 / GitHub Collaboration</strong> · 4 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 37 | [README](./exercises/08_GitHub_Collaboration/ex37.md) |
| 38 | [Pull request](./exercises/08_GitHub_Collaboration/ex38.md) |
| 39 | [Issues](./exercises/08_GitHub_Collaboration/ex39.md) |
| 40 | [CI](./exercises/08_GitHub_Collaboration/ex40.md) |

</details>

<details>
<summary><strong>09 / Projects</strong> · 4 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 41 | [Feature workflow](./exercises/09_Projects/ex41.md) |
| 42 | [Release](./exercises/09_Projects/ex42.md) |
| 43 | [Recovery](./exercises/09_Projects/ex43.md) |
| 44 | [Portfolio](./exercises/09_Projects/ex44.md) |

</details>

<details>
<summary><strong>10 / Advanced Git Workflows</strong> · 16 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 45 | [Compare revisions](./exercises/10_Advanced_Git_Workflows/ex45.md) |
| 46 | [Path history](./exercises/10_Advanced_Git_Workflows/ex46.md) |
| 47 | [Blame](./exercises/10_Advanced_Git_Workflows/ex47.md) |
| 48 | [Rename history](./exercises/10_Advanced_Git_Workflows/ex48.md) |
| 49 | [Amend](./exercises/10_Advanced_Git_Workflows/ex49.md) |
| 50 | [Interactive rebase plan](./exercises/10_Advanced_Git_Workflows/ex50.md) |
| 51 | [Autosquash](./exercises/10_Advanced_Git_Workflows/ex51.md) |
| 52 | [Range diff](./exercises/10_Advanced_Git_Workflows/ex52.md) |
| 53 | [Worktrees](./exercises/10_Advanced_Git_Workflows/ex53.md) |
| 54 | [Restore from revision](./exercises/10_Advanced_Git_Workflows/ex54.md) |
| 55 | [Patch export](./exercises/10_Advanced_Git_Workflows/ex55.md) |
| 56 | [Merge strategy](./exercises/10_Advanced_Git_Workflows/ex56.md) |
| 57 | [Conflict markers](./exercises/10_Advanced_Git_Workflows/ex57.md) |
| 58 | [Submodule lab](./exercises/10_Advanced_Git_Workflows/ex58.md) |
| 59 | [Shallow clone](./exercises/10_Advanced_Git_Workflows/ex59.md) |
| 60 | [Sparse checkout](./exercises/10_Advanced_Git_Workflows/ex60.md) |

</details>

<details>
<summary><strong>11 / Quality and Recovery</strong> · 15 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 61 | [Pre-commit review](./exercises/11_Quality_and_Recovery/ex61.md) |
| 62 | [Secret prevention](./exercises/11_Quality_and_Recovery/ex62.md) |
| 63 | [Attributes](./exercises/11_Quality_and_Recovery/ex63.md) |
| 64 | [Ignore exceptions](./exercises/11_Quality_and_Recovery/ex64.md) |
| 65 | [Commit scope](./exercises/11_Quality_and_Recovery/ex65.md) |
| 66 | [Revert merge plan](./exercises/11_Quality_and_Recovery/ex66.md) |
| 67 | [Recover staged file](./exercises/11_Quality_and_Recovery/ex67.md) |
| 68 | [Reflog recovery](./exercises/11_Quality_and_Recovery/ex68.md) |
| 69 | [Bisect automation](./exercises/11_Quality_and_Recovery/ex69.md) |
| 70 | [Conflict regression](./exercises/11_Quality_and_Recovery/ex70.md) |
| 71 | [Hook lab](./exercises/11_Quality_and_Recovery/ex71.md) |
| 72 | [Archive](./exercises/11_Quality_and_Recovery/ex72.md) |
| 73 | [Integrity check](./exercises/11_Quality_and_Recovery/ex73.md) |
| 74 | [Remote safety](./exercises/11_Quality_and_Recovery/ex74.md) |
| 75 | [Recovery checklist](./exercises/11_Quality_and_Recovery/ex75.md) |

</details>

<details>
<summary><strong>12 / Collaboration and Resources</strong> · 15 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 76 | [Starter repository](./exercises/12_Collaboration_and_Resources/ex76.md) |
| 77 | [Issue report](./exercises/12_Collaboration_and_Resources/ex77.md) |
| 78 | [Feature request](./exercises/12_Collaboration_and_Resources/ex78.md) |
| 79 | [PR template](./exercises/12_Collaboration_and_Resources/ex79.md) |
| 80 | [Changelog](./exercises/12_Collaboration_and_Resources/ex80.md) |
| 81 | [CSV change review](./exercises/12_Collaboration_and_Resources/ex81.md) |
| 82 | [Merge simulation](./exercises/12_Collaboration_and_Resources/ex82.md) |
| 83 | [Conflict simulation](./exercises/12_Collaboration_and_Resources/ex83.md) |
| 84 | [Review notes](./exercises/12_Collaboration_and_Resources/ex84.md) |
| 85 | [CI draft](./exercises/12_Collaboration_and_Resources/ex85.md) |
| 86 | [Release tag](./exercises/12_Collaboration_and_Resources/ex86.md) |
| 87 | [Release archive](./exercises/12_Collaboration_and_Resources/ex87.md) |
| 88 | [Documentation links](./exercises/12_Collaboration_and_Resources/ex88.md) |
| 89 | [Contribution guide](./exercises/12_Collaboration_and_Resources/ex89.md) |
| 90 | [Repository audit](./exercises/12_Collaboration_and_Resources/ex90.md) |

</details>

<details>
<summary><strong>13 / Full Projects</strong> · 10 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 91 | [Feature delivery workflow](./exercises/13_Full_Projects/ex91.md) |
| 92 | [Collaborative lab](./exercises/13_Full_Projects/ex92.md) |
| 93 | [Release workflow](./exercises/13_Full_Projects/ex93.md) |
| 94 | [Bug recovery project](./exercises/13_Full_Projects/ex94.md) |
| 95 | [Documentation workflow](./exercises/13_Full_Projects/ex95.md) |
| 96 | [Data versioning lab](./exercises/13_Full_Projects/ex96.md) |
| 97 | [CI practice](./exercises/13_Full_Projects/ex97.md) |
| 98 | [Branch recovery lab](./exercises/13_Full_Projects/ex98.md) |
| 99 | [Repository quality audit](./exercises/13_Full_Projects/ex99.md) |
| 100 | [Portfolio workflow toolkit](./exercises/13_Full_Projects/ex100.md) |

</details>

## 07 / Developer Learning Series

Independent software development courses in my learning portfolio. Volume numbers follow the published workbooks.

| Vol. | Course | Environment |
| :---: | :--- | :--- |
| 01 | [Python](https://github.com/brunobraga66/python-learning-course) | Python 3 |
| 02 | [C#](https://github.com/brunobraga66/csharp-learning-course) | .NET 10 |
| 06 | [SQL](https://github.com/brunobraga66/sql-learning-course) | PostgreSQL 15+ |
| 08 | [Algorithms & Data Structures](https://github.com/brunobraga66/algorithms-and-data-structures-learning-course) | Python 3 |
| 09 | [Structured Text](https://github.com/brunobraga66/structured-text-learning-course) | IEC 61131-3 |
| 10 | [Linux & Bash](https://github.com/brunobraga66/linux-bash-learning-course) | Bash / Linux |
| 11 | [Docker](https://github.com/brunobraga66/docker-learning-course) | Docker / Compose |
| 12 | **Git & GitHub** · Current course | Git |

---

<div align="center">

**Learn. Build. Test. Improve.**

Personal learning portfolio · [@brunobraga66](https://github.com/brunobraga66)

</div>
