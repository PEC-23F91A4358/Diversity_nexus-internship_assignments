
import streamlit as st
import joblib

# Load saved files
model = joblib.load("models/sentiment_model.pkl")
tfidf = joblib.load("models/tfidf_vectorizer.pkl")

# Application title
st.title("Movie Review Sentiment Classification")

st.write("Enter a movie review to predict its sentiment.")

# Text input
review = st.text_area("Enter your movie review:")

# Prediction button
if st.button("Analyze Review"):

    if review.strip():

        # Convert text into numerical features
        review_tfidf = tfidf.transform([review])

        # Predict sentiment
        prediction = model.predict(review_tfidf)[0]

        st.subheader("Prediction:")

        if prediction == "positive":
            st.success("Positive Review 😊")
        else:
            st.error("Negative Review")

    else:
        st.warning("Please enter a movie review.")
