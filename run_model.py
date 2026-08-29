import os
import sys
import joblib
import warnings
from api.preprocess import preprocess_text

warnings.filterwarnings('ignore')

def main():
    if len(sys.argv) > 1:
        comment = sys.argv[1]
    else:
        print("ERROR: Please provide text to predict.")
        return

    try:
        # ระบุ Path ไปยังโฟลเดอร์ api
        base_dir = os.path.dirname(os.path.abspath(__file__))
        model_path = os.path.join(base_dir, 'api', 'model.pkl')
        vec_path = os.path.join(base_dir, 'api', 'vectorizer.pkl')

        model = joblib.load(model_path)
        vectorizer = joblib.load(vec_path)
        
        cleaned_comment = preprocess_text(comment)
        vec_comment = vectorizer.transform([cleaned_comment])
        prediction = model.predict(vec_comment)[0]
        
        print(prediction.upper())
    except Exception as e:
        print(f"ERROR: {str(e)}")

if __name__ == "__main__":
    main()
