# B.L.A.S.T. Selenium to Playwright Converter

A robust, web-based tool to convert Selenium Java (TestNG) test code into Playwright TypeScript.

## Features
- **Smart Conversion**: Mapped TestNG annotations to Playwright hooks.
- **Locator Mapping**: Converts `By.id`, `By.xpath`, etc. to `page.locator`.
- **Async/Await Injection**: Automatically handles Playwright's async nature.
- **Modern UI**: Dark-themed, responsive interface built with Vite + React.

## How It Works

```mermaid
graph TD
    A[User] -->|Paste Java Code| B(React UI)
    B -->|POST /convert| C{FastAPI Server}
    C -->|Input| D[Conversion Tool]
    D -->|Regex Logic| D
    D -->|Output| C
    C -->|Playwright TS| B
    B -->|Display Code| A
```

## Prerequisites
- Python 3.8+
- Node.js 16+

## Setup

1. **Backend (Python)**
   ```bash
   pip install -r requirements.txt
   ```

2. **Frontend (React)**
   ```bash
   cd ui
   npm install
   ```

## Running the Application

You need to run the Backend and Frontend in separate terminals.

**Terminal 1: Backend**
```bash
python3 server.py
# Runs on http://localhost:8000
```

**Terminal 2: Frontend**
```bash
cd ui
npm run dev
# Opens on http://localhost:5173
```

## Architecture
- **Backend**: FastAPI + Python Regex Logic (`tools/java_to_playwright.py`)
- **Frontend**: React + Vite (Vanilla CSS)
- **Protocol**: REST API (`POST /convert`)
