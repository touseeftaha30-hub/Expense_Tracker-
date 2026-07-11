# 💰 Expense Tracker (Python + Tkinter)

A simple desktop application built with **Python** and **Tkinter** that helps users track their spending, manage their balance, and save their financial summary to a file — all through a clean graphical interface.

This project was built as part of my journey learning core Python concepts (Object-Oriented Programming, GUI development, and file handling) as a B.Sc. Artificial Intelligence student.

---

## 📋 Features

- **Set Starting Balance** — Enter your initial balance when the app launches
- **Add Expense** — Deduct an amount from your balance and keep a running total of spending
- **Add Balance** — Top up your balance at any time via a popup dialog
- **Live Balance Tracking** — Balance and total spent update instantly on screen
- **Input Validation** — Prevents invalid entries (non-numeric input, overspending, negative amounts)
- **Save to File** — Exports your final balance and total spending to `expenses.txt`

---

## 🖥️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core application logic |
| Tkinter | Graphical User Interface (GUI) |
| OOP (Classes) | Structuring the expense-tracking logic |
| File Handling | Saving session data to a `.txt` file |

No external libraries required — built entirely with Python's standard library.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.x installed on your system ([download here](https://www.python.org/downloads/))
- Tkinter (comes pre-installed with most Python installations)

### Installation & Usage

1. Clone this repository
   ```bash
   git clone https://github.com/touseeftaha30-hub/expense-tracker.git
   cd expense-tracker
   ```

2. Run the application
   ```bash
   python "Expense Tracker.py"
   ```

3. Enter your starting balance and start tracking your expenses!

---

## 📂 Project Structure

```
expense-tracker/
├── Expense Tracker.py   # Main application file (GUI + logic)
├── expenses.txt          # Auto-generated on save (stores session summary)
└── README.md              # Project documentation
```

---

## 🔮 Future Improvements

- [ ] Add expense categories (Food, Transport, Bills, etc.)
- [ ] Store detailed expense history instead of just totals
- [ ] Add data visualization (charts for spending breakdown)
- [ ] Migrate storage from plain text to a database (SQLite)
- [ ] Add date-wise filtering and monthly summaries

---

## 🧠 What I Learned

- Structuring an application using **classes and objects**
- Separating **core logic** from the **user interface**
- Handling **user input validation** to prevent crashes
- Building interactive GUIs with **Tkinter** (widgets, event handling, popups)
- Reading and writing to files in Python

---

## 👤 Author

**Taha**
B.Sc. Artificial Intelligence Student, UET Lahore

- GitHub: [@touseeftaha30-hub](https://github.com/touseeftaha30-hub)
- LinkedIn: [Connect with me](https://linkedin.com)

---

## 📄 License

This project is open source and available for anyone to use for learning purposes.
