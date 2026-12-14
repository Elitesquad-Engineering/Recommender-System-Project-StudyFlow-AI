# StudyFlow AI v1.5.0 - Project Manifest

This cumulative project package contains the existing application and v1.5.0 enhancements. It does not contain private account databases, uploaded documents, credentials, local virtual environments or installed node_modules.

## Important entry points

- `README.md` - group project overview and honest release status.
- `QUICK_START.md` - startup and upgrade instructions.
- `START_STUDYFLOW_DEBUG.cmd` - Windows startup wrapper.
- `run_windows.bat` - Windows startup with dependency and health checks.
- `VERIFY_PROJECT.bat` - automated Windows verification.
- `TEST_REPORT.md` - executed tests and outstanding verification.
- `backend/main.py` - FastAPI application and endpoints.
- `backend/retrieval.py` - subject-authorized evidence retrieval.
- `backend/interactive_lab.py` - interactive real calculation backend.
- `backend/context_tutor.py` - dataset-aware algorithm tutor.
- `frontend/src/StudyFlow.jsx` - existing interface, new graphs and lab controls.
- `academic/data/OULAD_studentInfo_1500_sample.csv` - real historical anonymized sample.
- `academic/data/Coursera.csv` - supplied course catalog.
- `academic/notebooks/` - existing academic notebooks.
- `tests/` - backend regression and offline frontend smoke tests.

## Upgrade policy

Replace matching application code files while preserving the existing project's `data/`, `.venv/`, `frontend/node_modules/` and custom `.env` files. Do not start the new version while the previous servers are running. A separate database backup is recommended before upgrading; the new Windows launcher also creates a one-time SQLite-consistent backup.

## Scope limitations

A full Vite build and Windows browser end-to-end run were not executed in the release authoring environment. All 50 Python tests passed. Consult `TEST_REPORT.md` for verification detail.

