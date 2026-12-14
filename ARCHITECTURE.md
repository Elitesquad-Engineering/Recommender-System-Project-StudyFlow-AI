# StudyFlow AI - Architecture

## Application layers

`React and Vite desktop UI -> FastAPI REST endpoints -> domain services -> SQLite owner-scoped records`

`Uploaded documents -> text sections and versioned metadata -> guarded TF-IDF retrieval -> Ask StudyFlow and Quiz Review`

`Quiz submissions + study time + resource feedback -> learning profile -> ranking and study recommendations -> Learning Journey and Study Planner`

`Algorithm Lab -> bounded independent Python experiments -> synthetic / OULAD sample / Coursera metadata -> charts, tables and contextual tutor`

## Main modules

- `backend/main.py` - authentication, private APIs, quiz review, tutor routes and Lab endpoints.
- `backend/db.py` - schema, safe additive migrations, database access helpers and owner references.
- `backend/dashboard_service.py` - task capacity, deadlines, next actions and planner summaries.
- `backend/learning_profile.py` - shared graded-answer accuracy and proficiency aggregation.
- `backend/intelligence.py` - evidence-based weak topics, conditional hybrid recommendations and descriptive progress.
- `backend/retrieval.py` - grounded lexical relevance gate followed by TF-IDF cosine ranking.
- `backend/interactive_lab.py` - isolated parameter-driven scikit-learn experiments.
- `backend/context_tutor.py` - local metric explanations, optional Ollama and fixed allowlist of official documentation.
- `frontend/src/StudyFlow.jsx` - approved eight-screen React workspace with charts, quiz evidence, Lab controls and tutor.

## Privacy and isolation

Authentication is required for private API calls. Retrieval searches only authenticated owner documents in the selected subject, with current-version selection. Historical quiz citations are preserved rather than replaced. Academic Lab experiments do not write quiz scores, student records or production recommendation weights.

Optional internet retrieval only requests hardcoded official documentation pages with a non-sensitive query. Private files or grades are not transmitted to these sites. Optional Ollama runs only on localhost.

## Model transparency

- Live academic attention is a deterministic rule signal, not a trained OULAD model probability.
- Collaborative SVD is conditional on sufficient same-catalog resource activity.
- A single user may have multiple student-week Apriori baskets.
- Historical OULAD data, Coursera metadata and synthetic students are separate sources with no inferred cross-identity mapping.
