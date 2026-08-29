import os
import joblib
from flask import Flask, request, jsonify
from flask_cors import CORS
from preprocess import preprocess_text

app = Flask(__name__)
CORS(app)

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
model = joblib.load(os.path.join(CURRENT_DIR, 'model.pkl'))
vectorizer = joblib.load(os.path.join(CURRENT_DIR, 'vectorizer.pkl'))

@app.route('/api/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json(force=True)
        text = data.get('text', '')
        if not text:
            return jsonify({'error': 'No text provided'}), 400
            
        cleaned = preprocess_text(text)
        vec = vectorizer.transform([cleaned])
        pred = model.predict(vec)[0]
        
        return jsonify({'result': str(pred)})
    except Exception as e:
        return jsonify({'error': str(e)}), 500
