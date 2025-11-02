"""
ATM (Automated Teller Machine) System
A simple banking simulation with account management features
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional


class Account:
    """Represents a bank account"""
    
    def __init__(self, account_number: str, pin: str, name: str, balance: float = 0.0):
        self.account_number = account_number
        self.pin = pin
        self.name = name
        self.balance = balance
        self.transaction_history: List[Dict] = []
    
    def verify_pin(self, pin: str) -> bool:
        """Verify if the provided PIN matches"""
        return self.pin == pin
    
    def deposit(self, amount: float) -> bool:
        """Deposit money into the account"""
        if amount <= 0:
            return False
        self.balance += amount
        self._add_transaction("Deposit", amount)
        return True
    
    def withdraw(self, amount: float) -> bool:
        """Withdraw money from the account"""
        if amount <= 0 or amount > self.balance:
            return False
        self.balance -= amount
        self._add_transaction("Withdrawal", -amount)
        return True
    
    def check_balance(self) -> float:
        """Return current balance"""
        return self.balance
    
    def _add_transaction(self, transaction_type: str, amount: float):
        """Add a transaction to history"""
        transaction = {
            "type": transaction_type,
            "amount": amount,
            "balance": self.balance,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.transaction_history.append(transaction)
    
    def get_transaction_history(self, limit: int = 10) -> List[Dict]:
        """Get recent transaction history"""
        return self.transaction_history[-limit:]
    
    def to_dict(self) -> Dict:
        """Convert account to dictionary for storage"""
        return {
            "account_number": self.account_number,
            "pin": self.pin,
            "name": self.name,
            "balance": self.balance,
            "transaction_history": self.transaction_history
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Account':
        """Create account from dictionary"""
        account = cls(
            data["account_number"],
            data["pin"],
            data["name"],
            data["balance"]
        )
        account.transaction_history = data.get("transaction_history", [])
        return account


class ATM:
    """ATM Machine class that manages accounts and transactions"""
    
    def __init__(self, data_file: str = "atm_data.json"):
        self.data_file = data_file
        self.accounts: Dict[str, Account] = {}
        self.current_account: Optional[Account] = None
        self.load_accounts()
    
    def load_accounts(self):
        """Load accounts from file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    for acc_data in data.get("accounts", []):
                        account = Account.from_dict(acc_data)
                        self.accounts[account.account_number] = account
            except Exception as e:
                print(f"Error loading accounts: {e}")
    
    def save_accounts(self):
        """Save accounts to file"""
        try:
            data = {
                "accounts": [acc.to_dict() for acc in self.accounts.values()]
            }
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving accounts: {e}")
    
    def create_account(self, account_number: str, pin: str, name: str, initial_deposit: float = 0.0) -> bool:
        """Create a new account"""
        if account_number in self.accounts:
            return False
        
        if len(pin) != 4 or not pin.isdigit():
            return False
        
        account = Account(account_number, pin, name, initial_deposit)
        if initial_deposit > 0:
            account._add_transaction("Initial Deposit", initial_deposit)
        
        self.accounts[account_number] = account
        self.save_accounts()
        return True
    
    def login(self, account_number: str, pin: str) -> bool:
        """Login to an account"""
        if account_number not in self.accounts:
            return False
        
        account = self.accounts[account_number]
        if account.verify_pin(pin):
            self.current_account = account
            return True
        return False
    
    def logout(self):
        """Logout from current account"""
        self.current_account = None
    
    def deposit(self, amount: float) -> bool:
        """Deposit money to current account"""
        if not self.current_account:
            return False
        
        result = self.current_account.deposit(amount)
        if result:
            self.save_accounts()
        return result
    
    def withdraw(self, amount: float) -> bool:
        """Withdraw money from current account"""
        if not self.current_account:
            return False
        
        result = self.current_account.withdraw(amount)
        if result:
            self.save_accounts()
        return result
    
    def check_balance(self) -> Optional[float]:
        """Check balance of current account"""
        if not self.current_account:
            return None
        return self.current_account.check_balance()
    
    def get_transaction_history(self, limit: int = 10) -> Optional[List[Dict]]:
        """Get transaction history of current account"""
        if not self.current_account:
            return None
        return self.current_account.get_transaction_history(limit)
    
    def transfer(self, to_account_number: str, amount: float) -> bool:
        """Transfer money to another account"""
        if not self.current_account:
            return False
        
        if to_account_number not in self.accounts:
            return False
        
        if amount <= 0 or amount > self.current_account.balance:
            return False
        
        to_account = self.accounts[to_account_number]
        
        # Perform transfer
        self.current_account.balance -= amount
        self.current_account._add_transaction(f"Transfer to {to_account_number}", -amount)
        
        to_account.balance += amount
        to_account._add_transaction(f"Transfer from {self.current_account.account_number}", amount)
        
        self.save_accounts()
        return True


def print_header():
    """Print ATM header"""
    print("\n" + "="*50)
    print("          WELCOME TO PYTHON ATM")
    print("="*50)


def print_menu():
    """Print main menu"""
    print("\n" + "-"*50)
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transfer Money")
    print("5. Transaction History")
    print("6. Logout")
    print("7. Exit")
    print("-"*50)


def print_login_menu():
    """Print login menu"""
    print("\n" + "-"*50)
    print("1. Login to Account")
    print("2. Create New Account")
    print("3. Exit")
    print("-"*50)


def main():
    """Main ATM application"""
    atm = ATM()
    
    print_header()
    
    while True:
        if not atm.current_account:
            # Login menu
            print_login_menu()
            choice = input("\nEnter your choice: ").strip()
            
            if choice == "1":
                # Login
                account_number = input("Enter Account Number: ").strip()
                pin = input("Enter PIN: ").strip()
                
                if atm.login(account_number, pin):
                    print(f"\n✓ Login successful! Welcome, {atm.current_account.name}")
                else:
                    print("\n✗ Invalid account number or PIN!")
            
            elif choice == "2":
                # Create account
                print("\n--- Create New Account ---")
                account_number = input("Enter Account Number: ").strip()
                name = input("Enter Your Name: ").strip()
                pin = input("Enter 4-digit PIN: ").strip()
                
                try:
                    initial_deposit = float(input("Enter Initial Deposit (0 or more): $"))
                    if initial_deposit < 0:
                        print("\n✗ Initial deposit cannot be negative!")
                        continue
                except ValueError:
                    print("\n✗ Invalid amount!")
                    continue
                
                if atm.create_account(account_number, pin, name, initial_deposit):
                    print(f"\n✓ Account created successfully!")
                    print(f"Account Number: {account_number}")
                    print(f"Name: {name}")
                    print(f"Initial Balance: ${initial_deposit:.2f}")
                else:
                    print("\n✗ Account creation failed! Account may already exist or PIN is invalid (must be 4 digits).")
            
            elif choice == "3":
                print("\nThank you for using Python ATM. Goodbye!")
                break
            
            else:
                print("\n✗ Invalid choice! Please try again.")
        
        else:
            # Main menu (logged in)
            print(f"\nAccount: {atm.current_account.name} ({atm.current_account.account_number})")
            print_menu()
            choice = input("\nEnter your choice: ").strip()
            
            if choice == "1":
                # Check balance
                balance = atm.check_balance()
                print(f"\n💰 Current Balance: ${balance:.2f}")
            
            elif choice == "2":
                # Deposit
                try:
                    amount = float(input("Enter amount to deposit: $"))
                    if atm.deposit(amount):
                        print(f"\n✓ Successfully deposited ${amount:.2f}")
                        print(f"New Balance: ${atm.check_balance():.2f}")
                    else:
                        print("\n✗ Deposit failed! Amount must be positive.")
                except ValueError:
                    print("\n✗ Invalid amount!")
            
            elif choice == "3":
                # Withdraw
                try:
                    amount = float(input("Enter amount to withdraw: $"))
                    if atm.withdraw(amount):
                        print(f"\n✓ Successfully withdrew ${amount:.2f}")
                        print(f"New Balance: ${atm.check_balance():.2f}")
                    else:
                        print("\n✗ Withdrawal failed! Insufficient balance or invalid amount.")
                except ValueError:
                    print("\n✗ Invalid amount!")
            
            elif choice == "4":
                # Transfer
                to_account = input("Enter recipient account number: ").strip()
                try:
                    amount = float(input("Enter amount to transfer: $"))
                    if atm.transfer(to_account, amount):
                        print(f"\n✓ Successfully transferred ${amount:.2f} to account {to_account}")
                        print(f"New Balance: ${atm.check_balance():.2f}")
                    else:
                        print("\n✗ Transfer failed! Check account number, amount, and balance.")
                except ValueError:
                    print("\n✗ Invalid amount!")
            
            elif choice == "5":
                # Transaction history
                history = atm.get_transaction_history()
                if history:
                    print("\n--- Transaction History ---")
                    print(f"{'Date & Time':<20} {'Type':<20} {'Amount':<15} {'Balance':<15}")
                    print("-" * 70)
                    for trans in history:
                        amount_str = f"${abs(trans['amount']):.2f}"
                        if trans['amount'] < 0:
                            amount_str = f"-{amount_str}"
                        else:
                            amount_str = f"+{amount_str}"
                        print(f"{trans['timestamp']:<20} {trans['type']:<20} {amount_str:<15} ${trans['balance']:.2f}")
                else:
                    print("\n✗ No transaction history available.")
            
            elif choice == "6":
                # Logout
                print(f"\n✓ Logged out successfully. Goodbye, {atm.current_account.name}!")
                atm.logout()
            
            elif choice == "7":
                # Exit
                print(f"\n✓ Logging out {atm.current_account.name}...")
                print("Thank you for using Python ATM. Goodbye!")
                break
            
            else:
                print("\n✗ Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
