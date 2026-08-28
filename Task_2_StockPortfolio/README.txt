# 📈 Stock Portfolio Tracker

## 📌 Project Overview

Stock Portfolio Tracker is a professional graphical desktop application developed using Python and CustomTkinter.

The application allows users to manage their stock investments, calculate portfolio value, track profit or loss, search and filter investments, and save portfolio data to a text file.

## 🎯 Objective

The main objective of this project is to create a simple and user-friendly application for tracking stock investments using Python programming concepts such as dictionaries, user input, arithmetic operations, GUI development, and file handling.

## ✨ Features

* 📊 Professional Dashboard
* ➕ Add new stock investments
* 💼 View portfolio holdings
* 💰 Calculate total invested amount
* 📈 Calculate current portfolio value
* 🟢 Track profit and loss
* 🔍 Search stocks
* 🔽 Sort and filter investments
* 🗑️ Remove investments
* 👀 View available stocks
* 📊 Portfolio analytics
* 📈 Portfolio allocation chart
* 💾 Save portfolio data to a text file

## 🛠️ Technologies Used

* Python
* CustomTkinter
* Matplotlib
* Dictionaries
* File Handling
* Basic Arithmetic
* Object-Oriented / GUI Programming Concepts

## ⚙️ How It Works

The application uses a manually defined stock-price dictionary. Users can select a stock, enter the quantity and purchase price, and add the investment to their portfolio.

The application then calculates:

**Invested Amount**

Quantity × Purchase Price

**Current Value**

Quantity × Current Stock Price

**Profit / Loss**

Current Value − Invested Amount

## 📋 Example

If the user purchases:

* Stock: AAPL
* Quantity: 10
* Purchase Price: $160
* Current Price: $180

Then:

Invested Amount = 10 × $160 = $1,600

Current Value = 10 × $180 = $1,800

Profit = $1,800 − $1,600 = $200

## 💾 Data Storage

The portfolio can be saved in `portfolio.txt` using Python file handling.

## ▶️ How to Run

Make sure Python is installed on your system.

Open the project folder in VS Code and run:

```text
python stockport.py
```

The graphical Stock Portfolio Tracker application will open.

## 📁 Project Structure

```text
Task_2_StockPortfolio/
│
├── stockport.py
├── portfolio.txt
└── README.txt
```

## ⚠️ Note

This project uses manually defined stock prices as required by the simplified CodeAlpha task. It does not fetch live stock-market prices from the internet.

## 👨‍💻 Project

**CodeAlpha Internship – Task 2**

**Project:** Stock Portfolio Tracker
