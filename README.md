# Selenium UI Automation Framework

This project provides a robust and flexible UI automation framework built with Python, Selenium, and Pytest. It implements a Page Object Model (POM) for maintainability, custom logging for detailed execution insights, and enhanced Pytest reporting with automatic screenshot capture on test failures. The framework is designed to test web applications, demonstrated here with a local `practice_page.html`.

## Table of Contents

- [Selenium UI Automation Framework](#selenium-ui-automation-framework)
  - [Table of Contents](#table-of-contents)
  - [Features](#features)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Project Structure](#project-structure)
  - [Usage](#usage)
    - [Running All Tests](#running-all-tests)
    - [Generating HTML Reports](#generating-html-reports)
    - [Running Specific Tests (Optional)](#running-specific-tests-optional)
  - [Page Object Model (POM)](#page-object-model-pom)
  - [Custom Logging](#custom-logging)
  - [Enhanced Reporting](#enhanced-reporting)
  - [Data-Driven Testing](#data-driven-testing)
  - [Contributing](#contributing)
  - [License](#license)

## Features

*   **Page Object Model (POM)**: Enhances test readability, reusability, and maintainability by separating UI elements and interactions from test logic.
*   **Data-Driven Testing**: Supports running the same test logic with multiple sets of data, sourced from a CSV file.
*   **Custom Logging**: Provides detailed, timestamped logs to both a console and a file (`automation.log`), aiding in debugging and test analysis.
*   **Pytest Framework**: Leverages Pytest for test organization, execution, and reporting.
*   **WebDriver Management**: Handles browser setup (Edge WebDriver) and teardown using Pytest fixtures.
*   **Explicit Waits**: Utilizes Selenium's `WebDriverWait` to ensure reliable element interaction, reducing flakiness.
*   **Enhanced HTML Reporting**: Generates comprehensive HTML test reports with `pytest-html`.
*   **Screenshot on Failure**: Automatically captures screenshots for failed test cases, embedded directly into the HTML report for quick visual debugging.
*   **Cross-Browser Compatibility (Configurable)**: Currently configured for Microsoft Edge, but easily extendable to other browsers.

## Prerequisites

Before you begin, ensure you have the following installed:

*   **Python 3.8+**: Download and install from [python.org](https://www.python.org/downloads/).
*   **Microsoft Edge Browser**: Ensure you have Edge installed on your system.
*   **Microsoft Edge WebDriver**:
    *   Download the appropriate version of `msedgedriver.exe` that matches your Edge browser version from the [official Microsoft Edge WebDriver page](https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/).
    *   Place `msedgedriver.exe` in the root directory of this project or ensure its path is added to your system's PATH environment variable.

## Installation

1.  **Clone the repository (or download the files):**

    ```bash
    git clone <repository-url> # If applicable, otherwise skip this step
    cd selenium-automation-framework # Replace with your project folder name
    ```

2.  **Create and activate a virtual environment (recommended):**

    ```bash
    python -m venv venv
    # On Windows
    .\venv\Scripts\activate
    # On macOS/Linux
    source venv/bin/activate
    ```

3.  **Install the required Python packages:**

    ```bash
    pip install -r requirements.txt
    ```
    *(Note: A `requirements.txt` file is not explicitly provided in the input, but this is standard practice. You'd typically create it with `pip freeze > requirements.txt` after installing dependencies like `selenium`, `pytest`, `pytest-html`.)*

    Assuming you'll create a `requirements.txt` containing:
    ```
    selenium
    pytest
    pytest-html
    ```
    If not, you can install them manually:
    ```bash
    pip install selenium pytest pytest-html
    ```

## Project Structure

```
.
├── base_page.py              # Base class for all page objects, contains common Selenium actions.
├── conftest.py               # Pytest configurations, WebDriver fixture, and screenshot hook.
├── custom_logger.py          # Custom logging utility for structured output.
├── practice_page.html        # HTML page used for UI automation practice.
├── practice_page.py          # Page Object for practice_page.html, defines locators and specific actions.
├── test_practice.py          # Pytest test suite for practice_page.html, includes data-driven tests.
├── test_data.csv             # CSV file containing data for data-driven tests.
├── msedgedriver.exe          # Microsoft Edge WebDriver executable. (Download separately)
├── automation.log            # Log file generated during test execution.
├── report.html               # Pytest HTML report output.
└── README.md                 # Project documentation.
```

## Usage

### Running All Tests

To run all test cases and display detailed output in the console:

```bash
pytest -s -v
```

*   `-s`: Allows printing of statements (`print()` calls and log messages) during test execution.
*   `-v`: Enables verbose output, showing more detail about each test.

### Generating HTML Reports

To run tests and generate a comprehensive HTML report with embedded screenshots on failure:

```bash
pytest -s -v --html=report.html --self-contained-html
```

*   `--html=report.html`: Specifies the output file name for the HTML report.
*   `--self-contained-html`: Embeds all CSS and JavaScript into the HTML file, making it a single, portable file.

After execution, open `report.html` in your web browser to view the test results.

### Running Specific Tests (Optional)

You can run specific test files or tests by name:

*   **Run tests in a specific file:**
    ```bash
    pytest test_practice.py
    ```
*   **Run a specific test function:**
    ```bash
    pytest test_practice.py::test_all_features_data_driven
    ```
*   **Run tests matching a keyword:**
    ```bash
    pytest -k "form and dropdown"
    ```

## Page Object Model (POM)

The framework adheres to the Page Object Model (POM) design pattern:

*   **`base_page.py`**: Contains generic methods that can be used across any page object, such as `do_click`, `do_send_keys`, `get_element_text`, and `is_element_visible`. These methods incorporate explicit waits for robustness.
*   **`practice_page.py`**: Represents the `practice_page.html`. It inherits from `BasePage` and defines specific locators (using `By.ID`, `By.CSS_SELECTOR`, `By.XPATH`) and methods that interact with elements unique to this page, like `fill_form` and `select_car_and_terms`.

This separation ensures that if the UI changes, only the relevant page object needs to be updated, minimizing modifications to the test scripts.

## Custom Logging

The `custom_logger.py` module provides a `LogGen` class that configures a custom logger:

*   Logs are written to both the console (captured by Pytest and included in reports) and a file named `automation.log` in the project root.
*   The log file is cleared with each new test run (`mode="w"`).
*   Log messages include timestamps, log levels (e.g., INFO, ERROR), and the message itself, making it easy to track the flow of execution and identify issues.

Example log output:
```
05/15/2024 03:30:00 PM: INFO: --> [Action] Filling Form
05/15/2024 03:30:00 PM: INFO: Typed 'John Doe' into: ('id', 'fname')
05/15/2024 03:30:01 PM: INFO: Typed 'john.doe@example.com' into: ('css selector', '.email-input')
05/15/2024 03:30:01 PM: INFO: Clicked element: ('xpath', "//button[@id='submit-btn']")
```

## Enhanced Reporting

The `conftest.py` file contains a Pytest hook (`pytest_runtest_makereport`) that automatically captures a screenshot using the WebDriver whenever a test fails during its execution phase. These screenshots are then embedded directly into the `report.html` generated by `pytest-html`, providing invaluable visual context for failed tests.

## Data-Driven Testing

The `test_practice.py` file demonstrates data-driven testing using Pytest's `@pytest.mark.parametrize` decorator.

*   **`test_data.csv`**: This file (which you would create in the project root) holds multiple sets of test data.
    Example `test_data.csv`:
    ```csv
    name,email,car
    Alice Smith,alice@example.com,Volvo
    Bob Johnson,bob@test.com,Saab
    Charlie Brown,charlie@domain.net,Mercedes
    ```
*   The `get_data_from_csv()` helper function reads this CSV and provides the data to the parameterized test.
*   The `test_all_features_data_driven` test function then executes the same sequence of actions for each row in the CSV, allowing efficient testing of various scenarios with different inputs.

## Contributing

Feel free to fork this repository, open issues, or submit pull requests. Contributions are welcome!

## License

This project is open-source and available under the [MIT License](LICENSE).
*(Note: A LICENSE file is not provided in the input, but it's good practice to include one.)*