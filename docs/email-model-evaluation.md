

\# Email Spam Classification Model — Evaluation Report



\## 1. Project Overview



This project implements an experimental machine-learning email classification pipeline using the SpamAssassin Public Mail Corpus.



The classifier distinguishes between:

\- Ham: legitimate email (label 0)

\- Spam: spam email (label 1)



\*\*Important:\*\* Spam classification is not equivalent to phishing detection. The dataset does not provide verified phishing labels.



\## 2. Dataset



\*\*Source:\*\* SpamAssassin Public Mail Corpus



| Dataset stage | Records |

|---|---:|

| Initially extracted ham | 2,500 |

| Initially extracted spam | 500 |

| Original dataset | 3,000 |

| Deduplicated dataset | 2,953 |

| Training dataset | 2,362 |

| Test dataset | 591 |



Class distribution after deduplication:

\- Ham: 2,472

\- Spam: 481



Exact duplicate email texts were removed. No conflicting labels were found among exact duplicate subject/body groups.



The dataset is historical and may not represent modern email threats.



\## 3. Data Processing



The email processing pipeline includes:

\- MIME email parsing.

\- Subject and body extraction.

\- Plain-text and HTML body handling.

\- Character encoding recovery.

\- Parent MIME charset fallback.

\- Targeted malformed embedded MIME recovery.

\- Dataset validation.

\- Duplicate detection and removal.



Parser tests include Turkish encoding recovery and Japanese ISO-2022-JP decoding.



\## 4. Train/Test Methodology



The deduplicated dataset was divided using a stratified 80/20 split.



Configuration:

\- Test size: 20%

\- Random state: 42

\- Stratification: label



Training records: 2,362



Test records: 591



An exact-text overlap check confirmed zero overlap between training and test datasets.



This check does not eliminate possible campaign-level, source-level or temporal leakage.



\## 5. Model Architecture



\*\*Feature extraction:\*\* TF-IDF



Configuration:

\- Maximum features: 50,000

\- N-gram range: (1, 2)

\- Minimum document frequency: 2

\- Sublinear term frequency: enabled



\*\*Classifier:\*\* Logistic Regression



Configuration:

\- Maximum iterations: 1,000

\- Class weighting: balanced

\- Random state: 42



The TF-IDF vectorizer and classifier are saved together as a Scikit-learn pipeline.



\## 6. Model Comparison



Two classifiers were evaluated using the same training and test split.



| Metric | Logistic Regression | Linear SVM |

|---|---:|---:|

| Accuracy | 99.32% | 98.98% |

| Spam precision | 100% | 100% |

| Spam recall | 95.83% | 93.75% |

| False positives | 0 | 0 |

| False negatives | 4 | 6 |



Logistic Regression performed better on this test split and was selected for final evaluation.



This comparison does not establish that it will outperform Linear SVM on other datasets.



\## 7. Threshold Evaluation



A validation split was created from the training dataset.



Validation records: 473



Threshold results:



| Threshold | Precision | Recall | FP | FN |

|---|---:|---:|---:|---:|

| 0.30 | 87.50% | 100% | 11 | 0 |

| 0.40 | 93.75% | 97.40% | 5 | 2 |

| 0.50 | 100% | 97.40% | 0 | 2 |

| 0.60 | 100% | 90.91% | 0 | 7 |

| 0.70 | 100% | 83.12% | 0 | 13 |



A threshold of 0.50 was selected provisionally.



The threshold was selected using validation data, not the held-out test data.



\## 8. Final Held-Out Test Results



The final Logistic Regression model was trained on all 2,362 training records and evaluated on the untouched test set of 591 records.



| Metric | Result |

|---|---:|

| Accuracy | 99.32% |

| Spam precision | 100% |

| Spam recall | 95.83% |

| Spam F1-score | 97.87% |

| True positives | 92 |

| False positives | 0 |

| False negatives | 4 |

| True negatives | 495 |



\### Confusion Matrix



| Actual / Predicted | Ham | Spam |

|---|---:|---:|

| Ham | 495 | 0 |

| Spam | 4 | 92 |



These results describe performance on this particular historical corpus and split. They should not be interpreted as real-world phishing detection performance.



\## 9. Saved Artifacts



Final model:



`artifacts/models/email\_final\_model.joblib`



Final evaluation:



`reports/email\_final\_evaluation.csv`



Model comparison:



`reports/email\_model\_comparison.csv`



Threshold evaluation:



`reports/email\_threshold\_evaluation.csv`



Training and testing data:



\- `data/processed/email\_train.csv`

\- `data/processed/email\_test.csv`



\## 10. Software Testing



Automated tests executed using pytest.



| Test module | Tests |

|---|---:|

| Email detector | 7 |

| Email parser | 6 |

| Total | 13 |



\*\*Result:\*\* 13 passed, 0 failed.



Tests cover prediction output, probability ranges, invalid input handling, MIME charset handling, embedded MIME recovery and multilingual email decoding.



Passing tests demonstrate expected software behaviour, not model effectiveness on unseen real-world threats.



\## 11. Limitations and Future Improvements



Current limitations:

\- SpamAssassin labels represent spam and ham, not verified phishing.

\- The corpus is historical.

\- Exact-text deduplication does not remove all near-duplicate campaigns.

\- Random splitting may not represent future email traffic.

\- No external modern phishing email benchmark has been evaluated.

\- Prediction scores have not been calibrated.

\- No production deployment or real-world operational testing has been performed.



Planned improvements:

1\. Build a separate malicious URL dataset.

2\. Implement lexical URL feature extraction.

3\. Compare URL classification models.

4\. Evaluate domain and temporal leakage.

5\. Add external phishing-specific evaluation data.

6\. Integrate email and URL analysis into a Streamlit dashboard.

7\. Add explainable detection indicators and clear uncertainty warnings.



\## 12. Conclusion



The project successfully implements and tests an experimental email spam classification pipeline using TF-IDF and Logistic Regression.



The model achieved 99.32% accuracy and 95.83% spam recall on a held-out SpamAssassin test split.



The current implementation is a research and portfolio prototype. It is not a production-ready phishing detection system.
