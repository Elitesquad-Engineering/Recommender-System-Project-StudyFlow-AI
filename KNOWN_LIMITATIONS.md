# Known Limitations

- Full Vite build and browser-level testing were not performed in the package creation environment. The revised JSX parsed successfully, but Windows verification is still required.
- Algorithm Lab experiments are academic demonstrations. Models in the Lab are not automatically deployed to live student profiles or scheduling.
- The default synthetic classification proxy is derived from fictional academic activity. Do not interpret it as a validated real-world risk predictor.
- OULAD sample contains historical course enrolments, not students with active StudyFlow accounts. It is an educational dataset only.
- Coursera metadata contains courses, not student-item feedback. Collaborative SVD and Hybrid are intentionally unavailable for that dataset.
- TF-IDF cosine scores indicate lexical relevance, not a probability of correctness. Suggested citations require human verification.
- Quiz score trend comparisons are descriptive and cannot prove the system caused improved performance. Different quiz difficulties can make comparisons misleading.
- Algorithm Tutor's default mode uses deterministic contextual explanations. Optional local Ollama output may contain errors and should be verified. Trusted internet retrieval may fail when offline.
- Free documentation retrieval only uses allowlisted official sites. General web search is not implemented.
- The v1.5 charts use simple built-in SVG. They display only graded quiz activity and evaluated topics.
- Authenticated local single-computer use is the target deployment. The application is not hardened for public hosting or multi-tenant production deployment.
- First-time dependencies require internet access even though ordinary use remains offline-capable.
- Complete PDF, PPTX, course rubric mapping was not exhaustively validated against every syllabus slide during this release.
