# JcurveIQ Website - QA Automation Project

## 📜 Overview

This project is a demonstration of a professional test automation framework designed to test the public-facing website for JcurveIQ. The goal is to showcase a structured approach to quality assurance, including strategic test planning, detailed test case creation, and the development of a scalable automation suite for critical user paths.

This framework is built using industry-best-practices, including the **Page Object Model (POM)** to ensure the code is maintainable, readable, and scalable.

---

## 🚀 Key Features

### Automated Scenarios
-   **Redirection Handling:** Confirms that placeholder links in the footer (e.g., "About Us") correctly redirect to the "Coming Soon!" page.
-   **Dropdown Interaction:** Verifies that a user can successfully interact with and select an option from the "Assets Under Management" dropdown menu on the demo request form.

### Framework Features
-   **Page Object Model (POM):** Clean separation between test logic (`tests/`) and UI element locators (`page_objects/`), making the framework robust and easy to maintain.
-   **Externalized Test Data:** Manages the target URL in a `config.ini` file, removing hardcoded values from scripts.
-   **Cross-Browser Support:** Easily configurable to run tests on different browsers like Chrome and Firefox via a command-line flag.
-   **Scalable Structure:** Organized into logical modules to facilitate future expansion.

---

## 🛠️ Tech Stack & Tools

-   **Programming Language:** Python 3.10+
-   **Browser Automation:** Selenium
-   **Test Runner:** Pytest
-   **Configuration Management:** configparser

---

## 📁 Project Structure

The project is organized into a standard, scalable structure to promote maintainability.
```aiignore
JcurveIQ_Automation/
├── page_objects/              # Contains Page Object classes for each page
│   ├── __init__.py 
│   ├── base_page.py           # A base class with common page methods (e.g., clicks, waits)
│   └── home_page.py           # Locators and methods for the main homepage
├── tests/                     # Contains all test scripts
│   ├── test_navigation.py     # Tests for header/footer navigation and page redirections
│   └── test_demo_form.py      # Tests for the "Schedule Your Demo" form functionality
├── utils/                     # Helper utilities
│   ├── __init__.py 
│   └── config_reader.py       # Utility to read data from the config.ini file
├── conftest.py                # Pytest fixtures (e.g., browser setup and teardown)
├── config.ini                 # Configuration file for test data (URL, etc.)
├── requirements.txt           # Project dependencies to be installed
└── README.md                  
```



---

## 🏁 Getting Started

### Prerequisites
-   Python 3.10+ installed
-   Git installed
-   Google Chrome and/or Mozilla Firefox installed

### Installation & Setup

1.  **Clone the repository:**
    ```
    git clone [Your-GitHub-Repo-URL]
    ```

2.  **Navigate to the project directory:**
    ```
    cd JcurveIQ_Automation
    ```

3.  **Install the required dependencies:**
    ```
    pip install -r requirements.txt
    ```

---

## ▶️ How to Run the Tests

Tests are executed from the terminal using Pytest.

### Basic Execution
To run the entire test suite on the default browser (Chrome):
```
pytest -v
```
### Cross-Browser Execution
To run the tests on a specific browser, use the ```--browser``` flag:

1. **Run on Chrome:**
```aiignore
pytest -v --browser chrome
```
2. **Run on Firefox:**
```
pytest -v --browser firefox
```

---