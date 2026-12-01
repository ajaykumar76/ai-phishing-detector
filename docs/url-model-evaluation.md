\# URL Phishing Detection Model — Evaluation Report



\## 1. Model Overview



\- \*\*Dataset:\*\* URL-Phish, Mendeley Data, Version 2

\- \*\*Model:\*\* Logistic Regression

\- \*\*Feature scaling:\*\* StandardScaler

\- \*\*Class weighting:\*\* Balanced

\- \*\*Training records:\*\* 91,977

\- \*\*Input features:\*\* 22 numerical URL features

\- \*\*Classification threshold:\*\* 0.80

\- \*\*Model file:\*\* `artifacts/models/url\_final\_model.joblib`

\- \*\*Configuration:\*\* `config/url\_model\_config.json`



\## 2. Dataset Split



The dataset was cleaned by removing duplicate URLs and excluding records associated with mixed-label hostnames from the primary modelling dataset.



A hostname-grouped split was used to reduce hostname overlap between training and testing.



| Dataset | Records | Benign | Phishing |

|---|---:|---:|---:|

| Training | 91,977 | 78,898 | 13,079 |

| Testing | 22,995 | 19,725 | 3,270 |



There was no hostname or URL overlap between the training and test datasets.



\## 3. Test Results



| Metric | Result |

|---|---:|

| Accuracy | 96.49% |

| Phishing precision | 87.30% |

| Phishing recall | 88.10% |

| Phishing F1-score | 87.70% |

| Specificity | 97.88% |

| False-positive rate | 2.12% |

| False-negative rate | 11.90% |

| Balanced accuracy | 92.99% |

| Matthews correlation coefficient | 0.8565 |



\### Classification Report



| Class | Precision | Recall | F1-score | Support |

|---|---:|---:|---:|---:|

| Benign | 98.02% | 97.88% | 97.95% | 19,725 |

| Phishing | 87.30% | 88.10% | 87.70% | 3,270 |



\### Confusion Matrix



| | Predicted benign | Predicted phishing |

|---|---:|---:|

| Actual benign | 19,306 | 419 |

| Actual phishing | 389 | 2,881 |



\- True negatives: 19,306

\- False positives: 419

\- False negatives: 389

\- True positives: 2,881



\## 4. Threshold Selection



Threshold selection was performed using the validation dataset, not the test dataset.



The threshold of 0.80 achieved the highest validation F1-score among the tested thresholds from 0.10 to 0.90.



Validation results at 0.80:

\- Precision: 86.60%

\- Recall: 84.48%

\- F1-score: 85.53%

\- False positives: 342

\- False negatives: 406



The threshold represents a provisional balance between reducing false alarms and detecting phishing URLs. A different operational objective may require a different threshold.



\## 5. Comparison with the Initial Baseline



| Metric | Initial baseline (0.50) | Selected threshold (0.80) |

|---|---:|---:|

| Accuracy | 92.62% | 96.49% |

| Phishing precision | 66.86% | 87.30% |

| Phishing recall | 95.38% | 88.10% |

| Phishing F1-score | 78.61% | 87.70% |

| False positives | 1,546 | 419 |

| False negatives | 151 | 389 |



The higher threshold substantially reduced false positives but increased false negatives. The model therefore produces fewer false alarms at the cost of missing more phishing URLs.



\## 6. Evaluation Limitations



1\. The test dataset was previously evaluated at the 0.50 threshold before the 0.80 threshold was selected. Consequently, the test results are exploratory and should not be presented as a completely untouched independent benchmark.

2\. The dataset is a collected research dataset, not a representative sample of all URLs encountered on the internet.

3\. Hostname grouping prevents the same full hostname from appearing in both training and test sets, but does not guarantee separation by registrable domain, hosting provider, or phishing campaign.

4\. The dataset contains historical phishing URLs collected between November 2024 and September 2025. Performance on newer phishing campaigns may differ.

5\. The model uses engineered lexical URL features and does not inspect webpage content, redirects, certificates in real time, or website behaviour.

6\. A URL classified as benign is not guaranteed to be safe. A phishing prediction is not proof of malicious activity.

7\. The model has not undergone production security testing or independent external validation.



\## 7. Conclusion



The experimental Logistic Regression URL detector achieved an F1-score of 87.70% for phishing detection at the selected 0.80 threshold on the exploratory held-out test dataset.



The results demonstrate that engineered URL features can support phishing classification. However, the model requires independent external or time-based validation before any claims about real-world effectiveness can be made.



\*\*Project status:\*\* Experimental URL phishing detection model — evaluation documented; production readiness not established.


## 8. Ranking Metrics

The final URL model achieved the following ranking metrics on the exploratory held-out test dataset:

| Metric | Result |
|---|---:|
| ROC-AUC | 0.9848 |
| PR-AUC (Average Precision) | 0.9253 |

ROC-AUC measures the model's ability to rank positive phishing examples above negative benign examples across classification thresholds.

PR-AUC (Average Precision) summarises the precision-recall relationship and is particularly useful for evaluating this imbalanced dataset.

These metrics do not represent classification accuracy. They also inherit the test-set evaluation limitation described in Section 6.
