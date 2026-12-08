# TransformAI – GenAI Platform for Automated Content Transformation

## 1. Project Overview

TransformAI is a Generative AI-powered content transformation platform that converts uploaded educational documents into useful learning materials.

Users can upload PDF or TXT files and generate different types of AI-powered outputs using a locally running Large Language Model.

## 2. Project Objectives

- Automate the transformation of educational content.
- Generate easy-to-understand summaries.
- Create multiple-choice quizzes.
- Generate structured reports.
- Produce study questions and answers.
- Demonstrate Generative AI, Prompt Engineering and Agentic AI workflows.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Frontend user interface |
| FastAPI | Backend API |
| Ollama | Local AI model execution |
| Llama 3.2 (3B) | Generative AI model |
| Requests | API communication |
| PyPDF | PDF text extraction |
| Git and GitHub | Version control and source-code hosting |

## 4. Main Features

### Document Upload
- Upload PDF and TXT files.
- Extract text from uploaded documents.

### Content Transformation
- Summary: Creates simple and informative summaries.
- Quiz: Generates five multiple-choice questions with four options each.
- Report: Creates structured reports.
- Study Q&A: Generates study questions and answers.

### Additional Features
- Interactive quiz answering and score calculation.
- Generated content display.
- My Documents section.
- Download generated results.

## 5. Project Architecture

The project follows a frontend-backend architecture.

- Frontend: Streamlit application.
- Backend: FastAPI application.
- AI Layer: Ollama with Llama 3.2.
- Document Processing: PDF and TXT text extraction.

## 6. Project Folder Structure

```text
TransformAI/
│
├── backend/
│   ├── main.py
│   ├── routes/
│   ├── services/
│   └── schemas/
│
├── frontend/
│   ├── app.py
│   ├── style.css
│   └── components/
│
├── genai/
│   ├── model.py
│   ├── prompts.py
│   ├── summarizer.py
│   ├── quiz_generator.py
│   ├── report_generator.py
│   ├── qa_generator.py
│   └── agent_workflow.py
│
├── requirements.txt
├── test_ai.py
├── README.md
└── .gitignore
```

## 7. Installation and Execution

### Prerequisites

- Python installed.
- Git installed.
- Ollama installed.
- Llama 3.2 model downloaded.

### Step 1: Clone the Repository

```bash
git clone https://github.com/lakshmivijaya1369-dotcom/TransformAI.git
cd TransformAI
```

### Step 2: Create a Virtual Environment

```powershell
python -m venv .venv
```

### Step 3: Activate the Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```powershell
pip install -r requirements.txt
```

### Step 5: Download the AI Model

```powershell
ollama pull llama3.2:3b
```

Make sure Ollama is running.

### Step 6: Start the Backend

Open a PowerShell terminal:

```powershell
uvicorn backend.main:app --reload --port 8000
```

Backend URL:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

### Step 7: Start the Frontend

Open another PowerShell terminal, activate the same virtual environment, and run:

```powershell
streamlit run frontend/app.py
```

Frontend URL:

http://localhost:8501

## 8. Application Workflow

1. User opens the TransformAI application.
2. User uploads a PDF or TXT document.
3. Backend extracts the document text.
4. User selects the required transformation type.
5. The backend sends the content to the AI workflow.
6. Ollama generates the requested output using Llama 3.2.
7. The generated result is displayed in the Streamlit application.
8. User can view and download the generated content.

## 9. AI Model

TransformAI uses the Llama 3.2 (3B) model through Ollama.

The model processes prompts and generates educational content locally.

## 10. Project Limitations

- AI output quality depends on the source document and model response.
- Processing time depends on the computer's hardware.
- Ollama must be running for AI generation.
- The application requires the backend and frontend services to be running.

## 11. Future Enhancements

- Support for additional document formats.
- Improved quiz customization.
- User authentication and saved user accounts.
- Cloud-based AI model integration.
- Improved document management.

## 12. Conclusion

TransformAI demonstrates how Generative AI, Prompt Engineering, and Agentic AI workflows can be used to automate educational content transformation. It helps learners convert documents into summaries, quizzes, reports, and study questions through a simple application interface.

---

**Project:** TransformAI – GenAI Platform for Automated Content Transformation

**Course:** CDS208 – Emerging Tools and Applications

**Institution:** Sai University
