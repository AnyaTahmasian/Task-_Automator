# 🚀 AI Personal Task Automator

A Python-based automation tool that monitors a daily log file, uses Large Language Models (LLMs) to summarize messy notes, and sends a structured briefing to a Discord channel.

## 📌 Features
- **Automated Summarization:** Uses OpenAI's `gpt-4o-mini` to turn unstructured notes into actionable tasks.
- **Scheduled Execution:** Runs daily at a user-defined time using the `schedule` library.
- **Multi-Output:** Saves summaries as local Markdown files and pushes real-time notifications via Discord Webhooks.
- **Dockerized:** Fully containerized for easy deployment on any Linux server or background process.

## 🛠️ Tech Stack
- **Language:** Python 3.11+
- **AI:** OpenAI API
- **Infrastructure:** Docker
- **Libraries:** `openai`, `python-dotenv`, `schedule`, `requests`

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.9+ installed
- An OpenAI API Key
- A Discord Webhook URL (optional)

### 2. Installation
Clone this repository and navigate to the project folder:
```bash
git clone [https://github.com/yourusername/summarize_ai.git](https://github.com/yourusername/summarize_ai.git)
cd summarize_ai