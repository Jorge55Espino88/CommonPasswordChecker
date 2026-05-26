# High-Performance Password Strength Checker 🔒

A security-auditing utility built in Python designed to cross-reference user credentials against a blacklist database of leaked or highly common passwords. This project focuses on high-efficiency data structures, optimized File I/O operations, and constant-time search complexities.

## 🚀 Key Features

* **$O(1)$ Constant-Time Lookups:** Converts linear list arrays into a native Python `set` (hash-table mapping), guaranteeing instantaneous lookup benchmarks regardless of the size of the password blacklist database.
* **Isolated File I/O Footprint:** Restructures data ingestion to load the external dictionary asset exactly once during the application initialization phase, eliminating repetitive disk read overheads.
* **Pythonic Input Filters:** Replaces manual string comparisons with explicit truth-value testing (`if not entry`) combined with `.strip()`, robustly catching accidental white-space submittals.
* **Defensive Resource Handling:** Wraps file stream pipelines inside `try-except` validation scopes to guarantee continuous, crash-free execution if localized dependencies go missing.

## 🛠️ Technical Stack

* **Language:** Python 3.x
* **Data Structures:** Hash Sets (`set`), Generative Array Mapping.
* **Concepts:** Big-O Complexity, Input Cleansing, Memory-Cached File Streams.

## 📦 Installation & Setup

1. Clone the project locally:
   git clone [https://github.com/YOUR_USERNAME/password-checker.git](https://github.com/YOUR_USERNAME/password-checker.git)
2. Ensure you have a passwords.txt file inside the root folder containing common strings (one password per line):
    123456
    password
    qwerty
3. Run the evaluation script:
    python main.py