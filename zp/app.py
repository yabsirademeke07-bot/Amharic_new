from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import joblib
import os
from datetime import datetime
from utils import normalize_amharic

app = Flask(__name__)
CORS(app)

# 1. ሞዴሉን እና ቬክተራይዘሩን መጫን
def load_assets():
    model_path = 'amharic_news_model.pkl'
    vectorizer_path = 'tfidf_vectorizer.pkl'
    
    if os.path.exists(model_path) and os.path.exists(vectorizer_path):
        model = joblib.load(model_path)
        vectorizer = joblib.load(vectorizer_path)
        return model, vectorizer
    return None, None

model, vectorizer = load_assets()

ETHIOPIAN_CITIES = ["አዲስ አበባ", "ባህር ዳር", "መቀሌ", "ሀዋሳ", "ድሬዳዋ", "ጅማ", "ጎንደር", "ናዝሬት", "ደሴ", "ጅጅጋ", "ጋምቤላ", "አሶሳ"]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/classify', methods=['POST'])
def classify():
    if model is None:
        return jsonify({'error': 'Model assets not found!'}), 500

    data = request.get_json()
    user_text = data.get('text', '')

    if not user_text.strip():
        return jsonify({'error': 'Please enter some text first'}), 400

    # ጽሁፍ ማጽዳት (Normalization)
    cleaned_text = normalize_amharic(user_text)
    
    # ወደ ቁጥር መቀየር እና ትንተና መስራት
    vec = vectorizer.transform([cleaned_text])
    probabilities = model.predict_proba(vec)
    max_prob = probabilities.max()
    
    # ውጤቱን መለየት
    raw_category = model.predict(vec)[0] if max_prob >= 0.50 else "Unknown"
    
    # ውጤቱን ወደ እንግሊዝኛ መቀየር
    category_map = {
        "ፖለቲካ": "Politics",
        "ስፖርት": "Sports",
        "ቢዝነስ": "Business",
        "መዝናኛ": "Entertainment",
        "ዓለም አቀፍ": "International"
    }
    category_en = category_map.get(raw_category, raw_category)

    # ቦታን መለየት
    found_place = "Not Mentioned"
    for city in ETHIOPIAN_CITIES:
        if city in user_text:
            found_place = city 
            break

    return jsonify({
        'category': category_en,
        'confidence': f"{max_prob:.2%}",
        'time': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'place': found_place,
        'recorded_by': "Belaynesh",
        'written_by': "Mastewal",
        'described_by': "Fikre",
        'verified_by': "Yabsra"
    })

if __name__ == '__main__':
    from waitress import serve
    print("Waitress server running on http://127.0.0.1:5000")
    serve(app, host='0.0.0.0', port=5000)