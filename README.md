# Sentiment Analysis Web Application

This web application uses machine learning models to analyze the sentiment of text input. The models are trained using Random Forest, Naive Bayes, and SVM algorithms, with the best performing model automatically selected.

## 📁 Files Overview

- **`app.py`** - Main Flask web application
- **`templates/index.html`** - Web interface for the application
- **`best_sentiment_model.obj`** - Trained machine learning model (SVM)
- **`tfidf_vectorizer.obj`** - TF-IDF vectorizer for text preprocessing
- **`evaluation.ipynb`** - Jupyter notebook used to train and evaluate the models
- **`requirements.txt`** - Python dependencies
- **`start_app.bat`** - Windows batch file to start the application

## 🚀 How to Run

### Option 1: Using the Batch File (Recommended for Windows)
1. Double-click `start_app.bat`
2. The application will start automatically
3. Open your web browser and go to `http://localhost:5000`

### Option 2: Using Command Line
1. Open Command Prompt or PowerShell
2. Navigate to the project directory:
   ```
   cd "C:\Users\Joshua Ean\Downloads\datasets"
   ```
3. Run the application:
   ```
   python app.py
   ```
4. Open your web browser and go to `http://localhost:5000`

## 🌐 Using the Web Interface

1. **Enter Text**: Type or paste text into the large text area
2. **Analyze**: Click the "🔍 Analyze Sentiment" button
3. **View Results**: See the predicted sentiment, confidence level, and probability distribution
4. **Try Examples**: Use the example buttons to test with pre-loaded text samples

## 📊 Features

### Web Interface Features:
- Real-time sentiment analysis
- Confidence scores and probability distributions
- Example texts (including Bikol language samples)
- Responsive design for desktop and mobile
- Visual probability bars

### API Endpoints:
- **`POST /analyze`** - Analyze single text
  ```json
  {"text": "I am happy today!"}
  ```
- **`POST /batch_analyze`** - Analyze multiple texts
  ```json
  {"texts": ["Happy text", "Sad text", "Neutral text"]}
  ```
- **`GET /model_info`** - Get model information
- **`GET /health`** - Health check endpoint

## 🎯 Model Information

- **Model Type**: Support Vector Machine (SVM)
- **Feature Extraction**: TF-IDF Vectorization
- **Supported Classes**: Positive, Negative, Neutral
- **F1 Score**: ~0.680
- **Accuracy**: ~0.696

## 🛠️ API Usage Examples

### Using curl:
```bash
# Single text analysis
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{"text": "I am really happy today!"}'

# Batch analysis
curl -X POST http://localhost:5000/batch_analyze \
  -H "Content-Type: application/json" \
  -d '{"texts": ["Happy text", "Sad text"]}'
```

### Using Python requests:
```python
import requests

# Single analysis
response = requests.post('http://localhost:5000/analyze', 
                        json={'text': 'I love this product!'})
result = response.json()
print(f"Sentiment: {result['prediction']}")
print(f"Confidence: {result['confidence']:.2%}")

# Batch analysis
response = requests.post('http://localhost:5000/batch_analyze',
                        json={'texts': ['Great!', 'Terrible!', 'Okay.']})
results = response.json()
for item in results['results']:
    print(f"'{item['text']}' -> {item['prediction']}")
```

## 🔧 Troubleshooting

### If the model files are not found:
1. Make sure you've run the `evaluation.ipynb` notebook to completion
2. Check that `best_sentiment_model.obj` and `tfidf_vectorizer.obj` exist in the same directory as `app.py`
3. If files have different names, update the paths in `app.py`

### If you get import errors:
1. Install required packages:
   ```
   pip install Flask scikit-learn joblib numpy pandas
   ```

### If the web page doesn't load:
1. Make sure the Flask server is running (check the console output)
2. Try accessing `http://127.0.0.1:5000` instead of `localhost`
3. Check if port 5000 is available

## 📝 Supported Languages

The model has been trained on:
- English text
- Bikol language text
- Mixed language content

## 🎨 Example Texts to Try

- **Positive**: "I am absolutely thrilled about this opportunity!"
- **Negative**: "This is really disappointing and frustrating."
- **Neutral**: "The weather today is okay, nothing special."
- **Bikol Positive**: "magayon na ramrag kaninyo ngamin"
- **Bikol Negative**: "amo adi napagngayo ngayo ko"

---

## 📞 Support

If you encounter any issues, check that:
1. All required files are present
2. Python dependencies are installed
3. The model files were generated successfully from the evaluation notebook
4. Port 5000 is not being used by another application
