from flask import Flask, request, jsonify, render_template
import tensorflow as tf
import pickle
from tensorflow.keras.preprocessing.sequence import pad_sequences
import os

app = Flask(__name__)

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, os.pardir))  # DL/RNN

# Model files are stored in ../model/ (relative to this app folder)
MODEL_PATH = os.path.join(PROJECT_ROOT, 'model', 'model.h5')
TOKENIZER_PATH = os.path.join(PROJECT_ROOT, 'model', 'tokenizer.pkl')

# Load model
model = tf.keras.models.load_model(MODEL_PATH)

with open(TOKENIZER_PATH, 'rb') as f:
    tokenizer = pickle.load(f)

# ✅ FIXED: use templates folder
@app.route('/')
def home():
    return render_template('index.html')

# Prediction API
@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    message = data.get('message')

    if not message:
        return jsonify({'result': 'Enter message', 'confidence': 0})

    seq = tokenizer.texts_to_sequences([message])
    padded = pad_sequences(seq, maxlen=100)

    pred = model.predict(padded)[0][0]
    result = "Spam" if pred > 0.5 else "Ham"

    return jsonify({
        'result': result,
        'confidence': round(float(pred) * 100, 2)
    })

if __name__ == '__main__':
    app.run(debug=True)