# Chapter 8: Results and Discussion

## 8.1 Training Results
After training, the project records evaluation metrics in `artifacts/metadata.json`. These metrics provide a baseline understanding of model performance on the hold-out test set.

Typical reported metrics include:

- Accuracy: overall correctness rate
- Precision (Approved=Y): correctness among predicted approvals
- Recall (Approved=Y): coverage of true approvals

## 8.2 Interpretation of Probability Output
The API returns `probability_approved`, which is the model’s estimated probability for the Approved class (Y). In the UI, this is shown as a percentage:

- Example: 0.8147 → 81.5%

Important:
- A probability is not a guarantee. It reflects confidence learned from historical patterns.
- Production systems often use thresholds tuned to business goals (e.g., stricter thresholds for approval).

## 8.3 Error Sources and Practical Considerations
Possible causes of errors or reduced performance:

- Dataset bias (historical decisions may reflect policy changes or social bias)
- Missing or noisy features
- Limited dataset size
- Label meaning (approval decision may not directly correspond to repayment)

## 8.4 Operational Discussion
This project demonstrates:

- A consistent training/inference pipeline
- Artifact-based deployment
- Simple local serving

For production adoption, organizations usually add:

- model monitoring and drift detection
- audit logs for decisions
- retraining schedules and versioning
- input validation rules and policy checks

