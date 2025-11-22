import sqlite3
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_NAME = "bank.db"

def init_db():
    """Initialize the database with tables and default users"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Create Users Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            name TEXT PRIMARY KEY,
            pin INTEGER,
            balance REAL
        )
    ''')
    
    # Create Transactions Table (Optional, but good for history)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_name TEXT,
            type TEXT,
            amount REAL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Check if users exist, if not add default ones
    cursor.execute('SELECT count(*) FROM users')
    if cursor.fetchone()[0] == 0:
        default_users = [
            ("shumaila", 1122, 5000.0),
            ("ali", 3333, 3000.0),
            ("anas", 2222, 50000.0)
        ]
        cursor.executemany('INSERT INTO users (name, pin, balance) VALUES (?, ?, ?)', default_users)
        conn.commit()
        print("Database initialized with default users.")
        
    conn.close()

# Initialize DB on startup
init_db()

class AuthRequest(BaseModel):
    name: str
    pin_number: int

class DepositRequest(BaseModel):
    name: str
    amount: float

class TransferRequest(BaseModel):
    sender_name: str
    sender_pin: int
    recipient_name: str
    amount: float

def get_user(name):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT name, pin, balance FROM users WHERE name = ?', (name,))
    user = cursor.fetchone()
    conn.close()
    if user:
        return {"name": user[0], "pin": user[1], "balance": user[2]}
    return None

def update_balance(name, new_balance):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('UPDATE users SET balance = ? WHERE name = ?', (new_balance, name))
    conn.commit()
    conn.close()

@app.post("/authenticate")
def authenticate_user(auth_request: AuthRequest):
    user = get_user(auth_request.name)
    if not user or user["pin"] != auth_request.pin_number:
        raise HTTPException(status_code=401, detail={"error": "Invalid Credentials"})
    return {"name": auth_request.name, "bank_balance": user["balance"]}

@app.post("/deposit")
def deposit_funds(deposit_request: DepositRequest):
    if deposit_request.amount <= 0:
        raise HTTPException(status_code=400, detail={"error": "Deposit amount must be positive"})
    
    user = get_user(deposit_request.name)
    if not user:
        raise HTTPException(status_code=404, detail={"error": "User not found"})
    
    new_balance = user["balance"] + deposit_request.amount
    update_balance(deposit_request.name, new_balance)
    
    return {"name": deposit_request.name, "bank_balance": new_balance}

@app.post("/bank-transfer")
def bank_transfer(transfer_request: TransferRequest):
    # Authenticate sender
    sender = get_user(transfer_request.sender_name)
    if not sender or sender["pin"] != transfer_request.sender_pin:
        raise HTTPException(status_code=401, detail={"error": "Invalid Credentials"})

    # Check for positive amount
    if transfer_request.amount <= 0:
        raise HTTPException(status_code=400, detail={"error": "Transfer amount must be positive"})
        
    # Check if sender has enough balance
    if sender["balance"] < transfer_request.amount:
        raise HTTPException(status_code=400, detail={"error": "Insufficient balance"})
        
    # Check if recipient exists
    recipient = get_user(transfer_request.recipient_name)
    if not recipient:
        raise HTTPException(status_code=404, detail={"error": "Recipient not found"})
        
    # Perform transfer
    sender_new_balance = sender["balance"] - transfer_request.amount
    recipient_new_balance = recipient["balance"] + transfer_request.amount
    
    update_balance(sender["name"], sender_new_balance)
    update_balance(recipient["name"], recipient_new_balance)
    
    return {
        "message": "Transfer successful",
        "sender": {"name": transfer_request.sender_name, "updated_balance": sender_new_balance},
        "recipient": {"name": transfer_request.recipient_name, "updated_balance": recipient_new_balance}
    }

@app.get("/")
def read_root():
    return {"message": "Bank API running with SQLite Database"}
