# Student AI Assistant

A simple AI-powered web application that helps students with their studies.

It can:
- Summarize lecture notes
- Act as an AI Tutor
- Generate exam questions
- Answer questions from uploaded documents (PDF / DOCX)

---

## Features

| Feature              | Description                                      |
|----------------------|--------------------------------------------------|
| **Lecture Summarizer**   | Paste text or upload PDF/DOCX → get a clear summary |
| **AI Tutor**             | Ask any study-related question                   |
| **Exam Generator**       | Generate multiple-choice or short questions from your notes |
| **Document Q&A**         | Upload a document and ask questions about it (uses RAG) |

---

## Project Structure

```
student-AI_Assistant/
│
├── Backend/
│   ├── main.py                 # FastAPI server
│   ├── config.py               # Configuration
│   ├── llm_service.py          # Groq API connection
│   ├── requirements.txt
│   ├── .env                    # API key (create this)
│   │
│   ├── modules/
│   │   ├── summarizer.py
│   │   ├── ai_tutor.py
│   │   ├── exam_generator.py
│   │   └── question_answer.py
│   │
│   └── rag/
│       ├── document_processor.py
│       ├── chunking.py
│       ├── embeddings.py
│       └── retrieval.py
│
├── frontend/
│   ├── index.html
│   ├── css/style.css
│   ├── js/script.js
│   └── pages/
│       ├── summarizer.html
│       ├── tutor.html
│       ├── exam.html
│       └── question_answer.html
│
└── README.md
```

---

## Requirements

- Python 3.9 or higher
- Groq API Key (free) → [Get it here](https://console.groq.com)
- A modern web browser

---

## How to Run

### 1. Setup Backend

```bash
# 1. Go to Backend folder
cd Backend

# 2. Create virtual environment (recommended)
python -m venv .venv

# 3. Activate virtual environment
# Windows:
.venv\Scripts\activate

# macOS / Linux:
source venv/bin/activate

# 4. Install dependencies
python.exe -m pip install --upgrade pip
pip install -r requirements.txt
```

### 2. Add Groq API Key

Create or edit the file `Backend/.env` and add:

```
GROQ_API_KEY=your_api_key_here
```

### 3. Start Backend Server

```bash
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Backend will run at: **http://127.0.0.1:8000**

### 4. Start Frontend

Open a **new terminal** and go to the frontend folder:

```1. bash
cd frontend
```

**Option A – Recommended (VS Code Live Server)**  
Right-click `index.html` → Open with Live Server  
(It usually opens at http://127.0.0.1:5500)

**2. Option B – Simple Python server**
```bash
python -m http.server 5500
```

Then open: **http://127.0.0.1:5500**

---

## Important Notes

- Both Backend and Frontend must be running at the same time.
- Frontend is configured to talk to `http://127.0.0.1:8000`.
- Supported file types for upload: **PDF** and **DOCX** only.
- First time using Document Q&A, the embedding model will download (may take 1–2 minutes).

---

## Tech Stack

- **Backend**: FastAPI + Uvicorn
- **AI**: Groq API
- **Frontend**: HTML, CSS, JavaScript
- **Document Processing**: PyMuPDF, python-docx
- **RAG**: sentence-transformers + NumPy

---

## Troubleshooting

| Problem                        | Solution                                      |
|--------------------------------|-----------------------------------------------|
| API Key error                  | Check `.env` file and restart backend         |
| CORS error                     | Make sure frontend runs on port 5500          |
| Module not found               | Activate venv and run `pip install -r requirements.txt` |
| Port already in use            | Change port or close the other program        |

---

## License

This project is for educational purposes.
