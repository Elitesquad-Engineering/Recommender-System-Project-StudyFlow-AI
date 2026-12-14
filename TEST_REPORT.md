# StudyFlow AI v1.5.0 - Test Report

## Execution environment

- Execution environment: Linux container, Python 3.13.5, Node.js 22.16.0.
- Existing code baseline: StudyFlow AI v1.4.1 cumulative ZIP.
- Backend tests use isolated temporary SQLite databases, not any saved user database.
- Main test command: `PYTHONPATH=. STUDYFLOW_DB=/tmp/studyflow_v150_final4.sqlite3 python -m pytest tests -q --disable-warnings`.

## Executed verification

| Test ID | Feature | Scenario | Expected | Actual | Status | Notes |
|---|---|---|---|---|---|---|
| QA-01 | Backend and API | Existing application regression suite plus new v1.5 tests | All passing | 50 passed, 12.53 seconds | PASSED | Real pytest execution |
| QA-02 | Ask StudyFlow | DBSCAN alone and document search in Recommender Systems with only RAG evidence | No unrelated citation | No citation and `no_source` | PASSED | Automated API tests |
| QA-03 | Retrieval isolation | DBSCAN in DM, RAG in RS, unauthorized owner query | Scope respected | Appropriate match, no cross-subject leak, unauthorized request rejected | PASSED | Automated API tests |
| QA-04 | Quiz evidence | Before/after submit, original citation preservation, other user request | Only authorized submitted attempts | All checks passed | PASSED | Automatic source ranking is not proof of factual entailment |
| QA-05 | Interactive calculations | K-Means K=2 vs K=5, Apriori support adjustment, Next Best Action zero capacity | Real outputs affected by meaningful controls | Actual cluster counts, inertia, rule counts and scheduling changed | PASSED | Automated API test |
| QA-06 | Real datasets | Sampled OULAD EDA and RF, Coursera TF-IDF, rejection of collaborative SVD on metadata-only catalog | No false dataset linkage | Appropriate actual calculations and data scope rejection | PASSED | Automated API tests |
| QA-07 | Algorithm Tutor | Offline experiment context and authentication | Uses actual experiment metrics, no outside data | Local deterministic context response, unauthorized rejected | PASSED | Automated API tests |
| QA-08 | Scheduling | Zero availability with unfinished tasks, partial block with 15 minutes | Explain zero capacity, never over-allocate | Passed | PASSED | Automated API tests |
| QA-09 | Apriori transparency | Fixed baseline 48 students vs 461 student-week transactions | Correct denominator and preview | Returned 48 and 461 with actual preview | PASSED | Automated API tests |
| QA-10 | Quiz navigation | Render 3 and 20 questions with Previous/Next and final Submit | Navigation correct | Both scenarios passed | PASSED | Offline React-compatible test harness |
| QA-11 | Frontend charts and lab controls | Offline JSX renderer displays both charts and updates a real K-Means slider value | Components render and control changes state | Passed | PASSED | React-compatible smoke test, not a real browser |
| QA-11B | Frontend syntax | Parse revised JSX using TypeScript compiler | No JSX syntax errors | 0 errors | PASSED | Syntax check, not a Vite bundle |
| QA-12 | Production React/Vite build | Execute npm build in release environment | Build succeeds | npm dependencies not present; package install unavailable | BLOCKED | Run `VERIFY_PROJECT.bat` on Windows |
| QA-13 | Real Windows browser journey | Login, chart navigation, lab controls, end-to-end UI | All interactions work | Not executed on user's Windows machine | REQUIRES WINDOWS VERIFICATION | A real browser test cannot be claimed from JSX parsing |
| QA-14 | Internet-assisted tutoring | Retrieve live allowlisted official documentation | Real webpage fetched or graceful fallback | Live retrieval not executed here | NOT EXECUTED | Offline fallback is implemented and tested locally |
| QA-15 | Optional Ollama | Live qwen3 explanation | Model responds and is labeled unverified | Local Ollama not exercised in release environment | NOT EXECUTED | Optional only |
| QA-16 | Windows batch scripts | Startup, pre-release backup and verification batch | Working under Windows shell | Not executed under Windows | REQUIRES WINDOWS VERIFICATION | Scripts provided |

## Status

Backend and API regression tests passed. Production frontend build and Windows-level end-to-end verification remain pending. This is a tested release candidate for local demonstration, not a verified bug-free production release.

## Test commands for Windows

Double-click `VERIFY_PROJECT.bat` after launching the application. The report will include the actual frontend build result, API health and backend tests without changing saved student records.
