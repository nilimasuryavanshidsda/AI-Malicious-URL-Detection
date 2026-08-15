# 🛡️ AI-Based Malicious URL Detection System

An AI-powered web application that analyzes URLs and classifies them into **Benign, Phishing, Malware, or Defacement** categories using Machine Learning.

The application provides an easy-to-use Streamlit interface with AI prediction, confidence score, risk assessment, trusted-domain verification, and security explanations.

---

## 🚀 Project Overview

Malicious websites and phishing URLs are major cybersecurity threats. This project uses Machine Learning and URL-based text features to identify potentially harmful URLs before users visit them.

The system uses **TF-IDF feature extraction with Logistic Regression** to classify URLs into four categories:

* ✅ **Benign** — Safe or legitimate URL
* 🎣 **Phishing** — Attempts to steal sensitive information
* 🦠 **Malware** — URL associated with malicious software
* ⚠️ **Defacement** — Compromised or modified website

---

## ✨ Key Features

* 🔍 **URL Scanning** — Analyze a URL instantly
* 🤖 **AI-Based Classification** — Machine Learning powered prediction
* 📊 **Confidence Score** — Shows model prediction confidence
* 🛡️ **Risk Assessment** — Provides a security risk level
* 🌐 **Trusted Domain Verification** — Checks recognized trusted domains
* 🧠 **Explainable Security Analysis** — Provides reasons behind the assessment
* 🔗 **Safe Website Access** — Allows users to open verified/safe websites
* 💻 **Interactive Streamlit Interface**
* ⚡ **Fast URL Prediction**

---

## 🧠 Machine Learning Approach

### 1. Data Preprocessing

The URL dataset is cleaned and prepared for model training.

### 2. Feature Extraction

URLs are converted into numerical features using:

**TF-IDF (Term Frequency–Inverse Document Frequency)**

Character-level features are used because URL structures, characters, domains, paths, and patterns can provide useful signals for malicious URL detection.

### 3. Classification Model

The project uses:

**Logistic Regression**

for multiclass classification.

### 4. Prediction

The trained model predicts one of the following:

```text
Benign
Phishing
Malware
Defacement
```

---

## 📊 Model Performance

The Machine Learning model was evaluated using a train/test split and classification metrics including:

* Accuracy
* Precision
* Recall
* F1-Score
* Classification Report

The model achieved approximately **92% overall test accuracy** on the project's evaluation dataset.

> Model performance can vary depending on preprocessing, dataset distribution, and training configuration.

---

## 🛠️ Technologies Used

| Technology          | Purpose                   |
| ------------------- | ------------------------- |
| Python              | Core programming language |
| Pandas              | Data processing           |
| NumPy               | Numerical operations      |
| Scikit-learn        | Machine Learning          |
| TF-IDF              | URL feature extraction    |
| Logistic Regression | URL classification        |
| Joblib              | Model serialization       |
| Streamlit           | Web application           |
| Git & GitHub        | Version control           |

---

## 📁 Project Structure

```text
AI-Malicious-URL-Detection/
│
├── app.py
├── predict.py
├── train_model.py
├── requirements.txt
├── README.md
│
├── dataset/
│   └── malicious_phish.csv
│
├── model/
│   └── url_model.pkl
│
└── images/
    └── logo.png
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/nilimasuryavanshidsda/AI-Malicious-URL-Detection.git
```

### 2. Open the project

```bash
cd AI-Malicious-URL-Detection
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 🖥️ How It Works

```text
User enters URL
       ↓
URL preprocessing
       ↓
TF-IDF feature extraction
       ↓
Machine Learning model
       ↓
URL classification
       ↓
Risk & confidence analysis
       ↓
Security result displayed
```

---

## 🔐 Security Workflow

The application combines Machine Learning prediction with additional security checks.

### Example

```text
URL
 ↓
Domain Extraction
 ↓
AI Classification
 ↓
Trusted Domain Check
 ↓
Risk Assessment
 ↓
Security Result
```

If a URL is identified as potentially malicious, users are warned instead of being encouraged to visit it.

---

## 🎯 Use Cases

This project can be useful for:

* Cybersecurity awareness
* Phishing URL detection
* Malicious website screening
* Security education
* Machine Learning demonstrations
* URL threat analysis

---

## 📌 Future Improvements

* 🔹 Real-time VirusTotal integration
* 🔹 WHOIS and domain-age analysis
* 🔹 QR-code URL scanning
* 🔹 Browser extension integration
* 🔹 Real-time threat intelligence
* 🔹 Deep Learning-based URL classification
* 🔹 Improved explainable AI dashboard
* 🔹 Cloud deployment
* 🔹 Automated security alerts

---

## 📚 Dataset

The project uses a malicious URL dataset containing examples of different URL categories including benign, phishing, malware, and defacement URLs.

The dataset is used for educational and Machine Learning experimentation.

---

## 👩‍💻 Author

### Nilima Suryawanshi

**Data Science & Machine Learning Enthusiast**

Interested in:

* Data Science
* Machine Learning
* Data Analytics
* Python
* Cybersecurity
* Artificial Intelligence

### 🔗 Connect

* **GitHub:** https://github.com/nilimasuryavanshidsda
* **LinkedIn:** https://www.linkedin.com/in/nilima-surywanshi-dsda/

---

## ⭐ If You Find This Project Useful

Give this repository a ⭐ on GitHub and feel free to explore the project!
