# Python & Django Tasks

This repository contains two projects developed : **Django Signals** and **Python Rectangle Iterator**.

## Repository Structure

```text
Accuknox/
├── rectangle_project/
│   └── rectangle.py
└── SignalProject/
    ├── manage.py
    ├── SignalProject/
    └── signals_app/
        ├── models.py
        ├── signals.py
        └── tests.py
```

---

# 1. Django Signals Project

## Overview

This project demonstrates the default behavior of Django signals using the built-in `post_save` signal. It uses practical test cases to understand signal execution, thread behavior, and database transactions.

### Question 1: Are Django signals synchronous or asynchronous by default?

**Answer: Django signals are synchronous by default.**

- When a signal is triggered, its receiver function executes immediately.
- The caller waits until the receiver function completes execution.
- A two-second delay (`time.sleep(2)`) is added inside the receiver to demonstrate synchronous execution.
- The execution time and output order confirm that the receiver finishes before the caller continues.

**Conclusion:** Django signals execute synchronously by default.

### Question 2: Do Django signals run in the same thread as the caller?

**Answer: Yes, Django signals normally run in the same thread as the caller by default.**

- The caller's thread ID is obtained using `threading.get_ident()`.
- The receiver function also retrieves its thread ID.
- Both thread IDs are printed and compared.
- Matching thread IDs confirm that the receiver executes in the same thread as the caller.

**Conclusion:** Django signal receivers execute in the same thread as the caller by default.

### Question 3: Do Django signals run in the same database transaction as the caller?

**Answer: Database operations performed by signal receivers can participate in the caller's active database transaction.**

- The caller starts a database transaction using `transaction.atomic()`.
- Creating a `DemoModel` object triggers the `post_save` signal, and the receiver creates a `SignalLog` record.
- Both database operations take place within the outer transaction.
- An intentional exception triggers a rollback, and the test verifies that both records are removed.

**Conclusion:** Database operations performed by Django signal receivers can participate in the caller's active database transaction.



# 2. Python Rectangle Project

## Overview

This project implements a Python `Rectangle` class that represents a rectangle using its length and width. It demonstrates Python's iterator protocol by making the Rectangle object iterable.

### Key Features

- **Rectangle Class:** Defines a custom class to represent a rectangle.
- **Constructor (`__init__`):** Initializes the rectangle with length and width.
- **Instance Attributes:** Stores the dimensions as `self.length` and `self.width`.
- **Iterator Method (`__iter__`):** Makes the Rectangle object iterable.
- **Generator (`yield`):** Returns the length and width one at a time as separate dictionaries.
- **Dictionary Output:** Represents each dimension in key-value format.

### Expected Output

```text
{'length': 15}
{'width': 8}
```


## Technologies Used

- Python
- Django
- SQLite
- Django Signals
- Python Iterators and Generators
- Database Transactions
