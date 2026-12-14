# Dataset Guide

## Synthetic StudyFlow data

The default Algorithm Lab uses fictional records generated with seed 42. The baseline Apriori demonstration contains 48 students and 461 student-week baskets. A student can contribute multiple weeks, so support uses 461 as its denominator.

## Historical OULAD sample

Source: Open University Learning Analytics Dataset (OULAD), original `studentInfo.csv`, provided by the project team. We selected 1,500 course enrolments using `sample(n=1500, random_state=42)`. The bundled file `academic/data/OULAD_studentInfo_1500_sample.csv` keeps course module, presentation, education, previous attempts, credits and historical final result. Direct user identifiers and demographic protected-feature columns were not included in this sample.

For interactive Data Mining experiments, classification uses academic pre-outcome information such as previous attempts and studied credits. The historical final result is the outcome label. It is not a prediction for the live StudyFlow user. A single original learner could have more than one enrolment.

The complete original OULAD archive is not included in this package. To run the existing OULAD academic notebooks against the full original data, extract `studentInfo.csv`, `studentVle.csv`, `vle.csv`, `studentAssessment.csv`, `assessments.csv` and the other original CSVs into `academic/data/OULAD/`. Read `academic/README.md` for the supported 400-enrolment research runner and day-56 feature cutoff.

Historical academic data may have selection bias and limitations. Do not present a sample result as a validated prediction for current students.

## Coursera metadata

Source: provided `academic/data/Coursera.csv`, with fields including Course Name, University, Difficulty Level, Course Rating, Course URL, Course Description and Skills. The interactive content Lab uses the first 500 metadata rows to keep computation bounded. No student behavior is present, so collaborative or hybrid evaluation is not available on that dataset.

No real student identity is matched between OULAD, Coursera and StudyFlow.

## Academic integrity

The notebooks and interactive labs label provenance, keep a reproducible seed and report real calculated metrics. New course data is not silently replaced with fictional data. More Kaggle downloads are not needed for the included demonstration.
