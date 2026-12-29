# CareInsight — AI Healthcare Decision-Support Learning Demo

A small Flask application demonstrating how a machine-learning classifier can map selected example symptoms to broad **synthetic symptom patterns**.

## Features
- Responsive symptom-selection interface
- Decision Tree classifier using scikit-learn
- Pandas-based training data
- Flask backend and server-rendered HTML
- Clear educational and medical-safety disclaimer

## Technology
Python, Flask, Pandas, scikit-learn, HTML, CSS.

## Run locally
1. Create and activate a virtual environment.
2. Install dependencies:
   `pip install -r requirements.txt`
3. Start the app:
   `python app.py`
4. Open http://127.0.0.1:5000

## Important limitation
The included dataset is tiny and synthetic, created only to demonstrate a machine-learning workflow. The output is **not a diagnosis, medical advice, or a treatment recommendation**. The model is not clinically validated and must never be used to make real healthcare decisions. Do not enter personal or patient-identifying information.

## Project structure
```
app.py
templates/
  index.html
static/
  style.css
requirements.txt
README.md
.gitignore
```

## Future learning improvements
- Replace synthetic examples only with properly licensed, clinically reviewed datasets.
- Add documented evaluation using a held-out test set.
- Add privacy, security, and clinical governance reviews before any real-world use.
