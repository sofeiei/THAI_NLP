import os
import sys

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

# Dict เก็บคำที่เพิ่มใหม่พร้อม Label
custom_dictionary = {}

@app.route('/api/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json(force=True, silent=True) or {}
        text = data.get('comment') or data.get('text') or ''
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400

        text_str = str(text).strip()

        # 1. เช็คว่ามีคำที่ผู้ใช้เคยเพิ่มไว้ตรงกับข้อความนี้หรือไม่
        for custom_word, label in custom_dictionary.items():
            if custom_word in text_str:
                return jsonify({
                    'prediction': label.upper(),
                    'result': label.upper()
                }), 200

        # 2. ถ้าไม่มีใน Dict คำใหม่ ให้โมเดล ML ทำนายตามปกติ
        cleaned = preprocess_text(text_str)
        vec = vectorizer.transform([cleaned])
        pred = model.predict(vec)[0]
        
        return jsonify({
            'prediction': str(pred).upper(),
            'result': str(pred).upper()
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/add-data', methods=['POST'])
def add_data():
    try:
        data = request.get_json(force=True, silent=True) or {}
        word = data.get('text', '').strip()
        label = data.get('label', '').strip()

        if not word:
            return jsonify({'error': 'Word is required'}), 400

        # บันทึกคำและ Label ลง Dict
        custom_dictionary[word] = label
        
        return jsonify({
            'message': 'Success',
            'added': {'text': word, 'label': label}
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500