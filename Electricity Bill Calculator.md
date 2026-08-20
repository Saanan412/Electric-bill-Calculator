# Electricity Bill Calculator

## 1. Project Title

**Electricity Bill Calculator**

## 2. Problem Statement

The project is based on Problem 22 of the Learn Depth Machine Learning Internship Track 1 Project Challenge Library.

The application calculates electricity bills using different electricity consumption slabs, fixed charges, and late fees. It displays a complete bill breakdown and stores generated bills for later viewing.

## 3. Objective

The main objective is to develop a simple Python application that can:

- Calculate electricity charges according to consumed units.
- Apply different electricity slabs.
- Add fixed charges.
- Apply a late payment fee when required.
- Display the complete bill.
- Store generated bills in a JSON file.
- Display previously generated bills.
- Handle invalid user input.

## 4. Features

- Menu-driven interface
- Electricity slab calculation
- Fixed charges
- Late payment charges
- Bill breakdown
- Total bill calculation
- JSON file storage
- Bill history
- Input validation
- Exception handling
- Object-oriented programming

## 5. Technologies Used

- Python 3
- JSON
- Object-Oriented Programming
- File Handling

No paid software, API, database, or service is required.

## 6. Electricity Slabs

The application uses the following slab rates:

| Units | Rate |
|---|---:|
| 0–100 | Rs. 10/unit |
| 101–200 | Rs. 15/unit |
| 201–300 | Rs. 20/unit |
| Above 300 | Rs. 25/unit |

A fixed charge of Rs. 150 is added to every bill.

A late fee of Rs. 500 is added when the user selects late payment.

## 7. Installation / Setup

### Step 1

Install Python 3 on the computer.

### Step 2

Create the project folder:

```text
Electricity_Bill_Calculator
```

### Step 3

Place the following files inside the folder:

```text
main.py
bills.json
README.md
test_cases.md
project_report.md
```

### Step 4

Open Command Prompt or Terminal inside the project folder.

## 8. How to Run

Run:

```bash
python main.py
```

The application displays:

```text
1. Generate Bill
2. Show Bills
3. Exit
```

Select an option by entering its number.

## 9. Project Structure

```text
Electricity_Bill_Calculator/
│
├── main.py
├── bills.json
├── README.md
├── test_cases.md
├── project_report.md
└── screenshots/
```

### `main.py`

Contains the complete application logic, classes, functions, menu, validation, and bill calculation.

### `bills.json`

Stores generated electricity bills.

### `README.md`

Contains project information and instructions.

### `test_cases.md`

Contains testing scenarios and expected results.

### `project_report.md`

Contains the project development report.

### `screenshots/`

Contains screenshots demonstrating the application.

## 10. Testing

The application was tested using:

- Normal unit values
- Slab boundary values
- Values above 300 units
- Late payment
- Invalid numeric input
- Negative units
- Empty meter number
- Empty month
- Invalid menu choice
- Bill history

Detailed test cases are provided in `test_cases.md`.

## 11. Limitations

- Electricity rates are currently fixed in the Python code.
- The application is command-line based.
- There is no graphical user interface.
- Bills are stored locally in a JSON file.
- There is no user authentication.
- The application does not connect to a real electricity provider.

## 12. Future Improvements

Possible future improvements include:

- Making slab rates configurable through a file.
- Adding a graphical user interface.
- Adding bill search by meter number.
- Adding bill deletion and editing.
- Adding monthly reports.
- Exporting bills to PDF.
- Adding a database instead of JSON storage.

## 13. Conclusion

The Electricity Bill Calculator demonstrates Python fundamentals including functions, classes, conditional statements, loops, input validation, exception handling, dictionaries, and JSON file handling.

The application provides a simple and understandable solution for calculating and storing electricity bills.