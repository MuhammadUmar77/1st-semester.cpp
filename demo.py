"""
Demo script for ATM System
This demonstrates the ATM functionality without user interaction
"""

from atm import ATM
import os


def print_section(title):
    """Print a section header"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)


def demo():
    """Run ATM demonstration"""
    # Clean up any existing demo data
    demo_file = "demo_atm_data.json"
    if os.path.exists(demo_file):
        os.remove(demo_file)
    
    # Create ATM instance
    atm = ATM(demo_file)
    
    print_section("ATM SYSTEM DEMONSTRATION")
    
    # Create accounts
    print_section("1. Creating Accounts")
    print("\nCreating account for Alice...")
    atm.create_account("ACC001", "1234", "Alice Johnson", 5000.0)
    print("✓ Account created: ACC001 - Alice Johnson - Balance: $5000.00")
    
    print("\nCreating account for Bob...")
    atm.create_account("ACC002", "5678", "Bob Smith", 3000.0)
    print("✓ Account created: ACC002 - Bob Smith - Balance: $3000.00")
    
    print("\nCreating account for Charlie...")
    atm.create_account("ACC003", "9012", "Charlie Brown", 1000.0)
    print("✓ Account created: ACC003 - Charlie Brown - Balance: $1000.00")
    
    # Login as Alice
    print_section("2. Login - Alice")
    if atm.login("ACC001", "1234"):
        print(f"✓ Successfully logged in as {atm.current_account.name}")
        print(f"  Account: {atm.current_account.account_number}")
        print(f"  Balance: ${atm.check_balance():.2f}")
    
    # Check balance
    print_section("3. Check Balance")
    balance = atm.check_balance()
    print(f"Current balance: ${balance:.2f}")
    
    # Deposit money
    print_section("4. Deposit Money")
    print("Depositing $1500.00...")
    if atm.deposit(1500.0):
        print(f"✓ Deposit successful!")
        print(f"  New balance: ${atm.check_balance():.2f}")
    
    # Withdraw money
    print_section("5. Withdraw Money")
    print("Withdrawing $800.00...")
    if atm.withdraw(800.0):
        print(f"✓ Withdrawal successful!")
        print(f"  New balance: ${atm.check_balance():.2f}")
    
    # Transfer money
    print_section("6. Transfer Money")
    print("Transferring $1000.00 to Bob (ACC002)...")
    if atm.transfer("ACC002", 1000.0):
        print(f"✓ Transfer successful!")
        print(f"  Alice's new balance: ${atm.check_balance():.2f}")
        print(f"  Bob's new balance: ${atm.accounts['ACC002'].balance:.2f}")
    
    # View transaction history
    print_section("7. Transaction History - Alice")
    history = atm.get_transaction_history()
    print(f"\n{'Date & Time':<20} {'Type':<25} {'Amount':<15} {'Balance':<15}")
    print("-" * 75)
    for trans in history:
        amount_str = f"${abs(trans['amount']):.2f}"
        if trans['amount'] < 0:
            amount_str = f"-{amount_str}"
        else:
            amount_str = f"+{amount_str}"
        print(f"{trans['timestamp']:<20} {trans['type']:<25} {amount_str:<15} ${trans['balance']:.2f}")
    
    # Logout
    print_section("8. Logout")
    print(f"Logging out {atm.current_account.name}...")
    atm.logout()
    print("✓ Logged out successfully")
    
    # Login as Bob
    print_section("9. Login - Bob")
    if atm.login("ACC002", "5678"):
        print(f"✓ Successfully logged in as {atm.current_account.name}")
        print(f"  Account: {atm.current_account.account_number}")
        print(f"  Balance: ${atm.check_balance():.2f}")
    
    # Bob's transaction history
    print_section("10. Transaction History - Bob")
    history = atm.get_transaction_history()
    print(f"\n{'Date & Time':<20} {'Type':<25} {'Amount':<15} {'Balance':<15}")
    print("-" * 75)
    for trans in history:
        amount_str = f"${abs(trans['amount']):.2f}"
        if trans['amount'] < 0:
            amount_str = f"-{amount_str}"
        else:
            amount_str = f"+{amount_str}"
        print(f"{trans['timestamp']:<20} {trans['type']:<25} {amount_str:<15} ${trans['balance']:.2f}")
    
    # Test error handling
    print_section("11. Error Handling Tests")
    
    print("\nAttempting to withdraw more than balance ($10000)...")
    if not atm.withdraw(10000.0):
        print("✗ Withdrawal failed (as expected) - Insufficient funds")
    
    print("\nAttempting to deposit negative amount (-$500)...")
    if not atm.deposit(-500.0):
        print("✗ Deposit failed (as expected) - Invalid amount")
    
    print("\nAttempting to transfer to non-existent account...")
    if not atm.transfer("ACC999", 100.0):
        print("✗ Transfer failed (as expected) - Account not found")
    
    atm.logout()
    
    print("\nAttempting to login with wrong PIN...")
    if not atm.login("ACC001", "0000"):
        print("✗ Login failed (as expected) - Invalid PIN")
    
    # Summary
    print_section("12. Final Account Summary")
    print(f"\n{'Account':<12} {'Name':<20} {'Balance':<15}")
    print("-" * 47)
    for acc_num, account in atm.accounts.items():
        print(f"{acc_num:<12} {account.name:<20} ${account.balance:.2f}")
    
    print_section("DEMONSTRATION COMPLETE")
    print("\nAll ATM features demonstrated successfully!")
    print(f"Data saved to: {demo_file}")
    print("\nTo run the interactive ATM, use: python3 atm.py")


if __name__ == "__main__":
    demo()
