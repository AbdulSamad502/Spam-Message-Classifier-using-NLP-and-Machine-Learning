# 📩 Spam Message Classifier

A Machine Learning project that classifies messages as **Spam** or **Not Spam (Ham)** using Natural Language Processing (NLP).

---

## 🚀 Features

- TF-IDF Vectorization
- Multiple ML Models Tested
- Best Model: LinearSVC
- Streamlit Web App for real-time prediction

---

## 🧠 Model Performance

| Model | Accuracy | Precision | Recall |
|------|---------|----------|--------|
| LinearSVC | 97.7% | 97.5% | 85.5% |

---

## 🛠️ Tech Stack

- Python
- Scikit-learn
- Streamlit
- NLP (TF-IDF)

---

## 📂 Project Structure
project/
│
├── app.py
├── model.pkl
├── vectorizer.pkl
├── spam_classifier.ipynb
├── requirements.txt
└── README.md


---

## ▶️ Run Locally

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
pip install -r requirements.txt
streamlit run app.py

🌐 Deployment

Deployed using Streamlit Cloud.

📌 Example

Input:
"Congratulations! You won a free lottery!"

Output:
🚨 Spam Message

👨‍💻 Author

Abdul Samad


---

# 🚀 Deployment Steps (IMPORTANT)

## 🌐 Streamlit Cloud (recommended)

1. Push repo to GitHub  
2. Go to: https://streamlit.io/cloud  
3. Connect GitHub  
4. Select repo  
5. Choose:
```text
app.py
