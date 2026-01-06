import streamlit as st
from textblob import TextBlob

# Title of the web app
st.title("😊 Spoorthi's AI Sentiment Analyzer")
#st.write("Type a sentence below to see if it's Positive, Negative, or Neutral.")

# Input box for user
user_input = st.sidebar.text_input("Enter text here:")

# Button to trigger analysis
if st.sidebar.button("Analyze Sentiment"):
    if user_input:
        blob = TextBlob(user_input)

        # 1. Get the Polarity (Positive/Negative) like before
        polarity_score = blob.sentiment.polarity

        # 2. Get the Subjectivity (Fact/Opinion) -- NEW!
        subjectivity_score = blob.sentiment.subjectivity

        # --- Display Sentiment (The Old Part) ---
        st.subheader("1. Sentiment Result") # subheader makes it look neat
        if polarity_score > 0:
            st.success(f"Result: Positive 😊 (Score: {polarity_score:.2f})")
        elif polarity_score < 0:
            st.error(f"Result: Negative 😠 (Score: {polarity_score:.2f})")
        else:
            st.info(f"Result: Neutral 😐 (Score: {polarity_score:.2f})")

        # --- Display Subjectivity (The New Feature) ---
        st.subheader("2. Text Analysis")

        # We use a progress bar because it's a 0 to 1 scale!
        st.write("Subjectivity Score (0=Fact, 1=Opinion):")
        st.progress(subjectivity_score)

        if subjectivity_score > 0.2:
            st.warning(f"This looks like a personal OPINION 🗣️ (Score: {subjectivity_score:.2f})")
        else:
            st.success(f"This looks like a factual STATEMENT 📖 (Score: {subjectivity_score:.2f})")

    else:
        st.warning("Please enter some text first!")