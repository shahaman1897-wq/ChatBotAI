<div align="center">

# 🤖 ChatBotAI

### Your AI-powered conversation partner, built with Python and Groq.

A web-based Generative AI chatbot powered by **FastAPI**, **LangChain**, and **Groq**. Ask questions, explore ideas, and get AI-generated responses through a simple chat experience.

<br/>

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-LLM%20Framework-1C3C3C?style=for-the-badge)
![Groq](https://img.shields.io/badge/Groq-LLM%20API-F55036?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)

[🚀 Getting Started](#-getting-started) · [⚙️ Configuration](#-configuration) · [📁 Project Structure](#-project-structure)

</div>

---

## ✨ About The Project

**ChatBotAI** is a Generative AI chatbot project that connects a web application to a Large Language Model (LLM). The backend is built with FastAPI, while LangChain manages communication with the model through Groq.

The project is designed to provide an accessible chat interface where users can submit prompts and receive AI-generated answers.

## 🌟 Features

- 💬 **AI Conversations** — Send prompts and receive responses from an LLM.
- ⚡ **FastAPI Backend** — A Python backend for handling application requests.
- 🧠 **LangChain Integration** — Uses LangChain message objects to structure conversations.
- 🚀 **Groq-Powered Inference** — Connects to Groq for model responses.
- 🔐 **Environment-Based Configuration** — Keeps API credentials outside source code.
- 🎨 **Web Interface** — Interact with the chatbot through its frontend.

> Features such as authentication, persistent chat history, streaming responses, and database storage should only be listed here once they have been implemented.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend web framework |
| LangChain | LLM integration and conversation messages |
| ChatGroq | Connects the application to Groq |
| Groq API | AI inference provider |
| HTML, CSS, JavaScript | Web interface, if used by the current frontend |
| python-dotenv | Loads environment variables |

**Model configured in the shared code:** `openai/gpt-oss-120b`

## 🏗️ How It Works

```text
┌──────────────────────┐
│      User            │
│  Enters a prompt     │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│    Web Interface     │
│   Chat UI / Browser  │
└──────────┬───────────┘
           │ HTTP request
           ▼
┌──────────────────────┐
│     FastAPI          │
│   Python Backend     │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│      LangChain       │
│    ChatGroq Client   │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│       Groq API       │
│  Configured LLM      │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  AI-generated reply  │
│  Returned to the UI  │
└──────────────────────┘
```

## 🚀 Getting Started

Follow these steps to run the project locally.

### 1. Clone the repository

```bash
git clone https://github.com/shahaman1897-wq/ChatBotAI.git
cd ChatBotAI
```

### 2. Create a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

If the repository contains a `requirements.txt` file:

```bash
pip install -r requirements.txt
```

Otherwise, install the packages used by the shared backend implementation:

```bash
pip install fastapi uvicorn langchain langchain-groq python-dotenv
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your API key from the [Groq Console](https://console.groq.com/).

**Important:** Never commit your `.env` file or expose your API key publicly.

### 5. Run the application

If your FastAPI instance is defined as `app` inside `app/main.py`, run:

```bash
python -m uvicorn app.main:app --reload
```

Open the local address in your browser:

```text
http://127.0.0.1:8000
```

If your application uses a different entry-point or frontend route, adjust the command or URL to match your project.

## ⚙️ Configuration

The shared LangChain implementation uses `ChatGroq` with a configurable model and temperature.

Example:

```python
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model_name="openai/gpt-oss-120b",
    temperature=0.6
)
```

- **model_name** — Selects the model used to generate responses.
- **temperature** — Controls response randomness. A value of `0.6` provides a balance between consistency and creativity.

Keep credentials in environment variables rather than hardcoding them.

## 📁 Project Structure

The exact repository structure could not be verified. The following is an illustrative structure for the FastAPI application; adjust it to match the actual files:

```text
ChatBotAI/
│
├── app/
│   ├── main.py             # FastAPI application entry point
│   └── ...                 # Routes and application modules
│
├── static/                 # CSS, JavaScript and static assets (if used)
├── templates/              # HTML templates (if used)
│
├── .env                    # Secret environment variables (not committed)
├── .gitignore
├── requirements.txt
└── README.md
```

## 🔮 Future Improvements

Potential improvements for the project include:

- [ ] Real-time streaming AI responses
- [ ] Persistent conversation history
- [ ] User authentication
- [ ] Database integration
- [ ] Multiple model selection
- [ ] Markdown and code formatting in responses
- [ ] Improved responsive chat interface
- [ ] Deployment to a cloud platform

## 🔒 Security

- Store API keys in `.env`.
- Add `.env` and virtual-environment folders to `.gitignore`.
- Never push secrets, credentials, or private configuration files to GitHub.
- Validate user input and handle API errors safely.

## 🤝 Contributing

Contributions, suggestions, and feedback are welcome!

1. Fork this repository.
2. Create a branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push the branch: `git push origin feature/your-feature`
5. Open a Pull Request.

## 👨‍💻 Author

**Aman Shah**

- GitHub: [@shahaman1897-wq](https://github.com/shahaman1897-wq)
- Project: [ChatBotAI](https://github.com/shahaman1897-wq/ChatBotAI)

---

<div align="center">

### ⭐ If you find this project interesting, consider giving it a star!

**Built with ❤️ using Python, FastAPI, LangChain & Groq**

</div>
