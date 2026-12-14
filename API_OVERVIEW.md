# API Overview

Local FastAPI documentation: `http://127.0.0.1:8000/docs`. Private endpoints require a Bearer token.

| Endpoint | Method | Purpose |
|---|---|---|
| `/api/health` | GET | Health and project description |
| `/api/auth/login` | POST | Login and receive a session token |
| `/api/subjects` | GET / POST | Private subject management |
| `/api/documents` | GET | Uploaded document metadata |
| `/api/tutor/ask` | POST | Subject-scoped grounded question or document search |
| `/api/quiz/start` | POST | Create a correctly sized quiz |
| `/api/quiz/attempts/{id}/submit` | POST | Save and grade an attempt |
| `/api/quiz/attempts/{id}` | GET | Review persisted responses and original citations |
| `/api/quiz/attempts/{id}/evidence` | GET | Additional source reading suggestions after submission |
| `/api/journey` | GET | Quiz history, topic summaries, progress |
| `/api/intelligence/summary` | GET | Graded weak topics, recommendation reasons and trends |
| `/api/planner/plan` | GET | Capacity-aware next actions |
| `/api/planner/availability` | GET / PUT | Weekly study availability |
| `/api/recommendations` | GET | Personalized learning resources |
| `/api/lab/algorithms` | GET | Existing demonstration model list |
| `/api/lab/experiment` | GET | Reproducible baseline academic experiments |
| `/api/lab/interactive/specs` | GET | Available interactive controls and defaults |
| `/api/lab/interactive/run` | POST | Execute an algorithm with parameters and explicit dataset |
| `/api/lab/context-tutor` | POST | Experiment-grounded tutorial response, optional Ollama / official sources |

Example interactive experiment JSON body:

```json
{
  "algorithm": "K-Means",
  "dataset": "synthetic",
  "params": {"k": 4}
}
```

Invalid or unsupported datasets and parameters produce an explicit 422 response. No experiment endpoint modifies saved student academic records.
