# ATM System - Quick Start Guide

## 🚀 Getting Started in 30 Seconds

### Option 1: Run the Interactive ATM
```bash
python3 atm.py
```

### Option 2: See a Demo
```bash
python3 demo.py
```

### Option 3: Run Tests
```bash
python3 test_atm.py
```

## 📋 Quick Example

### Create Your First Account
1. Run: `python3 atm.py`
2. Choose option `2` (Create New Account)
3. Enter:
   - Account Number: `12345`
   - Name: `Your Name`
   - PIN: `1234` (4 digits)
   - Initial Deposit: `1000`

### Login and Use ATM
1. Choose option `1` (Login)
2. Enter Account Number: `12345`
3. Enter PIN: `1234`
4. Now you can:
   - Check balance
   - Deposit money
   - Withdraw money
   - Transfer to other accounts
   - View transaction history

## 🎯 Key Features

| Feature | Description |
|---------|-------------|
| **Account Creation** | Create unlimited accounts with unique numbers |
| **Secure Login** | 4-digit PIN protection |
| **Deposits** | Add money to your account |
| **Withdrawals** | Take money out (with balance check) |
| **Transfers** | Send money to other accounts |
| **History** | View all your transactions |
| **Persistence** | All data saved automatically to JSON file |

## 💡 Tips

- **Account Numbers**: Can be any unique string (e.g., "12345", "ACC001", "JOHN123")
- **PIN**: Must be exactly 4 digits (e.g., "1234", "0000", "9999")
- **Initial Deposit**: Can be $0 or any positive amount
- **Data Storage**: Automatically saved to `atm_data.json`

## 🔒 Security Note

This is a demonstration project. In production:
- Never store PINs in plain text
- Use proper encryption
- Implement additional security measures
- Use a real database

## 📁 Files

- `atm.py` - Main application (run this!)
- `demo.py` - Automated demonstration
- `test_atm.py` - Unit tests
- `README.md` - Full documentation
- `QUICKSTART.md` - This file

## 🐛 Troubleshooting

**Problem**: `python: command not found`  
**Solution**: Use `python3` instead of `python`

**Problem**: Account data lost  
**Solution**: Check if `atm_data.json` exists in the same directory

**Problem**: Can't login  
**Solution**: Make sure PIN is exactly 4 digits and account exists

## 🎓 Learning Resources

The code includes:
- Object-oriented programming (OOP)
- File I/O with JSON
- Data persistence
- Input validation
- Error handling
- Unit testing

Perfect for learning Python!

---

**Ready to start?** Run: `python3 atm.py`
