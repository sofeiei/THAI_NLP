import os
import sys

# 1. บังคับให้ PyThaiNLP เก็บไฟล์แคช/คลังคำใน /tmp (โฟลเดอร์เดียวที่ Vercel ยอมให้เขียนไฟล์)
os.environ["PYTHAINLP_DATA_DIR"] = "/tmp/pythainlp-data"

# 2. เพิ่ม Path ของโฟลเดอร์ api
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

import joblib
from flask import Flask, request, jsonify
from flask_cors import CORS
from preprocess import preprocess_text

app = Flask(__name__)
CORS(app)

model_path = os.path.join(CURRENT_DIR, 'model.pkl')
vec_path = os.path.join(CURRENT_DIR, 'vectorizer.pkl')

model = joblib.load(model_path)
vectorizer = joblib.load(vec_path)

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
