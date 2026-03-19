"""import streamlit as st
import pickle

from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences

# Load Model
model = load_model("lstm_sentiment_model.h5")

# Load Tokenizer
tokenizer = pickle.load(open("tokenizer.pkl","rb"))

st.title("🎬 Movie Review Sentiment Analyzer")

review = st.text_area("Enter your movie review")

if st.button("Predict Sentiment"):

    seq = tokenizer.texts_to_sequences([review])

    padded = pad_sequences(seq,maxlen=200)

    prediction = model.predict(padded)

    if prediction[0][0] > 0.5:
        st.success("Positive Review 😀")
    else:
        st.error("Negative Review 😡") 
        """

import streamlit as st
import pickle
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences

# Load model
model = load_model("lstm_sentiment_model.h5")

# Load tokenizer
tokenizer = pickle.load(open("tokenizer.pkl","rb"))

st.title("🎬 AI Movie Review Sentiment Analyzer")

st.write(
"""
This AI model predicts whether a movie review is **Positive or Negative**
using a Deep Learning **LSTM model**.
"""
)

review = st.text_area("✍️ Enter your movie review here:")

if st.button("🔍 Analyze Sentiment"):

    seq = tokenizer.texts_to_sequences([review])
    padded = pad_sequences(seq, maxlen=200)

    prediction = model.predict(padded)[0][0]

    if prediction > 0.5:
        st.success("😊 Positive Review")
    else:
        st.error("😡 Negative Review")

    st.write("### Prediction Confidence")
    st.progress(float(prediction))
    st.write(f"Confidence Score: {prediction:.2f}")

    st.sidebar.title("About Project")

    st.sidebar.write(
       """
This Project Uses a Deep Learning LSTM Model!! trained on the **IMDB Movie Reviews Dataset **

Model Type : LSTM
FrameWork : Tensorflow 
Dataset Size : 50,000 reviews 
"""
  )
    
    st.write("-> Try example reviews <-")
    col1 ,  col2 = st.columns(2)

    with col1:
        if st.button("Positive Example"):
            review = "This movie was absolutely amazing and the acting was fantastic !! "

            if st.button("Negative Example"):
                review = "This movie was boring and a complete waste of time."

                import pandas as pd 

                confidence = float(prediction)
                chart_data=pd.DataFrame({
                    'Sentiment':["Positive","Negative"],
                    "Score":[1-confidence,confidence]
                })

                st.bar_chart(chart_data.set_index("Sentiment"))