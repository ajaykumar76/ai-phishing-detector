# AI Phishing & Spam Detection System

An experimental machine-learning cybersecurity project combining email spam classification, URL phishing detection, and an interactive Streamlit dashboard.

## 1. Project Overview

This project implements two separate machine-learning detection pipelines:

- **Email Spam Detection:** Classifies email messages as spam or ham using TF-IDF and Logistic Regression.
- **URL Phishing Detection:** Identifies potentially phishing URLs using lexical and structural URL features with Logistic Regression.

The application provides an interactive dashboard for submitting email text and URLs and viewing prediction probabilities.

**Important distinction:** The email model is a spam classifier, not a dedicated phishing-email detector. The URL model performs phishing classification using URL characteristics.
