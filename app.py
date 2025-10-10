import pickle
import streamlit as st
from nltk.corpus import stopwords
import string
from nltk.stem.porter import PorterStemmer
import nltk


nltk.download('punkt')
nltk.download('stopwords')
nltk.download('punkt_tab')

# Load model and vectorizer
vectorize = pickle.load(open('vectorize.pkl', 'rb'))
model = pickle.load(open('model.pkl', 'rb'))

ps = PorterStemmer()

def text_processing(text):
    text = text.lower()
    text = nltk.word_tokenize(text)
    y = []
    for i in text:
        if i.isalnum():
            y.append(i)

    text = y[:]
    y.clear()

    for i in text:
        if i not in stopwords.words('english') and i not in string.punctuation:
            y.append(i)

    text = y[:]
    y.clear()

    for i in text:
        y.append(ps.stem(i))

    return " ".join(y)

st.title("SMS Spam Classifier")

text_message = st.text_area("Enter Your Text Message")

if st.button('Predict'):
    if text_message:
        process_message = text_processing(text_message)
        message_to_vector = vectorize.transform([process_message])
        predict_to_result = model.predict(message_to_vector)[0]

        if predict_to_result == 1:
            st.header('🚨 Spam Message')
        else:
            st.header('✅ Not Spam')
    else:
        st.warning("Please enter a message to predict.")
