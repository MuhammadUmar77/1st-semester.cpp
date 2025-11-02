"""
Unit tests for ATM System
Run with: python test_atm.py
"""

import unittest
import os
import json
from atm import Account, ATM


class TestAccount(unittest.TestCase):
    """Test cases for Account class"""
    
    def setUp(self):
        """Set up test account"""
        self.account = Account("12345", "1234", "Test User", 1000.0)
    
    def test_account_creation(self):
        """Test account creation"""
        self.assertEqual(self.account.account_number, "12345")
        self.assertEqual(self.account.name, "Test User")
        self.assertEqual(self.account.balance, 1000.0)
    
    def test_verify_pin_correct(self):
        """Test PIN verification with correct PIN"""
        self.assertTrue(self.account.verify_pin("1234"))
    
    def test_verify_pin_incorrect(self):
        """Test PIN verification with incorrect PIN"""
        self.assertFalse(self.account.verify_pin("0000"))
    
    def test_deposit_valid(self):
        """Test valid deposit"""
        result = self.account.deposit(500.0)
        self.assertTrue(result)
        self.assertEqual(self.account.balance, 1500.0)
    
    def test_deposit_invalid(self):
        """Test invalid deposit (negative amount)"""
        result = self.account.deposit(-100.0)
        self.assertFalse(result)
        self.assertEqual(self.account.balance, 1000.0)
    
    def test_withdraw_valid(self):
        """Test valid withdrawal"""
        result = self.account.withdraw(300.0)
        self.assertTrue(result)
        self.assertEqual(self.account.balance, 700.0)
    
    def test_withdraw_insufficient_funds(self):
        """Test withdrawal with insufficient funds"""
        result = self.account.withdraw(1500.0)
        self.assertFalse(result)
        self.assertEqual(self.account.balance, 1000.0)
    
    def test_withdraw_negative_amount(self):
        """Test withdrawal with negative amount"""
        result = self.account.withdraw(-100.0)
        self.assertFalse(result)
        self.assertEqual(self.account.balance, 1000.0)
    
    def test_check_balance(self):
        """Test balance checking"""
        self.assertEqual(self.account.check_balance(), 1000.0)
    
    def test_transaction_history(self):
        """Test transaction history tracking"""
        self.account.deposit(200.0)
        self.account.withdraw(100.0)
        history = self.account.get_transaction_history()
        self.assertEqual(len(history), 2)
        self.assertEqual(history[0]["type"], "Deposit")
        self.assertEqual(history[1]["type"], "Withdrawal")
    
    def test_to_dict(self):
        """Test account serialization"""
        data = self.account.to_dict()
        self.assertEqual(data["account_number"], "12345")
        self.assertEqual(data["name"], "Test User")
        self.assertEqual(data["balance"], 1000.0)
    
    def test_from_dict(self):
        """Test account deserialization"""
        data = {
            "account_number": "67890",
            "pin": "5678",
            "name": "Another User",
            "balance": 2000.0,
            "transaction_history": []
        }
        account = Account.from_dict(data)
        self.assertEqual(account.account_number, "67890")
        self.assertEqual(account.name, "Another User")
        self.assertEqual(account.balance, 2000.0)


class TestATM(unittest.TestCase):
    """Test cases for ATM class"""
    
    def setUp(self):
        """Set up test ATM"""
        self.test_file = "test_atm_data.json"
        if os.path.exists(self.test_file):
            os.remove(self.test_file)
        self.atm = ATM(self.test_file)
    
    def tearDown(self):
        """Clean up test file"""
        if os.path.exists(self.test_file):
            os.remove(self.test_file)
    
    def test_create_account_valid(self):
        """Test valid account creation"""
        result = self.atm.create_account("12345", "1234", "Test User", 1000.0)
        self.assertTrue(result)
        self.assertIn("12345", self.atm.accounts)
    
    def test_create_account_duplicate(self):
        """Test duplicate account creation"""
        self.atm.create_account("12345", "1234", "Test User", 1000.0)
        result = self.atm.create_account("12345", "5678", "Another User", 500.0)
        self.assertFalse(result)
    
    def test_create_account_invalid_pin(self):
        """Test account creation with invalid PIN"""
        result = self.atm.create_account("12345", "123", "Test User", 1000.0)
        self.assertFalse(result)
        
        result = self.atm.create_account("12345", "abcd", "Test User", 1000.0)
        self.assertFalse(result)
    
    def test_login_valid(self):
        """Test valid login"""
        self.atm.create_account("12345", "1234", "Test User", 1000.0)
        result = self.atm.login("12345", "1234")
        self.assertTrue(result)
        self.assertIsNotNone(self.atm.current_account)
    
    def test_login_invalid_account(self):
        """Test login with invalid account number"""
        result = self.atm.login("99999", "1234")
        self.assertFalse(result)
        self.assertIsNone(self.atm.current_account)
    
    def test_login_invalid_pin(self):
        """Test login with invalid PIN"""
        self.atm.create_account("12345", "1234", "Test User", 1000.0)
        result = self.atm.login("12345", "0000")
        self.assertFalse(result)
        self.assertIsNone(self.atm.current_account)
    
    def test_logout(self):
        """Test logout"""
        self.atm.create_account("12345", "1234", "Test User", 1000.0)
        self.atm.login("12345", "1234")
        self.atm.logout()
        self.assertIsNone(self.atm.current_account)
    
    def test_deposit(self):
        """Test deposit operation"""
        self.atm.create_account("12345", "1234", "Test User", 1000.0)
        self.atm.login("12345", "1234")
        result = self.atm.deposit(500.0)
        self.assertTrue(result)
        self.assertEqual(self.atm.check_balance(), 1500.0)
    
    def test_withdraw(self):
        """Test withdrawal operation"""
        self.atm.create_account("12345", "1234", "Test User", 1000.0)
        self.atm.login("12345", "1234")
        result = self.atm.withdraw(300.0)
        self.assertTrue(result)
        self.assertEqual(self.atm.check_balance(), 700.0)
    
    def test_transfer_valid(self):
        """Test valid transfer"""
        self.atm.create_account("12345", "1234", "User One", 1000.0)
        self.atm.create_account("67890", "5678", "User Two", 500.0)
        self.atm.login("12345", "1234")
        result = self.atm.transfer("67890", 200.0)
        self.assertTrue(result)
        self.assertEqual(self.atm.check_balance(), 800.0)
        self.assertEqual(self.atm.accounts["67890"].balance, 700.0)
    
    def test_transfer_invalid_account(self):
        """Test transfer to invalid account"""
        self.atm.create_account("12345", "1234", "User One", 1000.0)
        self.atm.login("12345", "1234")
        result = self.atm.transfer("99999", 200.0)
        self.assertFalse(result)
        self.assertEqual(self.atm.check_balance(), 1000.0)
    
    def test_transfer_insufficient_funds(self):
        """Test transfer with insufficient funds"""
        self.atm.create_account("12345", "1234", "User One", 1000.0)
        self.atm.create_account("67890", "5678", "User Two", 500.0)
        self.atm.login("12345", "1234")
        result = self.atm.transfer("67890", 1500.0)
        self.assertFalse(result)
        self.assertEqual(self.atm.check_balance(), 1000.0)
    
    def test_save_and_load_accounts(self):
        """Test saving and loading accounts"""
        self.atm.create_account("12345", "1234", "Test User", 1000.0)
        self.atm.login("12345", "1234")
        self.atm.deposit(500.0)
        
        # Create new ATM instance and load data
        new_atm = ATM(self.test_file)
        self.assertIn("12345", new_atm.accounts)
        self.assertEqual(new_atm.accounts["12345"].balance, 1500.0)
    
    def test_transaction_history(self):
        """Test transaction history retrieval"""
        self.atm.create_account("12345", "1234", "Test User", 1000.0)
        self.atm.login("12345", "1234")
        self.atm.deposit(200.0)
        self.atm.withdraw(100.0)
        history = self.atm.get_transaction_history()
        self.assertIsNotNone(history)
        self.assertGreaterEqual(len(history), 2)


def run_tests():
    """Run all tests"""
    print("="*60)
    print("Running ATM System Tests")
    print("="*60)
    
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test cases
    suite.addTests(loader.loadTestsFromTestCase(TestAccount))
    suite.addTests(loader.loadTestsFromTestCase(TestATM))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "="*60)
    print("Test Summary")
    print("="*60)
    print(f"Tests run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print("="*60)
    
    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    exit(0 if success else 1)
