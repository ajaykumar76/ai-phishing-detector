# Dataset Source Register

## 1. Email Dataset

### SpamAssassin Public Mail Corpus
Purpose: Initial email classification research.
Labels: Spam and Ham.
Limitation: Spam does not necessarily mean phishing.
Source: https://spamassassin.apache.org/old/publiccorpus/

## 2. URL Dataset

### PhishTank
Purpose: Verified phishing URL samples.
Labels: Phishing.
Source: https://www.phishtank.org/developer_info.php

### URLhaus
Purpose: Malware distribution URL intelligence.
Labels: Malware distribution, NOT automatically phishing.
Source: https://urlhaus.abuse.ch/api/

### Tranco
Purpose: Popular-domain baseline candidates.
Labels: Candidate benign domains, not guaranteed safe URLs.
Source: https://tranco-list.eu/

## 3. Data Quality Rules

- Record dataset source and retrieval date.
- Preserve original labels.
- Remove exact duplicates.
- Avoid train/test leakage.
- Do not automatically equate spam with phishing.
- Do not automatically equate malware URLs with phishing.
- Treat popular domains as candidate benign samples, not verified safe websites.
- Never open suspicious URLs during dataset processing.
- Record dataset licensing and usage restrictions before redistribution.

## 4. Project Limitations

Dataset labels may be incomplete, outdated or noisy.
A website can change its behaviour after collection.
Model predictions are not proof of malicious activity.
