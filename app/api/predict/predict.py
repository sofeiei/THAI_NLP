from http.server import BaseHTTPRequestHandler
import json
import pickle
import os

# โหลดโมเดล (อ่านพาธไฟล์ให้ถูกต้อง)
current_dir = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(current_dir, '../model.pkl'), 'rb') as f:
    model = pickle.load(f)
with open(os.path.join(current_dir, '../vectorizer.pkl'), 'rb') as f:
    vectorizer = pickle.load(f)

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        body = json.loads(post_data)
        
        text = body.get('text', '')
        
        # ทำการแปลง Vector และ Predict
        vec = vectorizer.transform([text])
        prediction = model.predict(vec)[0]
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        
        response = {'result': str(prediction)}
        self.wfile.write(json.dumps(response).encode('utf-8'))
