import os

print("Current working directory:", os.getcwd())
print("Files in current directory:")
for file in os.listdir('.'):
    print(f"  - {file}")

# Check specifically for model files
model_files = ['best_sentiment_model.obj', 'tfidf_vectorizer.obj']
for file in model_files:
    if os.path.exists(file):
        print(f"✅ {file} exists (size: {os.path.getsize(file)} bytes)")
    else:
        print(f"❌ {file} not found")
