# Datasets for Stock Market Prediction

This folder contains CSV files with historical stock data for various companies. These datasets are used for training and evaluating the Multiple Linear Regression model in your project.

---

## Folder Structure

```
datasets/
├── ADBL.csv
├── BPCL.csv
├── CHCL.csv
├── EBL.csv
├── HBL.csv
├── NABIL.csv
├── NBL.csv
├── NMB.csv
├── SCB.csv
├── SHL.csv
```

---

## File Descriptions

Each CSV file is named after a company’s stock symbol and contains historical stock data. Typical columns in these files may include:

- **Date**: The date of the record.
- **Open**: Opening price of the stock.
- **High**: Highest price of the day.
- **Low**: Lowest price of the day.
- **Close**: Closing price of the stock.
- **Volume**: Number of shares traded.
- **Other Features**: May include calculated fields like difference, percentage change, etc.

### Example File: `ADBL.csv`
| Date       | Open  | High  | Low   | Close | Volume |
|------------|-------|-------|-------|-------|--------|
| 2021-01-01 | 350   | 355   | 345   | 352   | 10000  |
| ...        | ...   | ...   | ...   | ...   | ...    |

---

## Usage

- These datasets are loaded into the Django app or used in data analysis scripts for model training and prediction.
- You can add more CSV files for additional companies or update existing files with new data.

---

## How to Use

1. **Data Loading**  
   Use pandas or Django’s ORM to read and process these CSV files.

   ```python
   import pandas as pd
   df = pd.read_csv('datasets/ADBL.csv')
   ```

2. **Model Training**  
   Use the data for feature engineering and training your regression model.

3. **Updating Data**  
   To keep predictions accurate, regularly update these CSV files with the latest stock data.

---

## Notes

- Ensure the CSV files are formatted consistently for smooth data processing.
- Backup your datasets before making bulk changes.

---

## Summary

The `datasets` folder is the foundation for your stock market prediction model, providing the historical data needed for analysis and forecasting.
