import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
import sys
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_floats(self):
        self.assertEqual(self.calculator.add(2.5, 3.7), 6.2)
        self.assertEqual(self.calculator.getResult(), 6.2)

    def test_add_negative_and_positive_floats(self):
        self.assertEqual(self.calculator.add(-1.5, 4.0), 2.5)
        self.assertEqual(self.calculator.getResult(), 2.5)

    def test_subtract_positive_floats(self):
        self.assertEqual(self.calculator.subtract(10.5, 5.2), 5.3)
        self.assertEqual(self.calculator.getResult(), 5.3)

    def test_subtract_negative_floats(self):
        self.assertEqual(self.calculator.subtract(-5.0, -10.0), 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_multiply_positive_floats(self):
        self.assertEqual(self.calculator.multiply(2.5, 4.0), 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_multiply_positive_and_negative_floats(self):
        self.assertEqual(self.calculator.multiply(2.5, -4.0), -10.0)
        self.assertEqual(self.calculator.getResult(), -10.0)

    def test_divide_positive_floats(self):
        self.assertEqual(self.calculator.divide(10.0, 2.0), 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_negative_and_positive_floats(self):
        self.assertEqual(self.calculator.divide(-10.0, 2.0), -5.0)
        self.assertEqual(self.calculator.getResult(), -5.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero")

    def test_get_result(self):
        self.calculator.add(5.0, 3.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_clear(self):
        self.calculator.add(5.0, 3.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)
        self.held, sys.stdout = sys.stdout, StringIO()

    def tearDown(self):
        sys.stdout = self.held

    @patch('builtins.input', side_effect=['1', '2.5', '3.7', '6'])
    def test_add_operation_ui(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("Result: 6.2", output)
        self.assertEqual(self.calculator.getResult(), 6.2)

    @patch('builtins.input', side_effect=['2', '10.5', '5.2', '6'])
    def test_subtract_operation_ui(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("Result: 5.3", output)
        self.assertEqual(self.calculator.getResult(), 5.3)

    @patch('builtins.input', side_effect=['3', '2.5', '4.0', '6'])
    def test_multiply_operation_ui(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("Result: 10.0", output)
        self.assertEqual(self.calculator.getResult(), 10.0)

    @patch('builtins.input', side_effect=['4', '10.0', '2.0', '6'])
    def test_divide_operation_ui(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("Result: 5.0", output)
        self.assertEqual(self.calculator.getResult(), 5.0)

    @patch('builtins.input', side_effect=['4', '10.0', '0.0', '6'])
    def test_divide_by_zero_operation_ui(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("Error: Cannot divide by zero", output)
        self.assertEqual(self.calculator.getResult(), 0.0) #Should still be 0.0 because the prior calculation raised an exception

    @patch('builtins.input', side_effect=['5', '6'])
    def test_clear_operation_ui(self, mock_input):
        self.calculator.add(5.0, 3.0)
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("Calculator cleared.", output)
        self.assertEqual(self.calculator.getResult(), 0.0)

    @patch('builtins.input', side_effect=['7', '6'])
    def test_invalid_choice_ui(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("Invalid choice. Please try again.", output)

    @patch('builtins.input', side_effect=['1', 'abc', '5.0', '6'])
    def test_invalid_number_input_ui(self, mock_input):
         self.ui.start()
         output = sys.stdout.getvalue().strip()
         self.assertIn("Invalid input. Please enter a number.", output)

    @patch('builtins.input', side_effect=['1', '5.0', 'def', '6'])
    def test_second_invalid_number_input_ui(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("Invalid input. Please enter a number.", output)

    def test_calculator_ui_default_calculator(self):
        ui = CalculatorUI()
        self.assertIsInstance(ui.calculator, Calculator)
        self.assertEqual(ui.calculator.getResult(), 0.0)

if __name__ == '__main__':
    unittest.main()