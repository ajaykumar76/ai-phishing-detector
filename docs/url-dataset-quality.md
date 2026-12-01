# URL Dataset Quality Notes

## Dataset
URL-Phish ? Mendeley Data, Version 2

## Cleaned dataset
- Records: 114,972
- Unique URLs: 114,972
- Duplicate URLs removed: 1,369
- Mixed-label hostname records held separately: 259
- Eligible unique hostnames: 103,003
- Benign records: 98,623
- Phishing records: 16,349

## Missing TLD values
- Total missing TLD values: 14
- IP-address URLs: 13
- Non-IP URL: 1

## Feature extraction anomaly
URL: https://www.ucatolica.edu.coeasyweb/

Observed values:
- hostname: www.ucatolica.edu.coeasyweb
- dom: coeasyweb
- tld: missing
- is_ip: 0
- subdom_cnt: 3
- label: 0

Assessment:
The domain/TLD extraction appears inconsistent for this record.
The original values are retained without manual correction.
This record should be treated as a data-quality limitation.

## Duplicate and overlap handling
- Exact duplicate URLs were removed, keeping the first occurrence.
- Records from the three mixed-label full hostnames were separated
  into url_mixed_hostname_review.csv.
- Mixed-label records are retained for separate analysis.

## Important limitations
- Benign labels represent the dataset's supplied labels, not a
  guarantee that a URL is safe.
- Dataset labels and features have not been independently verified.
- Hostname-based evaluation does not prove generalisation to
  unseen registrable domains or hosting providers.
