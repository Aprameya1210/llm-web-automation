<h1 align="center">🤖 LLM Web Automation</h1>

<p align="center">
  <strong>LLM-powered browser automation framework with a FastAPI backend, task workflows, and robust artifact logging.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-blue.svg" alt="Python Version" />
  <img src="https://img.shields.io/badge/FastAPI-005571?style=flat&logo=fastapi" alt="FastAPI" />
  <img src="https://img.shields.io/badge/Browser_Automation-Playwright-2EAD33?style=flat&logo=playwright" alt="Browser Automation" />
  <img src="https://img.shields.io/badge/LLM-Powered-orange.svg" alt="LLM-Powered" />
</p>

<hr>

## 🚀 Overview

**LLM Web Automation** is an intelligent framework designed to automate browser workflows using the reasoning capabilities of Large Language Models. Built on top of a highly performant **FastAPI** backend, this tool transforms high-level natural language instructions into actionable browser interactions. 

Whether it's web scraping, form filling, testing, or executing complex multi-step UI tasks, this framework streamlines the process while capturing visual proof via screenshots and GIFs.

## ✨ Features

- **🧠 LLM-Driven Execution:** Feed natural language tasks and let the LLM decide how to navigate and interact with the page.
- **⚡ FastAPI Backend:** Exposes clean, asynchronous API endpoints to schedule and manage automation workflows.
- **📸 Artifact Logging:** Automatically generates visual artifacts (Screenshots & GIFs) for debugging and auditing purposes.
- **🔄 Task Workflows:** Support for multi-step task sequences, condition handling, and resilient DOM element interaction.

## 🛠️ Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/Aprameya1210/llm-web-automation.git
cd llm-web-automation
```

### 2. Set up the environment
Create a virtual environment and install the required dependencies:
```bash
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
pip install -r requirements.txt
```

### 3. Start the FastAPI Server
Run the backend server using uvicorn:
```bash
uvicorn main:app --reload
```

## 🏗️ How it Works

1. **Instruction Ingestion:** You submit a natural language instruction via the API.
2. **LLM Translation:** The backend utilizes an LLM to interpret the DOM structure and map the instruction to specific browser interactions (clicks, typing, scrolling).
3. **Execution & Artifact Generation:** The browser agent performs the tasks, takes periodic screenshots, and stitches them into a GIF upon completion.

---
⭐️ *If you found this project helpful, please consider leaving a star!*
