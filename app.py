import streamlit as st
import pickle

# Load saved files
tfidf = pickle.load(open('vectorizer.pkl', 'rb'))
model = pickle.load(open('model.pkl', 'rb'))

# App title
st.title("Spam Message Classifier 📩")

st.write("Enter a message below to check whether it is Spam or Not Spam.")

# User input
input_text = st.text_area("Enter your message")

# Predict button
if st.button("Predict"):
    
    if input_text.strip() == "":
        st.warning("Please enter a message!")
    
    else:
        # Transform input
        vector_input = tfidf.transform([input_text])
        
        # Prediction
        result = model.predict(vector_input)[0]
        
        # Output
        if result == 1:
            st.error("🚨 Spam Message")
        else:
            st.success("✅ Not Spam")