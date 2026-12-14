# 🌐 AI Language Translation Tool

An AI-powered web application that translates text between English, Tamil, and Hindi using the Sarvam AI translation API.

## ✨ Features

- Translate text between English, Tamil, and Hindi.
- AI-powered translation using Sarvam AI.
- Simple and user-friendly interface.
- Copy translated text.
- Listen to translated text using text-to-speech.
- Swap source and target languages.
- Input validation with a 500-character limit.

## 🛠️ Technologies Used

- Python
- FastAPI
- HTML
- CSS
- JavaScript
- Sarvam AI Translation API

## 📁 Project Structure

```text
CodeAlpha_LanguageTranslationTool/
│
├── main.py
├── requirements.txt
├── README.md
│
└── static/
    └── index.html
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/gopika0607/CodeAlpha_LanguageTranslationTool.git
```

### 2. Open the project folder

```bash
cd CodeAlpha_LanguageTranslationTool
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Sarvam API key

Set your API key as an environment variable.

**Windows PowerShell:**

```powershell
$env:SARVAM_API_KEY="YOUR_API_KEY"
```

Replace `YOUR_API_KEY` with your own Sarvam API key. Never share or upload your API key to GitHub.

### 5. Run the application

```bash
python -m uvicorn main:app --reload
```

### 6. Open in browser

```text
http://127.0.0.1:8000
```

## 🌍 Supported Languages

- English
- Tamil
- Hindi

## 👩‍💻 Project Information

Developed as part of the CodeAlpha Artificial Intelligence Internship.


