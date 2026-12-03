# AI Phishing & Spam Detection System

An experimental machine-learning cybersecurity project combining email spam classification, URL phishing detection, and an interactive Streamlit dashboard.

## 1. Project Overview

This project implements two separate machine-learning detection pipelines:

- **Email Spam Detection:** Classifies email messages as spam or ham using TF-IDF and Logistic Regression.
- **URL Phishing Detection:** Identifies potentially phishing URLs using lexical and structural URL features with Logistic Regression.

The application provides an interactive dashboard for submitting email text and URLs and viewing prediction probabilities.

**Important distinction:** The email model is a spam classifier, not a dedicated phishing-email detector. The URL model performs phishing classification using URL characteristics.

## Dataset and evaluation caveats

The email dataset currently documented for this project is derived from SpamAssassin and uses **spam (1) versus ham (0)** labels. Spam is not synonymous with phishing. Therefore, metrics from this dataset must be reported as spam-classification results and must not be presented as evidence that the email model detects phishing emails.

The URL classifier is a separate task and requires its own clearly documented, labelled URL dataset. Record the source, collection date, label definition, deduplication method and train/test split. Keep near-duplicate URLs out of both sides of the split where possible; otherwise evaluation can overstate generalisation. Do not treat a URL's lexical features as proof that a site is malicious or safe.

## Safe-use and scope

- This is an experimental portfolio project, not a production email gateway or browser protection service.
- Predictions are risk signals for human review, not definitive verdicts.
- Do not submit real confidential email, credentials, personal data or internal URLs to an untrusted deployment.
- Do not automatically open or visit submitted URLs as part of analysis.
- Report email-spam and URL-phishing evaluation separately; do not combine their metrics into one accuracy figure.
