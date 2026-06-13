Expense Tracker

A simple Python-based expense tracking system that helps users record, manage, and review their daily expenses using file handling.

 Features
Add new expenses (amount, category, description)
View all recorded expenses
Calculate total expenses
Save data to a file (expenses.txt)
Load data automatically on startup
Simple menu-based interface
 Project Structure
expense-tracker/
│
├── main.py
├── expenses.txt
└── README.md
 How to Run
Make sure Python is installed (3.x)
Run the program:
python main.py
 Notes
Data is stored in expenses.txt in CSV format:
amount,category,description
If the file does not exist, it will be created automatically.
Author

Ali Moradi