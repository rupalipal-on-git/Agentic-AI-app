# Logistics Research Application using Generative AI and Agentic AI

## Project Overview

The Logistics Research Application is an AI-powered web application designed to automate logistics-related research using Generative AI and Agentic AI.

The application allows users to enter research queries related to the logistics industry. It uses autonomous AI agents to gather information, analyze research findings, and generate structured reports.

## Key Features

- **AI-Powered Research:** Performs logistics-related research based on user queries.
- **Multi-Agent Architecture:** Uses two AI agents — Researcher and Writer.
- **Web Search Integration:** Retrieves relevant information using Tavily Search.
- **Automated Report Generation:** Generates structured research reports using an LLM.
- **Knowledge Repository:** Saves generated reports in a local knowledge base (`knowledge_base.txt`).
- **Web Interface:** Provides a simple user interface built using Flask.

## AI Agents

### 1. Researcher Agent
- Understands the user's research query.
- Searches for relevant logistics information.
- Collects important facts and findings.

### 2. Writer Agent
- Processes the research findings.
- Organizes the information.
- Generates a structured report with insights, trends, and conclusions.

## Technologies Used

- Python
- Flask
- Generative AI
- Agentic AI
- CrewAI
- Groq LLM (Llama 3.1)
- Tavily Search API
- HTML and CSS
- Python-dotenv

## Application Workflow

1. User enters a logistics research query through the Flask web interface.
2. The Researcher Agent searches for relevant information using Tavily.
3. The Writer Agent processes the research output.
4. The LLM generates a structured research report.
5. The generated report is displayed to the user.
6. The report is saved in the local knowledge repository.

## Project Structure

```text
Agentic-AI-app/
│
├── app.py
├── agent.py
├── requirements.txt
├── .gitignore
│
└── templates/
    └── index.html
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/rupalipal-on-git/Agentic-AI-app.git
```

2. Navigate to the project directory:

```bash
cd Agentic-AI-app
```

3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project directory and add your API keys:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

5. Run the Flask application:

```bash
python app.py
```

6. Open the application in your browser:

```text
http://127.0.0.1:5000/
```

## Security

API keys are stored in environment variables using a `.env` file. Sensitive credentials should never be uploaded to the public repository.

## Project Objective

To demonstrate how Generative AI and autonomous AI agents can simplify logistics research, automate information gathering, and generate useful industry insights.
