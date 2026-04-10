# 🤖 AI Career Advisor Chatbot

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/Streamlit-WebApp-red?style=for-the-badge&logo=streamlit" />
  <img src="https://img.shields.io/badge/Google-Gemini%20API-orange?style=for-the-badge&logo=google" />
  <img src="https://img.shields.io/badge/AI-Career%20Advisor-purple?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Deployment-AWS%20EC2-green?style=for-the-badge&logo=amazonaws" />
  <img src="https://img.shields.io/badge/Status-Production%20Ready-success?style=for-the-badge" />
</p>

<p align="center">
  <b>
    A production-ready, domain-specific AI chatbot built using 
    <b>Google Gemini GenAI API</b> and <b>Streamlit</b> for intelligent career guidance, 
    resume analysis, interview prep, and roadmap planning.
  </b>
</p>

---

## 📌 Project Overview

**AI Career Advisor Chatbot** is a production-style **domain-specific GenAI application** designed to help students, freshers, and early-career professionals make better career decisions in the field of:

- 📊 Data Analytics  
- 🤖 Artificial Intelligence  
- 🧠 Machine Learning  
- 🐍 Python Development  
- 📈 Data Science  

This chatbot goes beyond a simple Q&A bot by offering:

- **Multi-turn conversational memory**
- **Structured career advice**
- **Resume PDF analysis**
- **Resume image analysis**
- **Role comparison**
- **Skill gap analysis**
- **Interview preparation**
- **LinkedIn profile improvement**

---

## ✨ Key Features

### 🎯 Career Guidance
- Role comparison (**Data Analyst vs Data Scientist vs ML Engineer**)
- Personalized skill gap analysis
- Step-by-step learning roadmap
- Career switch guidance
- Practical project recommendations
- Tool and technology suggestions

### 📄 Resume PDF Analysis
- Extracts text from uploaded resumes
- Resume scoring (**0–100**)
- ATS improvement suggestions
- Missing skill detection
- Content and formatting feedback
- Actionable improvement plan

### 🖼 Resume Image Analysis
- Resume layout review
- ATS formatting evaluation
- Visual hierarchy feedback
- Spacing, alignment, and readability suggestions

### 🧠 AI Capabilities
- Multi-turn conversation memory
- Domain-specific prompt engineering
- Structured and intelligent responses
- Modular Gemini API integration
- Logging and exception handling
- Config-driven architecture

---

## 🏗️ System Architecture

```text
User
   ↓
Streamlit UI (Chat + Upload Interface)
   ↓
Backend Service Layer
   ├── Prompt Manager
   ├── Memory Manager
   ├── Resume Parser
   ├── Image Analyzer
   └── Gemini Service
   ↓
Google Gemini API
   ↓
Structured AI Response
   ↓
UI Rendering
```

## 🧰 Tech Stack

| Component | Technology |
|-----------|------------|
| 👨‍💻 Frontend / UI | Streamlit |
| ⚙️ Backend | Python 3.10+ |
| 🤖 AI / LLM | Google Gemini API |
| 📄 File Processing | PyMuPDF (Resume PDF), Pillow (Resume Image) |
| 🔐 Configuration | python-dotenv, logging, os/io utilities |
| ☁️ Deployment | AWS EC2 |

## 📂 Project Structure

```
career_advisor_bot/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
├── config/
│   └── settings.py
│
├── services/
│   ├── gemini_service.py
│   ├── prompt_manager.py
│   ├── memory_manager.py
│   ├── resume_parser.py
│   └── image_analyzer.py
│
├── utils/
│   └── logger.py
│
└── logs/
```

## 🚀 How It Works

```
User enters a career-related query
        ↓
Prompt Manager builds a structured domain-specific prompt
        ↓
Memory Manager provides previous conversation context
        ↓
Gemini Service sends request to Google Gemini API
        ↓
Response is generated and processed
        ↓
Streamlit UI displays the final structured answer
```

### 📄 Resume PDF Workflow

```
Upload Resume PDF
        ↓
Resume Parser extracts text
        ↓
Prompt Manager builds resume analysis prompt
        ↓
Gemini analyzes resume content
        ↓
AI returns score + improvements + ATS suggestions
```

### 🖼 Resume Image Workflow

```
Upload Resume Image
        ↓
Image Analyzer processes uploaded file
        ↓
Gemini multimodal model reviews resume design
        ↓
AI returns layout + formatting + ATS suggestions
```
## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Krishnakant73/Production-Ready-GenAI-Chatbot-System.git
cd ai-career-advisor-chatbot
```

### 2️⃣ Create Virtual Environment

**🪟 Windows**
```bash
python -m venv venv
venv\Scripts\activate
```

**🍎 macOS / 🐧 Linux**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4️⃣ Configure Environment Variables

Create a `.env` file in the root directory:

```bash
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-1.5-flash
MAX_CHAT_HISTORY=8
```

> ⚠️ **Important:** Never commit your `.env` file to GitHub.

### 5️⃣ Run the Application

```bash
streamlit run app.py
```

Then open your browser: **http://localhost:8501**

---

## 💬 Example Questions You Can Ask

- How do I become a Data Scientist in 6 months?
- Compare Data Analyst vs Data Scientist
- What skills do I need for Machine Learning Engineer?
- Create a roadmap for becoming an AI Engineer
- Help me prepare for a Data Science interview
- Improve my LinkedIn summary
- Analyze my resume for ATS improvements

---

## ☁️ AWS EC2 Deployment Guide

This project is designed to be deployment-ready on AWS EC2.

### 🔹 Step 1: Launch EC2 Instance
- Choose **Ubuntu**
- Allow ports:
  - `22` → SSH
  - `8501` → Streamlit app

### 🔹 Step 2: Connect to EC2
```bash
ssh -i your-key.pem ubuntu@your-ec2-public-ip
```

### 🔹 Step 3: Install Python & Git
```bash
sudo apt update
sudo apt install python3-pip python3-venv git -y
```

### 🔹 Step 4: Clone the Repository
```bash
git clone https://github.com/Krishnakant73/Production-Ready-GenAI-Chatbot-System.git
cd ai-career-advisor-chatbot
```

### 🔹 Step 5: Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 🔹 Step 6: Install Requirements
```bash
pip install -r requirements.txt
```

### 🔹 Step 7: Add .env File
```bash
nano .env
```

Paste:
```
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-1.5-flash
MAX_CHAT_HISTORY=8
```

Save and exit.

### 🔹 Step 8: Run the App
```bash
streamlit run app.py --server.port 8501 --server.address 0.0.0.0
```

### 🔹 Step 9: Open in Browser
**http://your-ec2-public-ip:8501**

---

## 🧠 Prompt Engineering Strategy

This project demonstrates advanced prompt engineering through:

- Structured system prompts
- Role-based AI instructions
- Career-specific response constraints
- Reusable prompt templates
- Multi-turn contextual conversations
- Resume-focused analysis prompts
- Interview / roadmap / LinkedIn specific prompts

This helps the chatbot produce relevant, practical, and domain-specific responses instead of generic AI output.

---

## 🛡️ Security & Best Practices

This project follows several production-grade engineering practices:

- ✅ No hardcoded API keys
- ✅ Environment variable based configuration
- ✅ Modular architecture
- ✅ Clean separation of concerns
- ✅ Logging for debugging and monitoring
- ✅ Session-based memory management
- ✅ Reusable service layer
- ✅ Error handling and fallback-friendly design

---

## 📈 Future Improvements

Here are some future upgrades planned for this project:

- 🔹 RAG-based career knowledge base
- 🔹 Resume-job description matching
- 🔹 JSON structured output parsing
- 🔹 Resume scoring engine
- 🔹 Docker containerization
- 🔹 CI/CD pipeline
- 🔹 User authentication
- 🔹 Chat export / report generation
- 🔹 Deployment with Nginx + PM2 / Supervisor
- 🔹 Cloud monitoring and analytics

---

## 🎯 Ideal Use Cases

This chatbot is useful for:

- 🎓 Students planning a tech career
- 👨‍🎓 Freshers entering Data Science / AI fields
- 💼 Job seekers improving resumes
- 🧠 Learners building structured roadmaps
- 🎤 Candidates preparing for interviews
- 🔍 Users comparing technical roles

---

## 👨‍💻 Author

**Krishnakant Rajbhar**

Aspiring Data Scientist | AI Enthusiast | Python Learner

## 🌟 Support

If you found this project useful:

- ⭐ Star this repository
- 🍴 Fork it
- 📢 Share it on LinkedIn
- 💡 Use it in your learning journey
