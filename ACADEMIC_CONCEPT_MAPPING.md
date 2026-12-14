# Academic Concept Mapping

| Course | Concept | Application area | Implementation | Type | Evaluation |
|---|---|---|---|---|---|
| CMPE 255 | EDA and preprocessing | Interactive Lab | `backend/interactive_lab.py` | Real calculation on selected demo data | Missing counts, descriptive distributions |
| CMPE 255 | K-Means | Interactive Lab and notebooks | `backend/interactive_lab.py`, `legacy_research/studyflow/mining.py` | Trained experimental clustering | Inertia, Silhouette |
| CMPE 255 | DBSCAN | Interactive Lab and notebooks | Same files | Trained experimental clustering | Noise points, cluster count and valid silhouette |
| CMPE 255 | PCA | Interactive Lab | `backend/interactive_lab.py` | Dimensionality reduction experiment | Explained variance |
| CMPE 255 | Isolation Forest | Interactive Lab | `backend/interactive_lab.py` | Experimental anomaly detection | Anomaly count |
| CMPE 255 | Random Forest and Logistic Regression | Interactive Lab | `backend/interactive_lab.py` | Historical or synthetic classification, not live risk prediction | Held-out F1, accuracy |
| CMPE 255 | Apriori | Algorithm Lab | `legacy_research/studyflow/mining.py` | Synthetic association rules | Support, confidence, lift |
| CMPE 255 | Topic accuracy | Learning Journey | `backend/learning_profile.py` | Deterministic graded-answer aggregation | Correct / graded count |
| CMPE 256 | TF-IDF and cosine similarity | Ask StudyFlow, citations, Algorithm Lab | `backend/retrieval.py`, `backend/interactive_lab.py` | Retrieval and ranking | Query relevance, Recall@K where labeled ground truth is available |
| CMPE 256 | Content-Based Filtering | Learning resources and Lab | `backend/intelligence.py`, `legacy_research/studyflow/recommend.py` | Content ranking | Synthetic holdout ranking metrics |
| CMPE 256 | Collaborative SVD | Learning resources when sufficient valid interactions, Lab | `backend/intelligence.py`, `backend/interactive_lab.py` | Conditional same-catalog model | Synthetic held-out ranking |
| CMPE 256 | Hybrid | Learning resources, Lab | `backend/intelligence.py`, `backend/interactive_lab.py` | Multi-signal ranking | Synthetic baseline and ablation studies |
| CMPE 256 | Next Best Action | Study Planner and Lab | `backend/dashboard_service.py` | Deterministic scheduling and explainable heuristics | Capacity and ranking tests |
| Both | Learning progress | Learning Journey charts | `frontend/src/StudyFlow.jsx` | Descriptive analysis | Previous 2 vs latest 2 attempts |
| Both | Contextual tutor | Algorithm Lab | `backend/context_tutor.py` | Local deterministic, optional unverified Ollama | Grounded context checks and offline fallback |

Course lecture content and grading requirements should be checked against the instructor's latest instructions before submission. An algorithm used only in the Lab is not presented as a deployed live academic predictor.
