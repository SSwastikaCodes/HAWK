from flask import Flask, render_template, request
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
import pickle
import os

app = Flask(__name__)

# Paths to model and tokenizer
MODEL_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "models", "bomb_detection_model.h5")
TOKENIZER_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "models", "tokenizer.pkl")

# Load model and tokenizer
model = load_model(MODEL_PATH)
with open(TOKENIZER_PATH, "rb") as f:
    tokenizer = pickle.load(f)

# Set max_sequence (same as training)
max_sequence = 100 # replace with the number used in training

def predict_threat(text):
    text = text.lower()
    seq = tokenizer.texts_to_sequences([text])
    padded = pad_sequences(seq, maxlen=max_sequence, padding='post')
    pred = model.predict(padded)[0][0]
    label = "Threat" if pred >= 0.5 else "Safe"
    return label, pred

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    confidence = None
    user_text = ""
    if request.method == "POST":
        user_text = request.form["text"]
        prediction, confidence = predict_threat(user_text)
    return render_template("index.html", prediction=prediction, confidence=confidence, text=user_text)

if __name__ == "__main__":
    app.run(debug=True)
