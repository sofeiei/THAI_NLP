import os
import sys

# กำหนดโฟลเดอร์แคชให้ PyThaiNLP ทำงานบน Vercel ได้
os.environ["PYTHAINLP_DATA_DIR"] = "/tmp/pythainlp-data"

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

import joblib
from flask import Flask, request, jsonify
from flask_cors import CORS
from preprocess import preprocess_text

app = Flask(__name__)
CORS(app)

model = joblib.load(os.path.join(CURRENT_DIR, 'model.pkl'))
vectorizer = joblib.load(os.path.join(CURRENT_DIR, 'vectorizer.pkl'))

@app.route('/api/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json(force=True, silent=True) or {}
        # รองรับทั้งคีย์ comment และ text
        text = data.get('comment') or data.get('text') or ''
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
            
        cleaned = preprocess_text(str(text))
        vec = vectorizer.transform([cleaned])
        pred = model.predict(vec)[0]
        
        # ส่งกลับทั้ง prediction และ result เพื่อความสมบูรณ์
        return jsonify({
            'prediction': str(pred).upper(),
            'result': str(pred).upper()
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500
