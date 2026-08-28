from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import os

app = Flask(__name__)
CORS(app)

# ระบุ Path ไปยังไฟล์โมเดลที่ Root โฟลเดอร์
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
model_path = os.path.join(BASE_DIR, 'model.pkl')
vec_path = os.path.join(BASE_DIR, 'vectorizer.pkl')

model = joblib.load(model_path)
vectorizer = joblib.load(vec_path)

@app.route('/api/predict', methods=['POST'])
def predict():
    data = request.get_json(force=True)
    text = data.get('text', '')
    
    vec = vectorizer.transform([text])
    pred = model.predict(vec)[0]
    
    return jsonify({'result': str(pred)})
