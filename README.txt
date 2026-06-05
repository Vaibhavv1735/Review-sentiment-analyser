Movie Review Sentiment Analysis

# Project Overview
This project is a sentiment analysis application that classifies IMDB movie reviews as Positive or Negative. 
It uses a TF-IDF vectorizer and a Logistic Regression model trained on the IMDB dataset. 
The project also includes a Streamlit app for real-time predictions.

# Folder Contents
- app.py                  → Streamlit application for user interaction
- Project1.ipynb          → Jupyter notebook containing data preprocessing, model training, and evaluation
- sentiment_model.pkl     → Trained Logistic Regression model
- tfidf_vectorizer.pkl    → TF-IDF vectorizer used for feature extraction
- requirements.txt        → Required Python packages for running the project
- README.txt              → This file

# How to Run
1. Make sure Python 3.x is installed.
2. Install required packages:  pip install -r requirements.txt
3. Run the Streamlit app:  streamlit run app.py
4. Your browser will automatically open the app at: `http://localhost:8501`
5. Enter a movie review in the text box and click **Analyze Sentiment** to see the result.

# Notes
- The model predicts two classes: `Positive ` and `Negative `.
- Confidence scores are shown alongside predictions.
- Ensure `sentiment_model.pkl` and `tfidf_vectorizer.pkl` are in the same folder as `app.py`.



