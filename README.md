# Junior Python Developer Assessment

## Overview

This project implements the three tasks from the assessment brief:

1. **Database setup and sample data loading**
2. **REST API endpoint returning customer and order data**
3. **ETL script exporting active customer order data to CSV**

The solution is implemented using **Python and Django** with **SQLite** as the database for simplicity.

---

# Project Structure

```
uosassessment/
│
├─ api/
│  ├─ migrations/
│  ├─ management/
│  │   └─ commands/
│  │       └─ seed_data.py
│  ├─ scripts/
│  │   └─ export_active_customers.py
│  ├─ models.py
│  ├─ views.py
│  └─ urls.py
│
├─ uosassessment/
│  ├─ settings.py
│  └─ urls.py
│
├─ manage.py
├─ requirements.txt
└─ README.md
```

---

# Setup Instructions

### 1. Create a virtual environment

```
python -m venv venv
```

Activate the environment.

Windows:

```
venv\Scripts\activate
```

---

### 2. Install dependencies

```
pip install -r requirements.txt
```

---

### 3. Apply database migrations

This creates the database schema.

```
python manage.py migrate
```

---

### 4. Load sample data

The project includes a management command that inserts sample customers and orders.

```
python manage.py seed_data
```

This script is **repeatable** and clears existing data before inserting the sample dataset.

---

# Task 1 – Database Setup

Two models were implemented:

### Customer

Fields:

* id
* first_name
* surname
* email
* status (active / archived / suspended)

### Order

Fields:

* id
* customer (foreign key to Customer)
* product_name
* quantity
* unit_price

Django migrations are used to create the database tables.

Sample data is inserted using the management command:

```
python manage.py seed_data
```

---

# Task 2 – REST API

A simple API endpoint returns a single customer and their associated orders.

### Endpoint

```
GET /api/customers/<customer_id>/
```

### Example request

```
http://127.0.0.1:8000/api/customers/1/
```

### Example response

```
{
  "id": 1,
  "first_name": "Alice",
  "surname": "Smith",
  "email": "alice@example.com",
  "status": "active",
  "orders": [
    {
      "id": 1,
      "product_name": "Laptop",
      "quantity": 1,
      "unit_price": "899.99"
    }
  ]
}
```

---

# Task 3 – ETL Export Script

A standalone script performs an **Extract–Transform–Load** process.

Run the script with:

```
python api/scripts/export_active_customers.py
```

The script performs the following steps:

### Extract

* Select customers with `status = active`
* Include only customers with orders

### Transform

* Create `full_name` from first name and surname
* Calculate `total_order_value` as `quantity * unit_price`

### Load

* Export the transformed data to a CSV file

Output location:

```
output/active_customers.csv
```

Example output:

```
customer_id,full_name,email,order_id,product_name,quantity,unit_price,total_order_value
1,Alice Smith,alice@example.com,1,Laptop,1,899.99,899.99
```

---

# Design Choices

**Django**

Django was chosen because it provides:

* an ORM for relational data modelling
* migrations for schema management
* simple routing for building API endpoints
* easy integration with standalone scripts

**SQLite**

SQLite was used because it requires no external setup and is suitable for demonstration purposes.

---

# Assumptions

* A customer may have zero or more orders
* Only customers with status `"active"` are included in the ETL export
* Each order represents a single product purchase

---

# Possible Improvements

If this were extended into a production system, possible improvements include:

* Using **Django REST Framework** for API serialization
* Adding automated tests
* Adding Docker for reproducible environments
* Implementing pagination and filtering for the API
* Scheduling the ETL process using a task scheduler
