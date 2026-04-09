# AdNabu QA Automation Assignment

## 🔹 Tech Stack

* Python
* Selenium WebDriver
* Pytest

---

## 🔹 Project Structure

```
python-selenium/
│
├── tests/
├── pages/
├── utils/
├── requirements.txt
├── README.md
```

---

## 🔹 Setup Instructions

1. Install Python (3.x)

2. Clone repository:

```
git clone <your-repo-link>
cd adnabu-qa-assignment
```

3. Install dependencies:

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

---

## 🔹 Scenario Automated

* Login to store
* Search for product "ski wax"
* Select product "Selling Plans Ski Wax"
* Add to cart
* Validate cart panel, product, and checkout option

---

## 🔹 Notes

* Used Page Object Model for maintainability
* Used explicit waits (no hardcoded sleeps)
* Modular and reusable code structure
