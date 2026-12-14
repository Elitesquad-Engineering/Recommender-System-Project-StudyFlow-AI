# StudyFlow AI - Quick Start for Windows 11

1. Stop the old StudyFlow Backend and Frontend windows.
2. Back up the existing `StudyFlow_AI_Zero_Cost/data/` folder, including SQLite and private files.
3. Extract the new ZIP and overwrite matching **code** files in the existing project. Do not replace `data/`, `.venv/`, `frontend/node_modules/` or `.env`.
4. Double-click `START_STUDYFLOW_DEBUG.cmd`. First-time installation needs internet to install free Python and npm dependencies.
5. Open `http://127.0.0.1:5173/`. The API health address is `http://127.0.0.1:8000/api/health`.
6. Choose **Open StudyFlow demo** or sign in to your existing account.
7. Run `VERIFY_PROJECT.bat`. Read the report under `verification_results/latest_verification.txt`.
8. Rehearse the appropriate path in `DATA_MINING_DEMO.md` or `RECOMMENDER_SYSTEMS_DEMO.md`.

## Where to check the new features

- Learning Journey -> select a subject -> see Recent Quiz Trend and Topic Accuracy below the four intelligence cards.
- Smart Quiz -> submit a quiz -> Review -> original citation and additional suggested reading.
- Ask StudyFlow -> select Recommender Systems -> ask `DBSCAN`. The system should not cite unrelated RAG material.
- Algorithm Lab -> Interactive Lab -> choose an algorithm, dataset and parameters -> Run Actual Algorithm.
- Algorithm Lab -> Interactive Lab -> Ask Algorithm Tutor -> ask about metrics or parameter changes.
- Study Planner -> change availability -> recommendations should explain when today's remaining capacity is zero.

The graphs use your real saved account history, while Algorithm Lab reports label synthetic and historical data separately. Tests do not modify your records.
