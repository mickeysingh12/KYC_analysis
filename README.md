# Payout Status Monitor Project

## Overview
This project automates the tracking of daily payouts and reconciliation of transactions using SQL, Python, and Excel.

## Features
- Creates a MySQL database and table for payouts.
- Fetches today's payout transactions.
- Flags payout statuses as 'OK' or 'CHECK'.
- Generates an Excel report with summary and detailed transactions.
- Easy to configure and run.
- [Dataset](https://drive.google.com/drive/folders/10KEdryyGYeGqNldWVRyf14c5i9gfjtKl?usp=sharing)

## Setup Instructions

### 1. Database Setup
- Ensure MySQL is installed and running.
- Run the SQL schema to create the database and table:
  ```bash
  mysql -u root -p < schema.sql
  ```
- Update the database credentials in `payout_status_monitor.py` if needed.

### 2. Install Python Dependencies
Run the following command to install required packages:
```bash
pip install pandas openpyxl SQLAlchemy PyMySQL
```

### 3. Run the Script
Execute the Python script to generate the payout report:
```bash
python payout_status_monitor.py
```

### 4. Output
- The script generates an Excel file named like `Payout_Report_YYYY-MM-DD.xlsx`.
- The file contains two sheets:
  - **Summary**: Aggregated payout status counts and sums.
  - **Detailed_Transactions**: All payout transactions for the day.

## Interactive Usage

### Check Database Connection
You can test the database connection by running:
```python
import sqlalchemy
engine = sqlalchemy.create_engine("mysql+pymysql://root:password@localhost/payout_monitor")
connection = engine.connect()
print("Connection successful!")
connection.close()
```

### Modify Query
To change the query for fetching payouts, edit the `query` variable in `payout_status_monitor.py`.

### Customize Report
You can customize the Excel report generation by modifying the pandas DataFrame operations in the script.

## Troubleshooting

- **MySQL connection errors:** Verify your username, password, and database name.
- **Missing Python packages:** Ensure all dependencies are installed.
- **Permission issues:** Run the terminal or command prompt as administrator if needed.

## Contributing
Feel free to fork the repository and submit pull requests for improvements.

## License
This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Abhishek Singh**  
📧 [mickeysingh883@gmail.com]  
🔗 [LinkedIn](https://linkedin.com/in/abhishek-singh-44a4391a0) | [GitHub](https://github.com/mickeysingh12)

*For any questions or issues, please open an issue on the GitHub repository.*
