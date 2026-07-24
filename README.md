# Simple AI Chat Assistant

## Project Overview

This project is a command-line AI Chat Assistant built using Python and the OpenAI API.

It accepts user input, generates intelligent responses, maintains conversation history, and continues chatting until the user exits.

---

## Features

- AI-powered conversation
- Conversation memory
- Secure API key using `.env`
- Handles invalid input
- Handles API authentication errors
- Handles network issues
- Modular code structure

---

## Technologies Used

- Python
- OpenAI API
- python-dotenv

---

## Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Simple-AI-Chat-Assistant.git
```

Navigate to project

```bash
cd Simple-AI-Chat-Assistant
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Linux/Mac

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create `.env`

```env
OPENAI_API_KEY=your_api_key
```

Run the project

```bash
python app.py
```

---

## Folder Structure

```
Simple-AI-Chat-Assistant
│
├── app.py
├── chatbot.py
├── config.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

---

## Author

Priya