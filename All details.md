
UNIT 1: Python Fundamentals, Strings & Tuples

### Q1.1: Menu-Driven Number Theory & Pattern Suite

**Explanation:**

This program implements a menu-driven application that performs various mathematical operations using Python fundamentals. It allows the user to check prime numbers, find prime factors, verify Armstrong and palindrome numbers, calculate GCD and LCM, and generate numeric pyramid patterns.

The program uses while loops for continuous menu execution, for loops for mathematical calculations and pattern generation, and if-elif-else statements for selecting operations. Explicit type casting converts user input into integers. Input validation prevents invalid entries.

The break statement terminates the program, continue handles invalid choices, and pass demonstrates a reserved option for future functionality.

**Concepts Used:** Data types, type casting, operators, conditional statements, loops, break, continue and pass.

**Outcome:** Understanding fundamental Python programming concepts through mathematical operations and pattern generation.




### Q1.2: Text Forensics & Password Policy Auditor

**Explanation:**

This program analyzes a user-entered paragraph and evaluates the strength of a password. It calculates the number of words, sentences, uppercase letters, lowercase letters, digits, spaces and special characters.

It identifies palindrome words, reverses words using string slicing and generates a masked preview to demonstrate data privacy.

The password is evaluated against five security rules: minimum length of 10 characters, uppercase and lowercase letters, at least one digit, at least one special character and no spaces. A strength score out of five is calculated based on the satisfied conditions.

**Concepts Used:** Strings, string slicing, built-in string methods, loops and conditional statements.

**Outcome:** Understanding text processing, string manipulation and basic password security validation.


UNIT 2: Python Collections, Modules & Functions

### Q2.1: Modular Retail Inventory & Billing System

**Explanation:**

This program implements a retail inventory and billing system using Python collections and custom modules. Product details such as product code, name, price, category and available stock are maintained using nested dictionaries.

A list stores the items added to the shopping cart, while sets identify unique purchased categories and compare them with promotional categories.

The program calculates the subtotal, applicable discounts, GST and final payable amount. It also updates available stock according to purchased quantities.

A separate helper module named billing_utils.py manages billing-related operations. The math and datetime modules support calculations and timestamp generation. Finally, a formatted invoice is displayed.

**Concepts Used:** Lists, sets, dictionaries, custom modules, standard libraries and functions.

**Outcome:** Understanding modular programming and Python collections through a practical retail billing application.



### Q2.2: Functional Data Pipeline & Recursive Toolkit

**Explanation:**

This program provides a menu-driven toolkit that demonstrates recursive functions and functional programming concepts.

Recursion is used to generate the Fibonacci sequence, calculate factorials, find the sum of list elements and perform binary search.

The program demonstrates default arguments, keyword arguments, local variables and global variables. A global operation counter tracks the number of operations performed.

A functional data pipeline processes a user-entered list by removing negative numbers, extracting even numbers and calculating squared and discounted values using lambda expressions, filter() and map() functions.

**Concepts Used:** Functions, recursion, lambda expressions, map(), filter(), default arguments, keyword arguments and variable scope.

**Outcome:** Understanding recursive problem-solving, reusable functions and functional data transformation.


UNIT 3: Object-Oriented Programming in Python
Q3.1: Multi-Account Banking Application
Explanation:

This program implements a banking application using object-oriented programming. A BankAccount class represents individual bank accounts and maintains account details, balances and transaction histories.

Encapsulation is implemented using a private balance variable and a protected account number. Class variables maintain the total number of accounts and the common bank interest rate.

The program provides methods for depositing money, withdrawing money, transferring money between accounts and displaying transaction history. Overdraft protection prevents withdrawals exceeding the available balance.

A class method updates the bank interest rate, while a static method validates account numbers. An interactive menu allows users to manage multiple bank accounts.

Concepts Used: Classes, objects, constructors, encapsulation, class variables, instance methods, class methods and static methods.

Outcome: Understanding object-oriented programming and secure data management through a banking application.
Q3.2: University Employee & Payroll System
Explanation:

This program implements a university employee payroll management system using inheritance and polymorphism.

A base class named Employee stores common employee information such as employee ID, name, department and base salary.

Three subclasses are derived from the Employee class:
- FullTimeEmployee calculates salary using base salary, HRA, DA and bonus.
- PartTimeEmployee calculates salary using hourly rate and working hours.
- Intern calculates salary using a fixed stipend and attendance factor.
Each subclass overrides the calculate_salary() method according to its salary calculation requirements.

Different employee objects are stored in a common list. Polymorphism allows the program to calculate salaries for different employee types using the same method name.

Finally, a monthly payroll report displays employee details, individual salaries and total university payroll expenditure.

Concepts Used: Classes, objects, inheritance, method overriding and polymorphism.

Outcome: Understanding inheritance and polymorphism through an employee salary management system.
UNIT 4: File Handling & Introduction to NumPy
Q4.1: Multi-File Log Analyzer & Report Generator
Explanation:

This program demonstrates file handling by generating and analyzing a sample server log file.

The server.log file contains at least 20 log entries with timestamps, severity levels and messages. The severity levels include INFO, WARNING and ERROR.

The program reads the log file and calculates the total number of lines, words, characters and occurrences of each severity level. It also identifies the five most frequently occurring words.

The analysis results are written into a formatted report.txt file. An execution timestamp is appended to audit.txt whenever the program runs.

The with statement ensures that files are properly opened and closed. Read, write and append modes are used for different file operations.

Concepts Used: File handling, read mode, write mode, append mode, context managers, dictionaries and text processing.

Output Files: server.log, report.txt and audit.txt.

Outcome: Understanding file operations and automated report generation through server log analysis.
Q4.2: Structured Data ETL Pipeline (CSV to JSON & XML)
Explanation:

This program implements an ETL (Extract, Transform and Load) pipeline for processing structured student data.

First, a CSV file containing at least 10 student records is created. Each record contains student ID, name, branch, score and status.

The program extracts records from the CSV file using Python's csv module. During the transformation stage, it calculates statistical information such as mean, minimum score, maximum score and record count for each group.

Records are filtered according to a defined score threshold. The cleaned records are then exported into JSON, XML and HTML formats.

The json module generates structured JSON data, xml.etree.ElementTree generates XML data, and HTML is used to create a styled tabular report.

Concepts Used: CSV handling, JSON handling, XML handling, HTML generation, data filtering and statistical calculations.

Output Files: students.csv, cleaned_data.json, cleaned_data.xml and report.html.

Outcome: Understanding structured data processing, ETL operations and conversion between different file formats.
UNIT 5: Data Manipulation & Visualization Using Pandas & Matplotlib
Q5.1: End-to-End Sales Data Cleaning & Aggregation
Explanation:

This program demonstrates data cleaning, manipulation and aggregation using the Pandas library.

A DataFrame containing at least 15 sales transactions is created with attributes such as order ID, date, region, category, product, units sold and unit price. Missing values and duplicate records are intentionally included to demonstrate data cleaning.

Duplicate records are removed using drop_duplicates(). Missing numerical values are replaced using the median, while missing categorical values are replaced using the mode.

The Total_Sales column is calculated by multiplying Units_Sold and Unit_Price using Pandas Series arithmetic and data alignment.

The loc and iloc methods are used for data selection and filtering. The groupby() and agg() functions calculate total, average and count of sales based on region and category. The describe() function generates descriptive statistics.

Finally, the cleaned sales data is exported into a CSV file.

Concepts Used: Pandas Series, DataFrames, data cleaning, indexing, data alignment, filtering, grouping and aggregation.

Output Files: sales_data.csv and cleaned_sales_data.csv.

Outcome: Understanding real-world data preprocessing and sales data analysis using Pandas.
Q5.2: Multi-Chart Student Performance Report
Explanation:

This program analyzes student academic performance using Pandas and Matplotlib.

A DataFrame containing at least 20 student records across five subjects is created. The program calculates subject-wise average marks, total marks, overall percentages and grade categories such as A, B, C, D and F.

Three different charts are generated to visualize student performance:
1. Bar Chart: Displays average marks obtained in each subject using colored bars and numerical value labels.
2. Pie Chart: Represents the percentage distribution of student grades. The largest grade category is highlighted using the explode feature.
3. Histogram: Displays the frequency distribution of students' overall percentages.
The charts include appropriate titles, labels, legends and styling. All three charts are saved as high-resolution PNG images.

Concepts Used: Pandas DataFrames, statistical calculations, Matplotlib, bar charts, pie charts, histograms and data visualization.

Output Files: student_data.csv, subject_averages.png, grade_distribution.png and percentage_histogram.png.

Outcome: Understanding academic data analysis and graphical representation using Pandas and Matplotlib.
