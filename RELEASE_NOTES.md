# Release Notes - StudyFlow AI v1.5.0

## Changes from v1.4.1

1. Ask StudyFlow search now gates results on relevant query terms and selected-subject documents instead of returning arbitrary low-score passages. It has a no-evidence fallback and maintains owner and document-version scope.
2. Quiz Review loads read-only additional evidence suggestions after submission, ranked using TF-IDF and cosine similarity. Original citations are unchanged. Suggested sections are not automatically certified as factual support.
3. Learning Journey includes two data-driven charts - last 10 graded quiz attempts as a line chart, and per-topic accuracy as horizontal bars. Missing data is not replaced with invented values.
4. Added Interactive Lab with actual adjustable K-Means, DBSCAN, PCA, EDA, Preprocessing, Isolation Forest, Random Forest, Logistic Regression, Apriori, TF-IDF, Cosine Similarity, Content-Based, Collaborative SVD, Hybrid and Next Best Action experiments.
5. Added historical OULAD 1,500-enrolment sample and optional bounded content-only Coursera lab. The actual application account remains independent of those datasets.
6. Added Algorithm Tutor, including an accurate deterministic explanation from the current parameters and results, optional local Ollama, and optional allowlisted official documentation retrieval.
7. Apriori's fixed experiment displays student-week transaction counts and transaction preview, not just student count.
8. Study Planner now explains when existing unfinished tasks cannot be scheduled because remaining time is exhausted.
9. Added isolated regression tests, a Windows verification script, a one-time v1.5 database backup, startup readiness check and project documentation.

## Compatibility

Additive code changes do not delete existing accounts or database records. No destructive schema change was introduced. Preserve your old `data` folder on upgrade. The application remains local-first with free dependencies.

## Not included

- A production-hosted service or paid API.
- A deployed model trained on OULAD that predicts risk for real StudyFlow accounts.
- Live internet search across arbitrary websites. Optional retrieval uses a fixed allowlist of official documentation pages.
- A claim that the application is bug-free on all Windows configurations. See `TEST_REPORT.md`.
