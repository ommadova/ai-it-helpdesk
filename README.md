# AI-Powered IT Helpdesk & Ticket Triage System

## Overview

The AI-Powered IT Helpdesk & Ticket Triage System is a full-stack support application designed to improve how IT support tickets are created, classified, prioritized, analyzed, and resolved.

The system allows users to submit support tickets and uses machine learning and retrieval-augmented generation to automatically:

- Classify tickets into IT support categories
- Assign ticket priority
- Retrieve relevant troubleshooting knowledge
- Generate AI-based troubleshooting recommendations
- Display the knowledge-base source used
- Allow IT staff to approve, edit, or reject AI recommendations
- Maintain an activity history for each ticket

The goal is to reduce manual triage work while keeping IT staff involved in the final review process.

---

## Project Objectives

The main objectives of the project are to:

1. Build a complete IT helpdesk ticket management system.
2. Automatically classify incoming IT support tickets.
3. Automatically assign ticket priorities.
4. Retrieve relevant troubleshooting information using RAG.
5. Generate recommendations grounded in retrieved knowledge.
6. Keep a human reviewer in control of AI-generated recommendations.
7. Evaluate classification, retrieval, LLM response quality, and system performance.

---

## Main Features

### Ticket Management

Users can:

- Create new support tickets
- View all tickets
- Open individual ticket details
- Update ticket status
- View ticket activity history

### Automatic Ticket Classification

The system uses a machine learning classifier to assign tickets to one of five categories:

- Account/Access
- Hardware
- Network
- Security
- Software

The classifier uses TF-IDF text features with Logistic Regression.

### Automatic Priority Assignment

Tickets are automatically assigned one of three priority levels:

- Low
- Medium
- High

Priority is determined using rule-based analysis of the ticket title and description.

Examples of high-priority indicators include:

- Security breach
- Ransomware
- System outage
- Network down
- Multiple users affected
- Critical or urgent issues

### Retrieval-Augmented Generation

The system uses a knowledge base containing IT troubleshooting documentation.

Current knowledge-base topics include:

- Wi-Fi troubleshooting
- Password reset
- VPN troubleshooting
- Printer troubleshooting
- Security incidents

The knowledge-base documents are embedded using Sentence Transformers and stored in ChromaDB.

When a recommendation is requested, the system:

1. Converts the ticket into an embedding.
2. Searches the Chroma vector database.
3. Retrieves the most relevant troubleshooting information.
4. Sends the retrieved context to the local LLM.

### AI Troubleshooting Recommendations

The application uses Ollama with the `llama3.2` model to generate troubleshooting recommendations.

The LLM is instructed to use the retrieved knowledge-base context and avoid unsupported information.

The recommendation is displayed with the source knowledge-base document.

### Human-in-the-Loop Review

AI recommendations are not automatically accepted.

IT staff can:

- Approve a recommendation
- Edit a recommendation
- Reject a recommendation

The system records these actions in the ticket activity history.

This review process helps reduce the risks associated with incorrect or unsupported AI-generated guidance.

---

## System Architecture

The application follows a full-stack architecture:

```text
React Frontend
      |
      v
FastAPI Backend
      |
      +----------------------+
      |                      |
      v                      v
PostgreSQL              ML Classifier
      |                      |
      |                      v
      |               Category Prediction
      |
      +----------------------+
      |
      v
Priority Prediction
      |
      v
RAG Retrieval
      |
      v
ChromaDB
      |
      v
Knowledge Base
      |
      v
Ollama / Llama 3.2
      |
      v
AI Recommendation
      |
      v
Human Review
Approve / Edit / Reject
```

---

## Technology Stack

### Frontend

- React
- Vite
- JavaScript
- CSS
- Axios

### Backend

- Python
- FastAPI
- Uvicorn
- SQLAlchemy

### Database

- PostgreSQL

### Machine Learning

- scikit-learn
- TF-IDF Vectorizer
- Logistic Regression

### Retrieval-Augmented Generation

- ChromaDB
- Sentence Transformers
- `all-MiniLM-L6-v2`

### Large Language Model

- Ollama
- Llama 3.2

### Development Tools

- Git
- GitHub
- VS Code
- Swagger UI
- Postman

---

## Project Structure

```text
ai-it-helpdesk/
├── backend/
│   ├── app/
│   │   ├── database.py
│   │   ├── llm_service.py
│   │   ├── main.py
│   │   ├── ml_service.py
│   │   ├── models.py
│   │   ├── priority_service.py
│   │   ├── rag_service.py
│   │   └── schemas.py
│   ├── requirements.txt
│   └── .env
│
├── dataset/
│   └── tickets.csv
│
├── docs/
│   ├── evaluation-results.md
│   ├── final-system-test.md
│   ├── ml-results.md
│   └── priority-rules.md
│
├── evaluation/
│   ├── classification_evaluation.py
│   ├── rag_evaluation.py
│   ├── llm_evaluation.py
│   └── llm_evaluation_results.csv
│
├── frontend/
│   └── src/
│       └── pages/
│           ├── CreateTicket.jsx
│           ├── TicketDetails.jsx
│           └── TicketList.jsx
│
├── knowledge_base/
│   ├── password_reset.md
│   ├── printer_troubleshooting.md
│   ├── security_incident.md
│   ├── vpn_troubleshooting.md
│   └── wifi_troubleshooting.md
│
├── ml/
│   ├── ticket_classifier.pkl
│   ├── train_classifier.py
│   └── vectorizer.pkl
│
└── rag/
    ├── build_index.py
    ├── search.py
    └── chroma_db/
```

---

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ommadova/ai-it-helpdesk.git
cd ai-it-helpdesk
```

### 2. Create the backend virtual environment

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
```

### 3. Install backend dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create the database:

```bash
createdb ai_helpdesk
```

Create a `.env` file inside the `backend` directory.

Example:

```env
DATABASE_URL=postgresql+psycopg2://YOUR_USERNAME@localhost:5432/ai_helpdesk
```

Replace `YOUR_USERNAME` with your PostgreSQL username.

### 5. Build the RAG vector database

From the project root:

```bash
source backend/venv/bin/activate
python rag/build_index.py
```

### 6. Install Ollama

Install Ollama and make sure the local service is running.

Pull the required model:

```bash
ollama pull llama3.2
```

### 7. Start the backend

```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload
```

Backend API:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

### 8. Install frontend dependencies

Open another terminal:

```bash
cd frontend
npm install
```

### 9. Start the frontend

```bash
npm run dev
```

Frontend:

```text
http://localhost:5173
```

---

## Application Workflow

The main system workflow is:

```text
User creates ticket
        ↓
Ticket saved to PostgreSQL
        ↓
ML category prediction
        ↓
Priority prediction
        ↓
Ticket displayed in frontend
        ↓
User requests AI recommendation
        ↓
RAG retrieves knowledge-base context
        ↓
Ollama generates troubleshooting recommendation
        ↓
Knowledge-base source is displayed
        ↓
IT staff reviews recommendation
        ↓
Approve / Edit / Reject
        ↓
Activity history updated
```

---

## API Functionality

The backend includes endpoints for:

- Creating tickets
- Listing tickets
- Viewing individual tickets
- Updating ticket status
- Viewing ticket activity
- Generating AI recommendations
- Reviewing AI recommendations

Examples include:

```text
POST /tickets
GET /tickets
GET /tickets/{ticket_id}
PUT /tickets/{ticket_id}
GET /tickets/{ticket_id}/activities
GET /tickets/{ticket_id}/suggest
PUT /recommendations/{recommendation_id}/review
```

---

## Evaluation

The project was evaluated across four major areas:

### Ticket Classification

A held-out 30% test set containing 30 tickets was used.

Results:

| Metric | Result |
|---|---:|
| Accuracy | 73.33% |
| Weighted Precision | 80.50% |
| Weighted Recall | 73.33% |
| Weighted F1-score | 73.16% |

The Software category achieved 100% recall.

Account/Access and Network achieved 100% precision.

---

### RAG Retrieval

Five representative IT support queries were used to evaluate retrieval performance.

Results:

| Metric | Result |
|---|---:|
| Precision@1 | 1.00 |
| Recall@1 | 1.00 |
| Precision@2 | 0.50 |
| Recall@2 | 1.00 |

The correct knowledge-base document was retrieved as the top result for all five evaluation scenarios.

---

### LLM Response Quality

Five representative AI troubleshooting recommendations were manually evaluated using a 1-to-5 rating scale.

Results:

| Metric | Average |
|---|---:|
| Correctness | 4.60 / 5 |
| Relevance | 5.00 / 5 |
| Groundedness | 4.40 / 5 |
| Usefulness | 4.60 / 5 |

The evaluation identified one example where the security recommendation included guidance that was not completely aligned with the knowledge-base source.

This demonstrates why human review is important in AI-assisted IT support systems.

---

### System Performance

Average response times across five recommendation tests were:

| Component | Average Latency |
|---|---:|
| RAG Retrieval | 0.05 seconds |
| LLM Generation | 1.76 seconds |
| Total Recommendation | 1.82 seconds |

The majority of processing time came from local LLM generation.

---

## End-to-End Testing

The complete system was tested using representative tickets from all five support categories:

- Network
- Account/Access
- Hardware
- Software
- Security

The testing verified:

- Ticket creation
- Automatic classification
- Priority assignment
- RAG retrieval
- AI recommendation generation
- Source display
- Recommendation review
- Activity logging

Detailed test results are documented in:

```text
docs/final-system-test.md
```

---

## Evaluation Documentation

Additional evaluation details are available in:

```text
docs/evaluation-results.md
docs/ml-results.md
docs/priority-rules.md
```

---

## Limitations

The current prototype has several limitations.

### Small Training Dataset

The machine learning classifier currently uses a dataset of approximately 100 tickets.

A larger real-world dataset would likely improve classification accuracy and generalization.

### Small Knowledge Base

The knowledge base currently contains a limited number of troubleshooting documents.

Hardware and software issues that do not closely match the existing documents may retrieve less relevant information.

### LLM Hallucination Risk

Although the LLM is instructed to remain grounded in retrieved knowledge, it can occasionally produce information that is not fully supported by the provided context.

The Approve, Edit, and Reject workflow is used to reduce this risk.

### Local Deployment

The current application is designed primarily for local development and demonstration.

A production implementation would require additional security, authentication, monitoring, and deployment configuration.

---

## Future Improvements

Possible future improvements include:

- Larger ticket classification dataset
- Additional knowledge-base documents
- Improved priority prediction using machine learning
- Authentication and role-based authorization
- Separate user and IT staff dashboards
- More detailed recommendation citations
- Automatic recommendation quality scoring
- Expanded RAG evaluation dataset
- Improved observability and logging
- Cloud deployment
- Integration with enterprise ticketing platforms
- Feedback-based retraining
- More advanced local or hosted LLM models

---

## Key Project Outcome

This project demonstrates that an AI helpdesk system can combine:

- Traditional full-stack software development
- Machine learning classification
- Rule-based priority prediction
- Vector-based information retrieval
- Retrieval-augmented generation
- Large language models
- Human-in-the-loop review

The final system does more than connect a user interface directly to an LLM.

It implements an end-to-end support workflow where tickets are stored, classified, prioritized, matched to a knowledge base, processed by a local LLM, reviewed by IT staff, and recorded through an activity history.

---

## Author

Soltan Ommadova

Master's Capstone Project  
AI-Powered IT Helpdesk & Ticket Triage System