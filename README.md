# 🧪 AdNabu QA Automation Assignment

## 🔹 Overview

This project demonstrates end-to-end test automation for the AdNabu Test Store using **Python + Selenium + Pytest**.
It covers both **test design (manual test cases)** and **test automation** for key user flows.

---

## 🔹 Tech Stack

* Python 3.x
* Selenium WebDriver
* Pytest
* WebDriver Manager
* Pytest HTML (for reporting)

---

## 🔹 Project Structure

```
adnabu-qa-assignment/
│
├── tests/
│   └── test_add_to_cart.py
│
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   ├── home_page.py
│   ├── search_results_page.py
│   ├── product_page.py
│   └── cart_page.py
│
├── utils/
│   └── driver_setup.py
│
├── test-cases/
│   ├── AdNabu_TestCases.xlsx
│   └── AdNabu_TestCases.docx
│
├── requirements.txt
├── report.html
├── README.md
```

---

## 🔹 Scenario Automated

**End-to-End Flow:**

1. Login to the store using password
2. Search for product **"ski wax"**
3. Select **"Selling Plans Ski Wax"**
4. Click **Add to Cart**
5. Validate:

    * Cart panel is displayed
    * Product is visible in cart
    * Checkout button is present

---

## 🔹 Test Design (Manual Test Cases)

Test cases are included in:

* 📄 Excel: `test-cases/AdNabu_TestCases.xlsx`
* 📄 Word: `test-cases/AdNabu_TestCases.docx`

Coverage includes:

* Product Search (positive, negative, edge cases)
* Add to Cart (positive, negative, edge cases)

---

## 🔹 Setup Instructions

### 1. Clone Repository

```
git clone https://github.com/sathishbsk2002/adnabu-qa-assignment.git
cd adnabu-qa-assignment
```

### 2. Create Virtual Environment (optional but recommended)

```
python -m venv .venv
.venv\Scripts\activate   # Windows
```

### 3. Install Dependencies

```
pip install -r requirements.txt
```

---

## 🔹 How to Run Tests

```
pytest tests/
```

---

## 🔹 Generate Test Report

```
pytest --html=report.html
```

👉 This generates an HTML report showing execution results.

---

## 🔹 Key Design Decisions

* **Page Object Model (POM)** used for better maintainability and reusability
* **Explicit waits** used instead of hardcoded sleeps to improve test stability
* Modular structure for scalability
* Clean separation of test logic and page actions

---

## 🔹 Improvements (Future Scope)

* Add logging (Python logging framework)
* Integrate CI/CD (GitHub Actions)
* Add cross-browser testing support
* Implement data-driven testing
* Add screenshots on failure

---

## 🔹 Author

**Sathish Kumar B**

---
