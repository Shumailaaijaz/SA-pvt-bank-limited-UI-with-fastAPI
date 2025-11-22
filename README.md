# 🏦 SecureBank - Modern Banking Application

A beautiful, modern banking application built with a pure HTML/CSS frontend and a FastAPI backend. Now featuring persistent data storage with SQLite.

## ✨ Features

- 🔐 Secure user authentication
- 💰 Real-time balance tracking
- 💾 **Persistent Database** (SQLite) - Data is saved forever
- 💵 Deposit funds with animations
- 🔄 Bank transfers between accounts
- 📊 Transaction history
- 🎨 Beautiful glass-morphism UI design
- 📱 **Pure HTML Frontend** - No complex installations required

## 🚀 Quick Start

### 1. Install Dependencies
You only need a few lightweight packages now:

\`\`\`bash
pip install -r requirements.txt
\`\`\`

### 2. Start the Backend server
This powers the logic and database.

\`\`\`bash
uvicorn main:app --reload
\`\`\`
*The server will start at `http://127.0.0.1:8000`*

### 3. Open the App
Simply double-click the `index.html` file to open it in your browser!
(Or drag and drop `index.html` into Chrome, Edge, or Firefox)

## 👤 Demo Accounts
*These are created automatically when you first run the server.*

- **User 1:** Username: `shumaila`, PIN: `1122`
- **User 2:** Username: `ali`, PIN: `3333`
- **User 3:** Username: `anas`, PIN: `2222`

## 💾 Database
The app now uses **SQLite**.
- A file named `bank.db` will be automatically created in your folder.
- All your deposits and transfers are saved here.
- You can restart the server without losing your money!

## 🛠️ Tech Stack
- **Frontend:** HTML5, Tailwind CSS (via CDN), Vanilla JavaScript
- **Backend:** Python (FastAPI)
- **Database:** SQLite (Built-in)

## 📝 Notes
- Ensure the backend (`uvicorn`) is running before using the HTML file.
- If you see "Connection Error", check if your backend is running on port 8000.
"# SA-pvt-bank-limited-UI-with-fastAPI" 
