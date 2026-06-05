import streamlit as st
import joblib

model = joblib.load("sentiment_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")

st.title("🎬 Movie Review Sentiment Analyzer")

review = st.text_area("Enter your movie review here:")

if st.button("Analyze Sentiment"):
    if review.strip() != "":
        X = vectorizer.transform([review])
        prediction = model.predict(X)[0]
        prob = model.predict_proba(X)[0]

        if prediction == 1:
            st.success(f"✅ Positive Review (Confidence: {prob[1]:.2f})")
        else:
            st.error(f"❌ Negative Review (Confidence: {prob[0]:.2f})")
    else:
        st.warning("Please enter a review before analyzing.")
