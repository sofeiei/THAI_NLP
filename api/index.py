import os
import joblib
from flask import Flask, request, jsonify
from flask_cors import CORS
from pythainlp import word_tokenize  # ต้อง import ถ้าตอนเทรนใช้ pythainlp

app = Flask(__name__)
CORS(app)

# ระบุ Path ไปยัง Root โฟลเดอร์
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model_path = os.path.join(BASE_DIR, 'model.pkl')
vec_path = os.path.join(BASE_DIR, 'vectorizer.pkl')

model = joblib.load(model_path)
vectorizer = joblib.load(vec_path)

@app.route('/api/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json(force=True)
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
            
        vec = vectorizer.transform([text])
        pred = model.predict(vec)[0]
        
        return jsonify({'result': str(pred)})
    except Exception as e:
        return jsonify({'error': str(e)}), 500
