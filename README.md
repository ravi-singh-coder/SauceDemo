
# SauceDemo Selenium Automation Framework

This repository contains an **end-to-end UI automation framework** built using **Python, Selenium, and Pytest**. The framework automates and validates login and inventory functionality of the **SauceDemo** application.

---

## 🔗 Application Under Test

* **URL:** [https://www.saucedemo.com/](https://www.saucedemo.com/)

---

## ✅ Test Scenarios Implemented

### 🟢 Scenario 1: Successful Login

* Login with valid credentials (`standard_user` / `secret_sauce`)
* Verify successful navigation to Inventory page
* Validate that the application logo is visible

### 🔴 Scenario 2: Failed Login (Locked User)

* Login with locked user credentials (`locked_out_user`)
* Verify appropriate error message is displayed

### 📦 Scenario 3: Inventory Data Extraction

* Login with valid credentials
* Extract product names and prices from Inventory page
* Save extracted data into a JSON file
* Logout and verify redirection to Login page

---

## 🛠 Tech Stack

* **Language:** Python 3.11+
* **Automation Tool:** Selenium 4
* **Test Framework:** Pytest
* **Reporting:** Pytest-HTML
* **Driver Management:** WebDriver Manager

---

## 📁 Project Structure

```
saucedemo_selenium/
│
├── pages/
│   ├── __init__.py
│   ├── login_page.py
│   └── inventory_page.py
│
├── tests/
│   ├── __init__.py
│   ├── test_scenario1_successful_login.py
│   ├── test_scenario2_failed_login.py
│   └── test_scenario3_data_extraction.py
│
├── assets/
│
├── test_reports/
│   └── report_all.html
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Create Virtual Environment

```bash
python -m venv .venv
```

### 2️⃣ Activate Virtual Environment

**Windows:**

```powershell
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Execute Tests

### Run all test cases

```bash
pytest
```

### Recommended (Windows)

```bash
python -m pytest
```

### Run tests using markers

* Login tests:

```bash
pytest -m login
```

* Smoke tests:

```bash
pytest -m smoke
```

* Data extraction tests:

```bash
pytest -m extract
```

---

## 📊 Test Reports

* HTML report is generated automatically after execution
* Report location:

```
/test_reports/report_all.html
```

---

## ⚙️ Pytest Configuration

The `pytest.ini` file is used to:

* Configure custom markers
* Set project root in `PYTHONPATH`
* Enable HTML reporting

---

## ✔ Best Practices Followed

* Page Object Model (POM)
* Clear separation of test logic and page logic
* Reusable fixtures using `conftest.py`
* Custom pytest markers
* Clean and scalable project structure

---

## 📝 Important Notes

* Always run tests from the **project root directory**
* Ensure **Google Chrome** is installed
* WebDriver is handled automatically using WebDriver Manager

---

## 🚀 Future Enhancements

* Add explicit waits (`WebDriverWait`)
* Capture screenshots on test failure
* Integrate CI/CD using GitHub Actions
* Add BDD layer using Behave

---

## 👨‍💻 Author

Automation Engineer | Python | Selenium | Pytest

---

✅ **This framework is assignment-ready, interview-ready, and production-aligned.**
