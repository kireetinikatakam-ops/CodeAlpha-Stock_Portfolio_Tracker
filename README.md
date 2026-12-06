# 📊 Stock Portfolio Tracker

A simple Python-based Stock Portfolio Tracker that calculates the total investment value of stocks based on predefined stock prices and user-entered quantities.

This project helps users track their stock investments, calculate individual stock values, and view their overall portfolio investment through a simple console-based application.

## 📌 Internship Information

- **Organization:** CodeAlpha
- **Internship Domain:** Python Programming
- **Project:** Stock Portfolio Tracker
- **Task:** Task 2

This project was developed as part of my CodeAlpha Python Internship. It provided practical experience in Python programming, data handling, conditional statements, loops, and basic financial calculations.

## ✨ Features

- Predefined stock prices using a Python dictionary.
- Accepts stock names and share quantities from users.
- Calculates individual stock investment values.
- Calculates the total portfolio investment.
- Handles invalid stock names.
- Displays a portfolio summary.
- Option to save portfolio details in a text file.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Editor:** VS Code
- **Version Control:** Git and GitHub

## 📚 Python Concepts Used

- **Dictionaries:** Store stock names and their predefined prices.
- **Lists:** Store portfolio details.
- **Loops:** Process multiple stock entries.
- **Conditional Statements:** Validate stock names.
- **User Input:** Accept stock names and quantities.
- **String Methods:** Convert stock names into uppercase.
- **F-Strings:** Format portfolio details.
- **File Handling:** Save portfolio results in a text file.
- **Arithmetic Operations:** Calculate individual and total investments.

## ⚙️ How It Works

1. The program stores predefined stock prices in a dictionary.
2. The user enters the number of stocks they want to track.
3. The user provides the stock name and quantity.
4. The program checks whether the stock exists in the dictionary.
5. It retrieves the corresponding stock price.
6. It calculates the investment value for each stock.
7. It adds individual investments to calculate the total portfolio value.
8. The user can optionally save the results in a text file.

## 🧮 Calculation Formula

**Individual Stock Investment:**

`Investment = Stock Price × Quantity`

**Total Portfolio Investment:**

`Total Investment = Sum of All Individual Investments`

## 💻 Sample Stock Prices

The following predefined stock prices are used in the program:

| Stock Symbol | Price |
|---|---:|
| AAPL | 180 |
| TSLA | 250 |
| MSFT | 400 |
| GOOGL | 170 |

*Note: These are sample predefined prices used for this project, not real-time stock market prices.*

## ▶️ Sample Input

```text
===== STOCK PORTFOLIO TRACKER =====

How many stocks do you want to enter? 2

Enter stock name: AAPL
Enter quantity: 2

Enter stock name: TSLA
Enter quantity: 3
```

## 📤 Sample Output

```text
===== STOCK PORTFOLIO TRACKER =====

Stock Price: 180
Investment: 360

Stock Price: 250
Investment: 750

===== PORTFOLIO SUMMARY =====

AAPL - 2 shares - 360
TSLA - 3 shares - 750

-----------------------------
Total Investment: 1110

Do you want to save the result? (yes/no): yes

Portfolio saved successfully!

Thank you for using Stock Portfolio Tracker!
```

## ❌ Invalid Stock Example

```text
Enter stock name: XYZ
Enter quantity: 5

Stock not found!
```

## 🚀 How to Run the Project

**Prerequisites:**
- Python installed on your system.
- A code editor such as VS Code.

**Steps:**

1. Clone this repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project folder:

```bash
cd Stock-Portfolio-Tracker
```

3. Run the Python program:

```bash
python stock_portfolio.py
```

No external Python libraries are required.

## 📁 Project Structure

```text
Stock-Portfolio-Tracker/
│
├── stock_portfolio.py
├── README.md
└── .gitignore
```

## 💾 Output File

If the user chooses to save the portfolio, the program creates a `portfolio.txt` file containing:

- Stock names
- Share quantities
- Individual investment values
- Total portfolio investment

## 🎯 Learning Outcomes

Through this project, I practised:

- Working with Python dictionaries and lists.
- Taking and processing user input.
- Using loops and conditional statements.
- Performing calculations using user-provided data.
- Implementing basic file handling.
- Organizing and documenting a Python project.

## 👩‍💻 Author

**Kireetini Katakam**

GitHub: [kireetinikatakam-ops](https://github.com/kireetinikatakam-ops)

---

⭐ If you find this project interesting, feel free to explore the repository!
