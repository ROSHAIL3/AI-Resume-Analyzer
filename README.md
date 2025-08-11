# AI Resume Analyzer

Analyze your resume against a job description using AI-powered keyword extraction and similarity scoring.

---

## Features

- Simple login system  
- Upload resume (PDF or TXT)  
- Paste or upload job description text  
- Extract keywords using spaCy NLP  
- Calculate similarity score between resume and job description  
- Show keyword charts, match gauge, and suggestions to improve your resume

---

## Prerequisites

- Python 3.8 or newer installed  
- Git (optional, to clone repo)  
- Internet connection to download spaCy model

---

## Setup & Installation

1. **Clone or download this repository**

```
git clone https://github.com/ROSHAIL3/ai-resume-analyzer.git
cd ai-resume-analyzer
````

2. **Create a virtual environment** (recommended)

Windows:

```
python -m venv venv
.\venv\Scripts\activate
```

macOS/Linux:

```
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**

```
pip install -r requirements.txt
```

4. **Download spaCy English model**

```
python -m spacy download en_core_web_sm
```

---

## Running the App

Run Streamlit with:

```bash
python -m streamlit run app.py
```

or simply:

```bash
streamlit run app.py
```

(if `streamlit` command is recognized)

---

## Login Credentials

* Username: `admin`
* Password: `admin123`

> **Note:** For production, replace the simple login with a secure authentication system.

---

## Project Structure

```
ai-resume-analyzer/
├─ app.py              # Main Streamlit app  
├─ requirements.txt    # Python dependencies  
├─ README.md           # This file  
├─ src/                # Python modules  
│  ├─ auth.py          # Simple authentication  
│  ├─ extractor.py     # PDF/TXT text extraction  
│  ├─ nlp_utils.py     # Keyword extraction, readability  
│  ├─ matchers.py      # Scoring and missing skills  
│  ├─ visuals.py       # UI charts and gauges  
│  └─ __init__.py      # Package marker  
├─ assets/             # Images and logos  
│  └─ logo.png  
└─ .streamlit/         # Streamlit config  
   └─ config.toml  
```

---

## Notes

* Make sure to keep resumes and job descriptions under reasonable size for smooth performance.
* The login system is for demo purposes only.
* Customize `assets/logo.png` with your own branding.
* Suggestions and scoring are basic NLP techniques and can be improved.

---

Enjoy analyzing and improving your resumes! 🚀

---

