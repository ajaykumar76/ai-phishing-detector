import logging

import streamlit as st

from src.detection.email_detector import predict_email
from src.detection.url_detector import predict_url


st.set_page_config(
    page_title="AI Phishing Detector",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ AI Security Detection Dashboard")
st.caption("Experimental machine-learning security analysis")

st.warning(
    "This is an experimental research prototype. "
    "Predictions are indicators, not proof that an email or URL is safe."
)

email_tab, url_tab, about_tab = st.tabs(
    ["Email Spam Detection", "URL Phishing Detection", "About"]
)

with email_tab:
    st.header("Email Spam Detection")
    st.write(
        "Classifies email text as spam or ham. "
        "This model was trained on the SpamAssassin corpus; "
        "it is not a dedicated phishing detector."
    )

    email_text = st.text_area(
        "Paste email text",
        height=220,
        placeholder="Paste the email subject and body here..."
    )

    if st.button("Analyse Email", key="analyse_email"):
        if not email_text.strip():
            st.error("Please enter email text first.")
        else:
            try:
                result = predict_email(email_text)

                if result["prediction"].lower() == "spam":
                    st.error("Classification: SPAM")
                else:
                    st.success("Classification: HAM")

                col1, col2 = st.columns(2)

                col1.metric(
                    "Spam probability",
                    f'{result["spam_probability"]:.2%}'
                )
                col2.metric(
                    "Ham probability",
                    f'{result["ham_probability"]:.2%}'
                )

                st.caption(
                    f'Model: {result["model_type"]} | '
                    f'Purpose: {result["purpose"]}'
                )

            except Exception:
                logging.exception("Email analysis failed")
                st.error("Email analysis failed. Check the application logs for details.")


with url_tab:
    st.header("URL Phishing Detection")
    st.write(
        "Analyses URL characteristics using the experimental "
        "URL phishing classification model."
    )

    url_text = st.text_input(
        "Enter a URL",
        placeholder="https://example.com/login"
    )

    if st.button("Analyse URL", key="analyse_url"):
        if not url_text.strip():
            st.error("Please enter a URL first.")
        else:
            try:
                result = predict_url(url_text)

                if result["is_phishing"]:
                    st.error("Classification: POTENTIAL PHISHING")
                else:
                    st.success("Classification: BENIGN")

                col1, col2 = st.columns(2)

                col1.metric(
                    "Phishing probability",
                    f'{result["phishing_probability"]:.2%}'
                )
                col2.metric(
                    "Decision threshold",
                    f'{result["threshold"]:.2f}'
                )

                st.caption(
                    f'Model: {result["model_type"]} | '
                    f'Purpose: {result["purpose"]}'
                )

                st.info(
                    "The submitted URL was analysed as text. "
                    "The application does not open or visit it."
                )

            except Exception:
                logging.exception("URL analysis failed")
                st.error("URL analysis failed. Check the application logs for details.")


with about_tab:
    st.header("About This Project")

    st.subheader("Email model")
    st.write(
        "A TF-IDF and Logistic Regression classifier trained "
        "on SpamAssassin ham and spam email data."
    )

    st.subheader("URL model")
    st.write(
        "A feature-based Logistic Regression classifier trained "
        "on the URL-Phish Mendeley Version 2 dataset."
    )

    st.subheader("Important limitations")
    st.markdown(
        """
        - A ham prediction does not prove an email is safe.
        - A benign URL prediction does not guarantee a website is safe.
        - The models may produce false positives and false negatives.
        - Dataset performance does not guarantee real-world performance.
        - Do not use this prototype as your only security control.
        """
    )

st.divider()
st.caption("AI Phishing Detector | Experimental cybersecurity portfolio project")
