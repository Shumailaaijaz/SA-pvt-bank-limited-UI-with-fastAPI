# Bank App - Gemini Project Documentation

## Project Overview

This bank application was initially created with assistance from Google Gemini AI and later enhanced with a modern UI by v0. The project demonstrates a full-stack banking system with account management, transactions, and persistent data storage.

## Technology Stack

### Backend
- **FastAPI** - Modern Python web framework for building APIs
- **SQLite** - Lightweight database for persistent storage
- **Pydantic** - Data validation and settings management
- **Uvicorn** - ASGI server for running FastAPI

### Frontend
- **HTML5** - Modern semantic markup
- **Tailwind CSS** - Utility-first CSS framework via CDN
- **Vanilla JavaScript** - Pure JS for API interactions and UI updates
- **CSS3** - Custom animations and glass-morphism effects

## Features

### Core Banking Features
1. **User Authentication**
   - Secure login with account number and PIN
   - Session management with cookies
   - Demo account: `ACC001` / PIN: `1234`

2. **Account Management**
   - View account balance in real-time
   - Account holder name display
   - Account number tracking

3. **Transactions**
   - **Deposit**: Add funds to your account
   - **Transfer**: Send money to other accounts with PIN verification
   - **Transaction History**: View all past transactions with timestamps

4. **Data Persistence**
   - SQLite database (`bank.db`)
   - Automatic database initialization
   - Preloaded demo accounts

### UI Features
- **Glass-morphism Design** - Modern frosted glass effect
- **Purple Gradient Background** - Eye-catching gradient backdrop
- **Smooth Animations** - Fade-in, slide-up, and pulse effects
- **Responsive Layout** - Works on desktop and mobile
- **Real-time Updates** - Instant balance and transaction updates
- **Toast Notifications** - Success/error messages
- **Loading States** - Visual feedback during operations

## Database Schema

### Accounts Table
\`\`\`sql
CREATE TABLE accounts (
    account_number TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    balance REAL NOT NULL,
    pin TEXT NOT NULL
)
\`\`\`

### Transactions Table
\`\`\`sql
CREATE TABLE transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    account_number TEXT NOT NULL,
    type TEXT NOT NULL,
    amount REAL NOT NULL,
    recipient TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (account_number) REFERENCES accounts (account_number)
)
\`\`\`

## API Endpoints

### Authentication
- `POST /login` - Login with account number and PIN
- `POST /logout` - Logout and clear session

### Account Operations
- `GET /balance/{account_number}` - Get current balance
- `POST /deposit` - Deposit money
- `POST /transfer` - Transfer money to another account
- `GET /transactions/{account_number}` - Get transaction history

## Setup Instructions

### Prerequisites
- Python 3.11 or 3.12 (Python 3.14 not supported)
- pip package manager

### Installation

1. **Install Dependencies**
   \`\`\`bash
   pip install -r requirements.txt
   \`\`\`

2. **Start the Backend Server**
   \`\`\`bash
   uvicorn main:app --reload
   \`\`\`
   Server runs on: http://localhost:8000

3. **Open the Frontend**
   - Double-click `index.html` or
   - Open `index.html` in Chrome/Firefox/Edge

### Demo Accounts

| Account Number | Name | PIN | Balance |
|---------------|------|-----|---------|
| ACC001 | John Doe | 1234 | $10,000 |
| ACC002 | Jane Smith | 5678 | $5,000 |

## Project Structure

\`\`\`
bank-app/
│
├── main.py              # FastAPI backend with SQLite
├── index.html           # Frontend UI
├── requirements.txt     # Python dependencies
├── README.md           # Main documentation
├── gemini.md           # This file
└── bank.db             # SQLite database (auto-generated)
\`\`\`

## Security Considerations

### Current Implementation
- PIN-based authentication
- Cookie-based session management
- CORS enabled for local development

### Production Recommendations
1. **Password Hashing** - Use bcrypt or Argon2 for PIN storage
2. **HTTPS** - Enable SSL/TLS encryption
3. **JWT Tokens** - Replace cookie-based auth with JWT
4. **Rate Limiting** - Prevent brute force attacks
5. **Input Validation** - Add comprehensive server-side validation
6. **CORS Restrictions** - Limit to specific domains
7. **SQL Injection Protection** - Already using parameterized queries
8. **Environment Variables** - Store secrets in `.env` file

## Future Enhancements

### Planned Features
- [ ] User registration and account creation
- [ ] Password reset functionality
- [ ] Email notifications for transactions
- [ ] Account statements (PDF export)
- [ ] Multi-currency support
- [ ] Loan management system
- [ ] Credit/debit card linking
- [ ] Bill payment integration
- [ ] Savings goals and budgeting
- [ ] Mobile app (React Native)

### Technical Improvements
- [ ] PostgreSQL migration for production
- [ ] Redis caching for performance
- [ ] Docker containerization
- [ ] CI/CD pipeline setup
- [ ] Unit and integration tests
- [ ] API documentation (Swagger/OpenAPI)
- [ ] Logging and monitoring
- [ ] Backup and recovery system

## Troubleshooting

### Common Issues

**1. Port Already in Use**
\`\`\`bash
# Kill the process using port 8000
# Windows: netstat -ano | findstr :8000
# Linux/Mac: lsof -ti:8000 | xargs kill
\`\`\`

**2. CORS Errors**
- Ensure backend is running on `http://localhost:8000`
- Check that CORS is properly configured in `main.py`

**3. Database Locked**
- Close any SQLite browser tools
- Restart the backend server

**4. Python Version Issues**
- Use Python 3.11 or 3.12
- Avoid Python 3.14 (packages not compatible)

## Contributing

This is a learning project. Feel free to:
- Add new features
- Improve security
- Enhance the UI
- Fix bugs
- Add tests

## Credits

- **Original Backend**: Created with Google Gemini AI
- **Modern UI**: Enhanced by Vercel v0
- **Technologies**: FastAPI, SQLite, Tailwind CSS

## License

This is a demo project for educational purposes.

---

**Note**: This application is for demonstration purposes only. Do not use in production without implementing proper security measures.
