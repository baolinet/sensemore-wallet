# Sensemore Wallet

Digital Wallet Solution with "Bank-Grade Security" and "Consumer-Grade Aesthetics".

## Project Structure
*   `frontend/`: Vue 3 + Naive UI + Tailwind CSS
*   `backend/`: Python FastAPI + SQLModel

## Quick Start

### 1. Frontend (Vue 3)
```bash
cd frontend
npm install
npm run dev
```
Access at: `http://localhost:5173/`

### 2. Backend (FastAPI)
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```
Access docs at: `http://localhost:8000/docs`

## Design System
The frontend is configured with the following color palette (`tailwind.config.js`):
*   **Primary (Brand)**: `#0984F9`
*   **Price**: `#FF5722`
*   **Success**: `#00AE66`
*   **Warning**: `#FAAD14`
*   **Danger**: `#FA3F3F`

## Features Implemented (Demo)
*   **Emergency Bar**: Top notification area for critical alerts.
*   **Asset Hero Card**: High-screen-efficiency balance display with privacy toggle.
*   **King Kong Grid**: Quick actions for Transfer, Receive, Cards, Bills.
*   **Recent Activity**: Transaction history preview.
