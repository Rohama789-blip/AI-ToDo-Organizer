# ✦ TaskFlow AI — Intelligent To-Do Organizer

**TaskFlow AI** is an AI-powered task-planning assistant that turns natural-language notes into a structured, prioritized action plan with deadlines.

<**Live Demo:** [Open TaskFlow AI](https://taskflow-r695dvq6y-rohamakulsoom789-7163.vercel.app)>

**API Documentation:** [Explore the FastAPI docs](https://taskflow-r695dvq6y-rohamakulsoom789-7163.vercel.app/docs)

Built with **FastAPI, LangGraph, Groq, HTML, CSS, and JavaScript**.

## ✨ What it does

- Extracts actionable tasks from natural-language input.
- Identifies deadlines mentioned in your notes.
- Assigns High, Medium, or Low priority using an AI workflow.
- Sorts tasks so the most urgent work is easier to see.
- Provides a responsive dashboard with task statistics.
- Lets you mark tasks as complete during your session.

## 🧠 Agent workflow

1. **Task extraction** — LangGraph runs an LLM step to identify tasks and deadlines.
2. **Priority assignment** — a second LLM step classifies each task.
3. **Result formatting** — the workflow sorts and formats the action plan.

## 🛠️ Tech stack

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| API | FastAPI |
| Agent workflow | LangGraph |
| LLM provider | Groq |
| Model | `openai/gpt-oss-20b` (configurable) |
| Deployment | Vercel |

## 📁 Project structure

```text
AI-ToDo-Organizer/
├── api/
│   └── index.py
├── public/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── graph.py
├── main.py
├── requirements.txt
├── vercel.json
└── .env.example
```

## 🚀 Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/Rohama789-blip/AI-ToDo-Organizer.git
   cd AI-ToDo-Organizer
   ```

2. Create and activate a virtual environment:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root:

   ```env
   GROQ_API_KEY=your_groq_api_key
   GROQ_MODEL=openai/gpt-oss-20b
   ```

5. Start the API:

   ```bash
   uvicorn main:app --reload
   ```

6. Open `public/index.html` with a local static server, or visit `http://127.0.0.1:8000/docs` to test the API.

## ☁️ Deployment

TaskFlow AI is deployed on **Vercel**.

- **Live application:** https://taskflow-r695dvq6y-rohamakulsoom789-7163.vercel.app
- **API documentation:** https://taskflow-r695dvq6y-rohamakulsoom789-7163.vercel.app/docs

Configure these environment variables in the Vercel project settings for the environments you use:

| Variable | Value |
|---|---|
| `GROQ_API_KEY` | Your Groq API key |
| `GROQ_MODEL` | `openai/gpt-oss-20b` |

The frontend sends requests to the same-origin `/api/organize` endpoint. Keep API keys in Vercel Environment Variables; never commit `.env` or expose secrets in browser JavaScript.

## 🔐 Security

- Never commit real API keys or `.env` files.
- Use Vercel's encrypted environment variables for production.
- Do not put provider credentials in frontend code.

---

**TaskFlow AI — Clear your mind. Prioritize your work. Make progress.**
