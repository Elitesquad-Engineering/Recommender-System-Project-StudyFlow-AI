# StudyFlow AI - Troubleshooting

## Backend does not start

Check the backend terminal and `studyflow_startup.log`. Use Python 3.13 with the Python launcher enabled. First-time package installation needs internet. Port 8000 must be free. Do not kill an unrelated process automatically.

## Frontend does not start

Node.js 22 and npm are required. First-time installation needs `npm install` from the `frontend` folder. The launcher skips installation if `frontend/node_modules/vite/bin/vite.js` is already present. Port 5173 must be free.

## Browser shows an old screen

Close the old frontend window, restart the launcher, and press Ctrl+Shift+R in Chrome or Edge. Verify the extracted folder is the current package.

## My quizzes or documents disappeared

Do not overwrite your existing `data` folder or start in a different extracted folder by mistake. The launcher makes an additive one-time SQLite backup before migration. Restore from your own complete `data` folder backup if needed.

## A document search returns no evidence

Ask StudyFlow now requires relevant, authorized material in the selected subject. Select the correct subject, verify that the document is uploaded and processed, and try a specific topic term. The app should not return unrelated RAG passages for DBSCAN.

## No study recommendations appear

StudyFlow can have open tasks but no available study capacity. Check `remaining_capacity_minutes` in Dashboard or Study Planner. The planner explains when the budget is exhausted. Partial tasks are not marked complete automatically.

## Algorithm experiment fails

Check the algorithm, dataset and parameter ranges. OULAD is supported for Data Mining; Coursera metadata is supported for content-only retrieval and recommendation. Synthetic data is required for association baskets and collaborative user-item experiments.

## Algorithm Tutor cannot reach the internet

Turn off trusted internet-assisted learning to continue locally. Optional Ollama requires a running local server on port 11434 and an installed model. The deterministic fallback is available without Ollama.

## Verification reports a blocked frontend build

Run `VERIFY_PROJECT.bat` after the application dependencies have been installed. Inspect the generated `verification_results/latest_verification.txt`. Parsing JSX is not a substitute for a real frontend build or browser test.
