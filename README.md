# StudyFlow AI
### An Explainable Hybrid Recommender System for Personalized Learning


**CMPE 256 - Recommender Systems**  
**Team: EliteSquad**

**Group members**
- Praneeth Kalangi
- Andrew Byi
- Navya Illa
- Arti Ramesh Nalawade

## Project demonstration video

**Watch the EliteSquad StudyFlow AI Recommender Systems demo on YouTube** : https://youtu.be/hKuYx_xYA8U

## 1. Project overview

Imagine a student has an exam tomorrow, multiple lecture files, and only two hours left to study. The student needs to decide **what to study first**, not simply find more content.

StudyFlow AI is a local, desktop-oriented learning application that brings together quiz results, learning progress, recommended resources, a study planner, and document-based assistance. Its main Recommender Systems feature ranks learning resources based on content relevance, available student-learning signals, and feedback. When sufficient same-catalog interaction history exists, collaborative filtering with SVD can contribute to hybrid recommendations.

**Our goal:** Help students decide what to focus on and find relevant study material, while providing understandable reasons for recommendations. The exam-tomorrow scenario is an illustrative demo story, not an automatically detected exam deadline.

### Project documents

- [Final report (Word)](docs/Project_Report/EliteSquad_StudyFlow_AI_CMPE256_Rubric_Aligned_Final_Report.docx)
- [Final presentation deck](docs/ppt/EliteSquad_StudyFlow_AI_Slides.pptx)
- [High-level architecture image](docs/system_architecture/StudyFlowAiArchitecture.png)
![High-level architecture - StudyFlowAiArchitecture.png](docs/system_architecture/StudyFlowAiArchitecture.png)

## 2. Main features

| Feature | What the student can do |
|---|---|
| Dashboard | View a subject-specific learning overview, recent progress, and suggested next actions. |
| My Subjects | Manage subjects, syllabus topics, uploaded files, and assignments. |
| Smart Quiz | Practice a topic, submit answers, and review results and source references. |
| Learning Journey | Inspect topic accuracy, quiz trends, and areas that need more practice. |
| Recommended Learning Resources | View ranked study material and give **Helpful**, **Save**, or **Not Helpful** feedback. |
| Study Planner | Prioritize study tasks, set availability, and record partial or completed sessions. |
| Ask StudyFlow | Ask questions about selected uploaded material, follow a **Citation**, and use **Open File** to access the original document. |
| Algorithm Lab | Run separate, interactive academic experiments with configurable datasets and parameters. |

The Algorithm Lab is a **learning and experimentation environment**. Its models are not all deployed as predictors in the live student application.

## 3. How the system works

```mermaid
flowchart TD
    A[Student - React/Vite UI] --> B[FastAPI backend]
    B <--> C[(SQLite - subjects, quizzes, tasks, feedback)]
    B --> D[Learning profile and topic needs]
    D --> E[Content-based ranking: TF-IDF and cosine]
    C --> F[Collaborative SVD - only when enough valid interactions exist]
    E --> G[Feedback-aware hybrid resource ranking]
    F --> G
    G --> A
    B --> H[Study Planner - Next Best Action]
    B --> I[Ask StudyFlow - source retrieval]
    I --> J[Authorized document citations and original files]
    B --> K[Algorithm Lab - separate experiments]
```

**Core recommendation logic:** Content matching works for cold-start users. Where adequate interaction history is available, SVD can add collaborative information. The ranking can also use learning gaps and student feedback. The weights are design choices, not experimentally proven optimal values.

## 4. Algorithms and where they are used

| Algorithm or technique | Where used |
|---|---|
| TF-IDF and Cosine Similarity | Content matching, document retrieval, and recommended reading; also Algorithm Lab. |
| Content-Based Filtering | Live resource recommendations and Algorithm Lab. |
| Collaborative Filtering (SVD) | Conditional live resource ranking when enough same-catalog interactions exist; synthetic Algorithm Lab experiment. |
| Hybrid Recommendation | Live resource ranking from available signals and a separate Algorithm Lab experiment. |
| Next Best Action | Study Planner prioritization and Algorithm Lab scheduling experiment. |
| EDA and Preprocessing | Interactive Algorithm Lab and academic notebooks. |
| K-Means and DBSCAN | Clustering experiments in Algorithm Lab. |
| PCA | Dimensionality reduction experiment in Algorithm Lab. |
| Isolation Forest | Anomaly-detection experiment in Algorithm Lab. |
| Random Forest and Logistic Regression | Classification experiments in Algorithm Lab, not live risk prediction. |
| Apriori | Association-rule mining in Algorithm Lab; not the live recommendation pipeline. |

## 5. Technology stack

- **Frontend:** React, Vite, JavaScript, CSS.
- **Backend:** Python, FastAPI, Uvicorn.
- **Storage:** SQLite, including owner-scoped academic records and locally stored source files.
- **Machine learning:** pandas, NumPy, SciPy, scikit-learn.
- **Document processing:** PyMuPDF, python-pptx, python-docx.
- **Optional local AI:** Ollama for contextual explanations; the application can use a deterministic explanation fallback without it.

The application is designed for local use without paid APIs or mandatory cloud services. Internet access is normally needed **on first install** to download dependencies.

## 6. Requirements before installation

For the Windows 11 setup used in our project:

1. **Python 3.13** (with the Windows `py` launcher enabled). The launcher also tries other installed Python 3 versions if needed.
2. **Node.js 22** and **npm**.
3. **Chrome or Microsoft Edge** (or another modern browser).
4. An internet connection for the first dependency installation.
5. Free local ports **8000** (backend) and **5173** (frontend).

Git is optional if you download the repository as a ZIP. No GPU or paid API key is required for the included default workflows.

## 7. Setup and run - Windows (recommended)

**Step 1 - Get the project**

Use **Code > Download ZIP** on GitHub, or clone the repository. Extract it and open the `StudyFlow_AI_Zero_Cost` project folder (the one containing `backend`, `frontend`, and `requirements.txt`).

**Step 2 - Start StudyFlow**

Double-click:
```bat
run_windows.bat
```

The script creates a Python virtual environment if needed, installs missing Python/npm packages, backs up an existing database, checks that the ports are available, and starts two command windows:

- **StudyFlow AI Backend** - FastAPI on port 8000.
- **StudyFlow AI Frontend** - Vite on port 5173.

**Step 3 - Open the application**

- Application: http://127.0.0.1:5173/
- Backend health check: http://127.0.0.1:8000/api/health

The launcher normally opens the browser automatically. **Keep both server windows open** while using the application. To stop, close both windows or press `Ctrl+C` in each.

**Step 4 - Sign in**

On the sign-in screen, choose **Open StudyFlow demo** for a fictional account, or create/sign in to your own local account. Do not enter real credentials or private university records into a public demo.

### Alternative: run the backend and frontend manually on Windows

From the project root in **Command Prompt**, install and start the backend:

```bat
py -3.13 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

In a **second** Command Prompt, from the same project root:

```bat
cd frontend
npm install
npm run dev
```

Then visit http://127.0.0.1:5173/. The automatic launcher is preferred because it also performs backup and startup checks.

### macOS/Linux

A convenience script is included:

```bash
bash run_mac_linux.sh
```

It creates the local Python environment, installs dependencies, and launches both services. For macOS and Linux, use compatible Python and Node.js versions.

## 8. User directions for a new student account

1. **My Subjects:** Add a subject, define or approve syllabus topics, and upload learning material. Review suggested topics before they count toward syllabus coverage.
2. **Smart Quiz:** Choose a subject/topic, complete a quiz, submit it, and inspect grading and source references.
3. **Learning Journey:** Review recorded quiz trends and topic accuracy. These are descriptive signals based on submitted work.
4. **Recommendations:** Open ranked learning resources and use Helpful, Save, or Not Helpful to provide feedback.
5. **Study Planner:** Review upcoming tasks, update daily availability, and log the time actually spent. Long tasks may be completed in partial sessions.
6. **Ask StudyFlow:** Select the subject and relevant uploaded document(s), ask a specific question, inspect citations, and use Open File for the original uploaded source. If no relevant document exists, the assistant should not invent a source.
7. **Algorithm Lab:** Select an algorithm and suitable dataset, adjust parameters, run it, and interpret the displayed metrics. Synthetic Lab results are not live student outcomes.

For full instructions, see [`QUICK_START.md`](QUICK_START.md), [`ALGORITHM_GUIDE.md`](ALGORITHM_GUIDE.md).

## 9. Datasets and evaluation

- **Synthetic StudyFlow records:** Fictional learning events and resources for reproducible examples.
- **OULAD sample:** A bounded historical academic-data sample used for separate Data Mining experiments, not joined to current students.
- **Coursera metadata:** Course descriptions for content-only retrieval experiments; no collaborative student history is supplied with this catalog.

In the bundled **synthetic** recommendation benchmark, the held-out **HitRate@5** results were: Popularity **44%**, Hybrid **40%**, Collaborative **32%**, and Content-based **28%**, evaluated on 25 fictional users. These values show how the methods behaved on this particular synthetic test, **not** how much students learned or what accuracy to expect in production. A more complex algorithm did not automatically outperform the simple popularity baseline.

Experiment details and data provenance are in [`DATASET_GUIDE.md`](DATASET_GUIDE.md) and `academic/results/synthetic/`.

## 10. Tests and verification

After installation on Windows, run:

```text
VERIFY_PROJECT.bat
```

The report is saved to:

```text
verification_results/latest_verification.txt
```

Previously executed automated backend/security/regression tests for v1.5.1 reported **56 passing tests**. Additional offline frontend smoke tests passed. The team completed the Windows application walkthrough and used the project launcher for the demonstration.

For details, see [`OPEN_FILE_TEST_REPORT_v1_5_1.md`](OPEN_FILE_TEST_REPORT_v1_5_1.md), [`KNOWN_LIMITATIONS.md`](KNOWN_LIMITATIONS.md), and [`TROUBLESHOOTING.md`](TROUBLESHOOTING.md).

## 11. Troubleshooting

| Problem | What to check |
|---|---|
| Backend fails | Confirm Python, available port 8000, and dependency installation. |
| Frontend fails | Confirm Node.js/npm, available port 5173, and `frontend/node_modules`. |
| Browser shows an older version | Close existing servers, restart, and refresh using `Ctrl+Shift+R`. |
| Ask StudyFlow shows no citation | Verify the right subject and a relevant, processed uploaded document are selected. |
| Open File fails | Ensure the original file still exists, you're logged in, and the short-lived source link has not expired; retry from the citation. |
| No recommendations or planner capacity | Check subject selection, recorded learning activity, task status, and available time. |
| Hybrid Lab unavailable for Coursera | The Coursera dataset has metadata only; use **Synthetic** for collaborative/hybrid experiments. |
| Demo launch says database missing | A GitHub clone excludes the prepared SQLite file; use the full prepared demo bundle, or run normal StudyFlow instead. |

## 12. Project structure

```text
StudyFlow_AI_Zero_Cost/
├── backend/                 # FastAPI, storage, retrieval, ranking, planner, Lab
├── frontend/                # React/Vite user interface
├── tests/                   # Automated backend and frontend checks
├── academic/                # Notebooks, sample datasets, experiment results
├── synthetic/               # Fictional study datasets and examples
├── legacy_research/         # Preserved earlier research experiments
├── docs/                    # Architecture and design documents
├── data/                    # Local application data (do not publish private data)
├── requirements.txt
├── run_windows.bat
├── VERIFY_PROJECT.bat
└── README.md
```

## 13. Backend, client and source-citation workflow

**Server-side design:** FastAPI provides routes for accounts, subjects, tasks, quizzes, recommendations and tutor queries. SQLite holds local owner-scoped records. The recommender logic is separated into service functions, and authorized document retrieval returns source-backed passages. Ownership restrictions help avoid exposing one student's material to another user.

**Client-side design:** The React/Vite desktop interface displays the study overview, subject switcher, progress, recommended cards, feedback controls, planner and Algorithm Lab. A recommendation is visible and understandable, rather than being a numerical model output with no explanation.

**Ask StudyFlow / Open File:** When a selected source is relevant, the tutor can show citations. The user can follow the citation or open the **original source file** using a short-lived authorized link. The original file must still exist and be accessible to the signed-in user. If the material is missing or irrelevant, the tutor must avoid fabricating a citation. This source-retrieval workflow supports learning; it is distinct from the resource-ranking benchmark.

## 14. Model deployment and performance claims

The packaged default is a **local deployment**, not a public production service:

1. The backend loads local account/resource metadata, quiz results and feedback from SQLite.
2. When a student requests recommendations, the service constructs available features and computes a ranking.
3. The service uses content-based matching for cold start; sufficient same-catalog interactions allow a collaborative contribution.
4. The React client shows the ranked resources and captures feedback for later requests.
5. The independent academic experiment runner can regenerate **synthetic offline evaluation**, but it does not publish a new production model automatically.


## 15. Project demonstration and application screenshots

The repository contains our project source code, setup instructions, report, presentation and screenshots. The original slide states **December 3, 2026 at 6:00 PM**; that date is in the past, so verify any revised instructions directly with the course staff.

### Real application screenshots

These **15 images are real captures of the local StudyFlow AI application** from the fictional demonstration workspace. They are stored in [`docs/cmpe256/screenshots/`](docs/cmpe256/screenshots/) in this package. Some screen areas are shown in separate captures because the page scrolls.


#### Dashboard

**Dashboard1.PNG** - Attention Needed list at the top of the Dashboard. The overdue entries are historical fictional demo tasks.

![Dashboard screen - Dashboard1.PNG](docs/cmpe256/screenshots/Dashboard1.PNG)

**Dashboard2.PNG** - Dashboard KPIs, quiz trend, learning resources and quick study recommendations. Recommended resource cards include feedback actions.

![Dashboard screen - Dashboard2.PNG](docs/cmpe256/screenshots/Dashboard2.PNG)

**Dashboard3.PNG** - Dashboard lower panels showing saved student activity and quick navigation actions.

![Dashboard screen - Dashboard3.PNG](docs/cmpe256/screenshots/Dashboard3.PNG)


#### My Subjects

**MySubjects.PNG** - Subject syllabus, topic roadmap and document coverage donut. 100% coverage refers to mapped study materials, not topic mastery.

![My Subjects screen - MySubjects.PNG](docs/cmpe256/screenshots/MySubjects.PNG)

**MySubjects2.PNG** - Upload controls, saved document with version actions, and linked assignments.

![My Subjects screen - MySubjects2.PNG](docs/cmpe256/screenshots/MySubjects2.PNG)


#### Smart Quiz

**SmartQuiz.PNG** - Practice and mock quiz setup with topic choices and saved quiz results. The pictured results belong to the fictional workspace.

![Smart Quiz screen - SmartQuiz.PNG](docs/cmpe256/screenshots/SmartQuiz.PNG)


#### Learning Journey

**LearningJourney1.PNG** - Saved learner signals, a content-based learning gap, a recommended resource, a suggested study action and subsequent activity summary.

![Learning Journey screen - LearningJourney1.PNG](docs/cmpe256/screenshots/LearningJourney1.PNG)

**LearningJourney2.PNG** - Historical quiz attempt trend and per-topic accuracy. These descriptive measures do not prove a resource improved learning.

![Learning Journey screen - LearningJourney2.PNG](docs/cmpe256/screenshots/LearningJourney2.PNG)

**LearningJourney3.PNG** - Topic roadmap, practice actions, planned study time and a visual topic trend.

![Learning Journey screen - LearningJourney3.PNG](docs/cmpe256/screenshots/LearningJourney3.PNG)


#### Study Planner

**StudyPlanner1.PNG** - Today's plan, prioritized tasks, timer and manual time entry.

![Study Planner screen - StudyPlanner1.PNG](docs/cmpe256/screenshots/StudyPlanner1.PNG)

**StudyPlanner2.PNG** - Study calendar, historical time analytics, study insights and weekly availability controls.

![Study Planner screen - StudyPlanner2.PNG](docs/cmpe256/screenshots/StudyPlanner2.PNG)


#### Ask StudyFlow

**AskStudyFlow.PNG** - Owner-scoped lecture excerpts with section citation and the selected source material. This image does not itself prove a separate Open File result.

![Ask StudyFlow screen - AskStudyFlow.PNG](docs/cmpe256/screenshots/AskStudyFlow.PNG)


#### Algorithm Lab

**AlgorithmLab.PNG** - Model Experiments showing TF-IDF on synthetic study resources and its reported scores, not a live learner performance estimate.

![Algorithm Lab screen - AlgorithmLab.PNG](docs/cmpe256/screenshots/AlgorithmLab.PNG)

**AlgorithmLab2.PNG** - Interactive Lab TF-IDF experiment with Coursera course metadata and adjustable parameters; the execution indicator is visible.

![Algorithm Lab screen - AlgorithmLab2.PNG](docs/cmpe256/screenshots/AlgorithmLab2.PNG)

**AlgorithmLab3.PNG** - Learn & Practice panel with algorithm choices, a support-versus-confidence question and a link to Smart Quiz.

![Algorithm Lab screen - AlgorithmLab3.PNG](docs/cmpe256/screenshots/AlgorithmLab3.PNG)


**Screenshot interpretation note:** The Dashboard and Learning Journey screenshots show a content-based filtering learning gap in this particular fictional account state. The earlier prepared demonstration script also describes a different Collaborative Filtering learning-gap scenario. The screenshots should be described as actually captured, not relabeled to match that script.

**Algorithm Lab interpretation note:** The supplied experiment screenshots show TF-IDF model, interactive TF-IDF, and Learn & Practice. They do **not** prove that a live Hybrid or SVD experiment was run. The offline Hybrid HitRate@5 benchmark is separate evidence.


### Team contribution

All members of EliteSquad worked together on the project design, implementation, experiments, testing and documentation.

## 16. Team and acknowledgments

**EliteSquad**

- Praneeth Kalangi
- Andrew Byi
- Navya Illa
- Arti Ramesh Nalawade

**Course:** CMPE 256 - Recommender Systems.
**Instructor:** Professor Chandrasekar Vuppalapati.  
**Project:** StudyFlow AI - An Explainable Hybrid Recommender System for Personalized Learning.
