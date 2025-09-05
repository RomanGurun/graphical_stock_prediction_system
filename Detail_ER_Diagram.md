# Detailed ER Diagram & Schema for Stock Prediction Project

This document describes the database schema and entity relationships for your Django-based stock market prediction project. It includes the main models and their connections, suitable for future expansion.

---

## Entities & Relationships

### 1. Company

Represents a listed company whose stocks are tracked.

| Field Name   | Data Type | Description                  |
|--------------|-----------|------------------------------|
| id (PK)      | Integer   | Primary Key                  |
| name         | String    | Full company name            |
| symbol       | String    | Stock symbol (e.g., ADBL)    |

---

### 2. StockLog

Represents a daily record of stock data and prediction results.

| Field Name         | Data Type   | Description                                 |
|--------------------|------------|---------------------------------------------|
| id (PK)            | Integer    | Primary Key                                 |
| company (FK)       | ForeignKey | Reference to Company                        |
| date               | Date       | Date of the record                          |
| open_price         | Float      | Opening price of the stock                  |
| high_price         | Float      | Highest price of the day                    |
| low_price          | Float      | Lowest price of the day                     |
| close_price        | Float      | Closing price of the stock                  |
| volume             | Integer    | Number of shares traded                     |
| result             | Float      | Model prediction or result                  |
| percentage_change  | Float      | Percentage change in price                  |
| difference         | Float      | Difference between prices or calculated val |

---

### 3. User (Optional)

If you want to track which user made predictions or uploaded data.

| Field Name   | Data Type | Description                  |
|--------------|-----------|------------------------------|
| id (PK)      | Integer   | Primary Key                  |
| username     | String    | User’s login name            |
| email        | String    | User’s email address         |

---

### 4. PredictionHistory (Optional)

Tracks prediction actions by users.

| Field Name     | Data Type   | Description                  |
|----------------|------------|------------------------------|
| id (PK)        | Integer    | Primary Key                  |
| user (FK)      | ForeignKey | Reference to User            |
| stock_log (FK) | ForeignKey | Reference to StockLog        |
| timestamp      | DateTime   | When prediction was made      |
| predicted_value| Float      | Value predicted              |

---

## ER Diagram

```
+-----------+        +-----------+        +-------------------+
|  Company  |<------>| StockLog  |<------>| PredictionHistory |
+-----------+        +-----------+        +-------------------+
| id (PK)   |        | id (PK)   |        | id (PK)           |
| name      |        | company   |        | user              |
| symbol    |        | date      |        | stock_log         |
+-----------+        | ...       |        | timestamp         |
                     +-----------+        | predicted_value   |
                                           +-------------------+
                            ^
                            |
                      +-----------+
                      |   User    |
                      +-----------+
                      | id (PK)   |
                      | username  |
                      | email     |
                      +-----------+
```

- **Company** has many **StockLog** entries (One-to-Many).
- **User** can have many **PredictionHistory** entries (One-to-Many).
- **PredictionHistory** links **User** and **StockLog** (Many-to-One for both).

---

## Example Django Models

```python
# Company model
class Company(models.Model):
    name = models.CharField(max_length=100)
    symbol = models.CharField(max_length=10)

# StockLog model
class StockLog(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    date = models.DateField()
    open_price = models.FloatField()
    high_price = models.FloatField()
    low_price = models.FloatField()
    close_price = models.FloatField()
    volume = models.IntegerField()
    result = models.FloatField()
    percentage_change = models.FloatField()
    difference = models.FloatField()

# User model (Django's built-in User can be used)
from django.contrib.auth.models import User

# PredictionHistory model
class PredictionHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    stock_log = models.ForeignKey(StockLog, on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now_add=True)
    predicted_value = models.FloatField()
```

---

## Summary

- **Company**: Stores company info.
- **StockLog**: Stores daily stock data, linked to a company.
- **User**: (Optional) Tracks users.
- **PredictionHistory**: (Optional) Tracks user predictions for each stock log.

This schema is scalable and supports advanced features like user tracking and