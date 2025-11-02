# ATM System - Python

A comprehensive ATM (Automated Teller Machine) simulation system built in Python with account management, transactions, and persistent storage.

## Features

- **Account Management**
  - Create new accounts with unique account numbers
  - Secure 4-digit PIN authentication
  - Persistent data storage using JSON

- **Banking Operations**
  - Check account balance
  - Deposit money
  - Withdraw money
  - Transfer money between accounts
  - View transaction history

- **Security**
  - PIN-based authentication
  - Account number verification
  - Balance validation for withdrawals and transfers

- **Transaction History**
  - Automatic tracking of all transactions
  - Timestamps for each transaction
  - View recent transaction history

## Requirements

- Python 3.6 or higher
- No external dependencies required (uses only standard library)

## Installation

No installation required. Just ensure you have Python 3.6+ installed.

## Usage

### Running the ATM System

```bash
python atm.py
```

### First Time Setup

1. Run the program
2. Select option 2 to create a new account
3. Enter your details:
   - Account Number (any unique identifier)
   - Your Name
   - 4-digit PIN
   - Initial deposit amount

### Login and Operations

1. Select option 1 to login
2. Enter your account number and PIN
3. Choose from available operations:
   - Check Balance
   - Deposit Money
   - Withdraw Money
   - Transfer Money
   - View Transaction History
   - Logout

## Example Usage

```
==================================================
          WELCOME TO PYTHON ATM
==================================================

--------------------------------------------------
1. Login to Account
2. Create New Account
3. Exit
--------------------------------------------------

Enter your choice: 2

--- Create New Account ---
Enter Account Number: 12345
Enter Your Name: John Doe
Enter 4-digit PIN: 1234
Enter Initial Deposit (0 or more): $1000

✓ Account created successfully!
Account Number: 12345
Name: John Doe
Initial Balance: $1000.00
```

## File Structure

- `atm.py` - Main ATM application with all functionality
- `atm_data.json` - Automatically created to store account data
- `test_atm.py` - Unit tests for the ATM system
- `README.md` - This file

## Data Storage

Account data is automatically saved to `atm_data.json` in the same directory. This file is created automatically on first use and updated after each transaction.

## Security Notes

⚠️ **Important**: This is a demonstration/educational project. In a real-world application:
- PINs should be hashed, not stored in plain text
- Use proper encryption for sensitive data
- Implement additional security measures
- Use a proper database instead of JSON files

## Testing

Run the test suite:

```bash
python test_atm.py
```

## Classes

### Account
Represents a bank account with methods for:
- PIN verification
- Deposits and withdrawals
- Balance checking
- Transaction history tracking

### ATM
Manages multiple accounts and provides:
- Account creation
- Login/logout functionality
- Transaction processing
- Data persistence

## License

This is a demonstration project for educational purposes.
