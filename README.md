# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform addition of two floating-point numbers.",
      "The system shall perform subtraction of two floating-point numbers.",
      "The system shall perform multiplication of two floating-point numbers.",
      "The system shall perform division of two floating-point numbers.",
      "The system shall maintain the current calculation result.",
      "The system shall provide functionality to reset the calculator state.",
      "The system shall display a menu with available operations.",
      "The system shall handle user menu selection and number input.",
      "The system shall execute selected operations and display results.",
      "The system shall manage application startup and termination."
    ],
    "non_functional_requirements": [
      "Operations shall complete within 1 second.",
      "Application shall not exceed 50MB of RAM.",
      "Application shall start within 3 seconds.",
      "System shall handle all input errors gracefully without crashing.",
      "Arithmetic operations shall maintain floating-point precision.",
      "System shall continue operation after handling errors.",
      "Menu options shall be clearly labeled and numbered.",
      "System shall provide immediate feedback for all user actions.",
      "Error messages shall be clear and informative.",
      "Users shall be able to return to main menu after each operation.",
      "Application shall follow object-oriented design principles.",
      "Business logic shall be separated from user interface.",
      "Code shall include appropriate comments and documentation."
    ],
    "constraints": [
      "Application limited to basic arithmetic operations.",
      "No support for complex mathematical functions.",
      "Single-user application (no concurrent usage).",
      "No data persistence between application sessions.",
      "Limited to floating-point number precision.",
      "Platform: Cross-platform (Windows, macOS, Linux).",
      "Runtime: Python 3.x environment.",
      "Interface: Command-line terminal/console."
    ],
    "uml_entities": [
      {
        "name": "Calculator",
        "attributes": [
          "result: float"
        ],
        "methods": [
          "__init__()",
          "add(a: float, b: float): float",
          "subtract(a: float, b: float): float",
          "multiply(a: float, b: float): float",
          "divide(a: float, b: float): float",
          "getResult(): float",
          "clear(): void"
        ]
      },
      {
        "name": "CalculatorUI",
        "attributes": [
          "calculator: Calculator"
        ],
        "methods": [
          "__init__()",
          "start(): void",
          "showMenu(): void",
          "getNumberInput(prompt: str): float",
          "performCalculation(choice: str): void"
        ]
      }
    ],
    "relationships": [
      {
        "from": "CalculatorUI",
        "to": "Calculator",
        "type": "association",
        "label": "uses"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CalculatorUI",
          "type": "control"
        },
        {
          "name": "Calculator",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CalculatorUI",
          "message": "startApplication()"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "instantiate()"
        },
        {
          "order": 3,
          "from": "CalculatorUI",
          "to": "User",
          "message": "Display Welcome, Menu, Current Result"
        },
        {
          "order": 4,
          "from": "User",
          "to": "CalculatorUI",
          "message": "selectOperation(\"1\")"
        },
        {
          "order": 5,
          "from": "CalculatorUI",
          "to": "User",
          "message": "Request \"Enter first number:\""
        },
        {
          "order": 6,
          "from": "User",
          "to": "CalculatorUI",
          "message": "provideNumber(num1)"
        },
        {
          "order": 7,
          "from": "CalculatorUI",
          "to": "User",
          "message": "Request \"Enter second number:\""
        },
        {
          "order": 8,
          "from": "User",
          "to": "CalculatorUI",
          "message": "provideNumber(num2)"
        },
        {
          "order": 9,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "add(num1, num2)"
        },
        {
          "order": 10,
          "from": "Calculator",
          "to": "Calculator",
          "message": "calculate(num1 + num2) and storeResult()"
        },
        {
          "order": 11,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return currentResult"
        },
        {
          "order": 12,
          "from": "CalculatorUI",
          "to": "User",
          "message": "displayCalculationResult(\"num1 + num2 = result\")"
        },
        {
          "order": 13,
          "from": "CalculatorUI",
          "to": "User",
          "message": "Display Menu, Current Result (updated)"
        },
        {
          "order": 14,
          "from": "User",
          "to": "CalculatorUI",
          "message": "selectOperation(\"6\")"
        },
        {
          "order": 15,
          "from": "CalculatorUI",
          "to": "User",
          "message": "displayGoodbyeMessage()"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "User",
          "alias": "A1"
        }
      ],
      "system_boundary": {
        "name": "Calculator Application",
        "use_cases": [
          {
            "name": "Perform Addition",
            "alias": "UC1"
          },
          {
            "name": "Perform Subtraction",
            "alias": "UC2"
          },
          {
            "name": "Perform Multiplication",
            "alias": "UC3"
          },
          {
            "name": "Perform Division",
            "alias": "UC4"
          },
          {
            "name": "Clear Calculator",
            "alias": "UC5"
          },
          {
            "name": "Exit Application",
            "alias": "UC6"
          }
        ]
      },
      "associations": [
        {
          "from": "A1",
          "to": "UC1"
        },
        {
          "from": "A1",
          "to": "UC2"
        },
        {
          "from": "A1",
          "to": "UC3"
        },
        {
          "from": "A1",
          "to": "UC4"
        },
        {
          "from": "A1",
          "to": "UC5"
        },
        {
          "from": "A1",
          "to": "UC6"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-d2e9b575/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-d2e9b575/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
