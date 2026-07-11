import tkinter as tk
from tkinter import messagebox, simpledialog


class Expense:
    """Core logic class -- same as your console version, just reused here."""

    def __init__(self, bal):
        self.balance = bal
        self.spent = 0

    def spend(self, amount):
        if self.balance <= 0:
            return False, "Balance is zero. Cannot spend further."
        if amount > self.balance:
            return False, "Amount is more than your remaining balance."
        self.balance -= amount
        self.spent += amount
        return True, "Expense added successfully."

    def add_balance(self, amount):
        # Simply increases balance -- no validation needed since
        # adding money can't cause negative balance issues
        self.balance += amount
        return True, "Balance added successfully."

    def save_to_file(self):
        with open("expenses.txt", "w") as f:
            f.write("Remaining Balance: " + str(self.balance) + "\n")
            f.write("Total Spent: " + str(self.spent) + "\n")


class ExpenseTrackerApp:
    """Tkinter GUI wrapper around the Expense class."""

    def __init__(self, root):
        self.root = root
        self.root.title("Expense Tracker")
        self.root.geometry("400x400")
        self.root.resizable(False, False)

        self.expense = None  # will hold the Expense object once balance is set

        self.build_start_screen()

    # ---------- SCREEN 1: Ask for starting balance ----------
    def build_start_screen(self):
        self.start_frame = tk.Frame(self.root, padx=20, pady=20)
        self.start_frame.pack(expand=True)

        tk.Label(self.start_frame, text="Expense Tracker", font=("Arial", 18, "bold")).pack(pady=10)
        tk.Label(self.start_frame, text="Enter your starting balance:", font=("Arial", 12)).pack(pady=5)

        self.balance_entry = tk.Entry(self.start_frame, font=("Arial", 12), justify="center")
        self.balance_entry.pack(pady=5)

        tk.Button(self.start_frame, text="Start", font=("Arial", 12),
                  command=self.start_tracking, bg="#4CAF50", fg="white").pack(pady=15)

    def start_tracking(self):
        value = self.balance_entry.get()
        if not value.isdigit():
            messagebox.showerror("Invalid Input", "Please enter a valid number.")
            return

        self.expense = Expense(int(value))
        self.start_frame.destroy()   # remove screen 1
        self.build_main_screen()     # show screen 2

    # ---------- SCREEN 2: Main tracker screen ----------
    def build_main_screen(self):
        self.main_frame = tk.Frame(self.root, padx=20, pady=20)
        self.main_frame.pack(expand=True, fill="both")

        tk.Label(self.main_frame, text="Expense Tracker", font=("Arial", 18, "bold")).pack(pady=10)

        # Labels that update dynamically
        self.balance_label = tk.Label(self.main_frame, text="", font=("Arial", 14))
        self.balance_label.pack(pady=5)

        self.spent_label = tk.Label(self.main_frame, text="", font=("Arial", 14))
        self.spent_label.pack(pady=5)

        self.update_labels()

        # Entry field for new expense amount
        tk.Label(self.main_frame, text="Amount to spend:", font=("Arial", 11)).pack(pady=(15, 0))
        self.amount_entry = tk.Entry(self.main_frame, font=("Arial", 12), justify="center")
        self.amount_entry.pack(pady=5)

        tk.Button(self.main_frame, text="Add Expense", font=("Arial", 12),
                  command=self.add_expense, bg="#2196F3", fg="white").pack(pady=10)

        # New button to top-up balance
        tk.Button(self.main_frame, text="Add Balance", font=("Arial", 12),
                  command=self.add_balance, bg="#FF9800", fg="white").pack(pady=5)

        tk.Button(self.main_frame, text="Save & Exit", font=("Arial", 12),
                  command=self.save_and_exit, bg="#f44336", fg="white").pack(pady=5)

    def update_labels(self):
        self.balance_label.config(text=f"Current Balance: {self.expense.balance}")
        self.spent_label.config(text=f"Total Spent: {self.expense.spent}")

    def add_expense(self):
        value = self.amount_entry.get()
        if not value.isdigit():
            messagebox.showerror("Invalid Input", "Please enter a valid number.")
            return

        success, message = self.expense.spend(int(value))
        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Error", message)

        self.amount_entry.delete(0, tk.END)  # clear the input box
        self.update_labels()

    def add_balance(self):
        # Using a popup dialog here instead of the main entry box,
        # so it doesn't get mixed up with the "spend" amount field
        amount = simpledialog.askinteger("Add Balance", "Enter amount to add:")

        if amount is None:   # user pressed Cancel
            return
        if amount <= 0:
            messagebox.showerror("Invalid Input", "Please enter a positive number.")
            return

        success, message = self.expense.add_balance(amount)
        messagebox.showinfo("Success", message)
        self.update_labels()

    def save_and_exit(self):
        self.expense.save_to_file()
        messagebox.showinfo("Saved", "Data saved to expenses.txt")
        self.root.destroy()


# ---------- Run the app ----------
if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTrackerApp(root)
    root.mainloop()