# Algorithm Guide - Simple English

The Interactive Lab shows actual calculations on bounded datasets. Open `Algorithm Lab -> Interactive Lab`, choose a dataset and algorithm, move a slider and select Run Actual Algorithm. Change a parameter and run again to compare results.

| Algorithm | What it does | Important parameter | What the result means |
|---|---|---|---|
| EDA | Inspects values and missing data before modeling | Feature index, histogram bins | Counts and distributions help explain input data |
| Preprocessing | Handles missing values and scales features | Mean or median, standardize | Shows the cleaned numerical representation |
| K-Means | Forms K groups of similar records | K | Inertia and silhouette describe compactness and separation |
| DBSCAN | Finds dense groups and noise | Epsilon, minimum samples | Cluster count and noise points describe density structure |
| PCA | Compresses numeric features | Number of components | Explained variance tells us how much variation is retained |
| Isolation Forest | Finds unusual patterns | Contamination | Anomaly count is a model output, not proof of bad behavior |
| Random Forest | Predicts labels with many decision trees | Number of trees and tree depth | Held-out F1 and accuracy evaluate this dataset's target |
| Logistic Regression | Fits a linear classification baseline | C | Held-out F1 and accuracy can be compared with other models |
| Apriori | Finds frequent combinations of behavior | Minimum support, confidence and lift | Rules describe association, not causation |
| TF-IDF | Converts documents into weighted word vectors | N-gram size | Rare and specific words receive informative weights |
| Cosine Similarity | Measures how close vectors point | Top K | Ranked relevance, not a correctness probability |
| Content-Based | Finds resources similar to the study goal | Top K | Ranks matching learning resource descriptions |
| Collaborative SVD | Compresses the user-item interaction matrix | Number of factors | Reconstructed values are uncalibrated preference estimates |
| Hybrid | Combines content, collaborative and popularity scores | Component weights | The blended rank can change when weights change |
| Next Best Action | Sorts tasks and assigns available minutes | Urgency, weakness and capacity | Explanations show why study tasks were prioritized |

## Apriori worked example

If the synthetic data has 461 student-week baskets, `dislike` appears in 136, `complete` appears in 230 and both appear in 73:

- Support of `dislike -> complete` = 73 / 461 = 0.1584.
- Confidence = 73 / 136 = 0.5368.
- Lift = (73 / 136) / (230 / 461) = 1.0759.

Lift only slightly above 1 is a weak positive association. The calculation does not prove that disliking a resource causes task completion.

## Key interpretation cautions

- PCA variance is descriptive, not an accuracy percentage.
- Silhouette is undefined if a clustering configuration does not contain enough valid clusters.
- TF-IDF and cosine similarities rank textual overlap but cannot verify factual entailment.
- A high score on synthetic holdout data does not demonstrate production educational performance.
- Hybrid does not automatically outperform popularity, and baselines matter.
