from flask import Flask, render_template, request, jsonify
import joblib
import os
import numpy as np
from datetime import datetime

app = Flask(__name__)



# Global variables to store loaded models
models = {}
vectorizer = None
class_names = None

def load_models():
    """Load NaiveBayes, RandomForest, and SVM models and the vectorizer"""
    global models, vectorizer, class_names
    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        ml_sentiment_dir = r"C:\Users\Joshua Ean\Downloads\datasets\ML_Sentiment_App"
        print(f"🔍 Script directory: {script_dir}")
        print(f"🎯 Looking for models in: {ml_sentiment_dir}")

        # Model filenames
        model_files = {
            'NaiveBayes': 'NaiveBayes_model.obj',
            'RandomForest': 'RandomForest_model.obj',
            'SVM': 'SVM_model.obj',
        }
        vectorizer_file = 'fitted_vectorizer.obj'

        # Load vectorizer
        vectorizer_path = os.path.join(ml_sentiment_dir, vectorizer_file)
        if not os.path.exists(vectorizer_path):
            raise FileNotFoundError(f"Vectorizer file not found: {vectorizer_path}")
        print(f"📥 Loading vectorizer from: {vectorizer_path}")
        vectorizer = joblib.load(vectorizer_path)

        # Load all models
        for model_name, model_file in model_files.items():
            model_path = os.path.join(ml_sentiment_dir, model_file)
            if not os.path.exists(model_path):
                raise FileNotFoundError(f"Model file not found: {model_path}")
            print(f"📥 Loading {model_name} from: {model_path}")
            models[model_name] = joblib.load(model_path)

        # Assume all models have the same classes
        class_names = next(iter(models.values())).classes_

        print(f"✅ All models loaded successfully!")
        print(f"✅ Available classes: {class_names}")
        print(f"✅ Vocabulary size: {len(vectorizer.vocabulary_)}")
        return True
    except Exception as e:
        print(f"❌ Error loading models: {str(e)}")
        print(f"❌ Current working directory: {os.getcwd()}")
        return False

def predict_sentiment_all_models(text):
    """Predict sentiment for a given text using all models"""
    if not models or vectorizer is None:
        return None
    try:
        text_vectorized = vectorizer.transform([text])
        results = {}
        for model_name, mdl in models.items():
            try:
                prediction = mdl.predict(text_vectorized)[0]
                probabilities = mdl.predict_proba(text_vectorized)[0]
                confidence = max(probabilities)
                prob_dist = {class_names[i]: float(probabilities[i]) for i in range(len(class_names))}
                results[model_name] = {
                    'prediction': prediction,
                    'confidence': float(confidence),
                    'probability_distribution': prob_dist
                }
            except Exception as e:
                results[model_name] = {
                    'error': f'Prediction failed: {str(e)}'
                }
        return results
    except Exception as e:
        print(f"❌ Error during prediction: {str(e)}")
        return None

@app.route('/')
def home():
    """Home page with sentiment analysis form"""
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    """Analyze sentiment of submitted text using all models"""
    try:
        data = request.get_json()
        text = data.get('text', '').strip()
        if not text:
            return jsonify({'error': 'Please provide text to analyze'}), 400
        results = predict_sentiment_all_models(text)
        if results is None:
            return jsonify({'error': 'Model prediction failed'}), 500
        response = {
            'text': text,
            'results': results,
            'timestamp': datetime.now().isoformat(),
            'status': 'success'
        }
        return jsonify(response)
    except Exception as e:
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500
if __name__ == '__main__':
    print("🚀 Starting Sentiment Analysis Web App...")
    if load_models():
        print("✅ All models loaded successfully!")
        print("🌐 Starting Flask server...")
        app.run(debug=True, host='0.0.0.0', port=5000)
    else:
        print("❌ Failed to load models. Please ensure all .obj files are in the directory.")
        print("Required files:")
        print("- NaiveBayes_model.obj")
        print("- RandomForest_model.obj")
        print("- SVM_model.obj")
        print("- tfidf_vectorizer.obj")
