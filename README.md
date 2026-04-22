# AI-First CRM HCP Module

## Project Overview
This project is an AI-first Customer Relationship Management (CRM) system designed for Healthcare Professionals (HCPs). It features an interactive "Log Interaction Screen" that allows users to log interactions via a structured form or a conversational chat interface powered by an AI agent.

## Tech Stack
- **Frontend:** React with Redux for state management.
- **Backend:** Python with FastAPI.
- **AI Agent Framework:** LangGraph.
- **LLM:** Groq (Gemma2-9b-it).
- **Database:** MySQL.
- **Font:** Google Inter.

## Features
- **Structured Logging:** Form-based interaction logging.
- **AI-Powered Chat:** Conversational interface for logging details using LangGraph agents.
- **Interactive Dashboard:** Real-time sentiment analysis and outcome tracking.

## How to Run

### Backend
1. Navigate to the `backend` folder.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the server: `uvicorn main:app --reload`

### Frontend
1. Navigate to the `frontend` folder.
2. Install dependencies: `npm install`
3. Run the app: `npm start`
