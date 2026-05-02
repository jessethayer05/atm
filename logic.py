from PyQt6.QtWidgets import *
import accounts
from gui import *
import csv

#checking = accounts.Account("Bob's Account")
#savings = accounts.SavingAccount("Bob's Savings")

checking = accounts.Account("Bob's Account")
savings = accounts.SavingAccount("Bob's Savings")

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.label_3.setText("")
        self.label.setText(f"{checking.get_name()}")
        self.label_2.setText("Checking")
        self.label_4.setText(f"${checking.get_balance():.2f}")
        self.label_5.setText(f"{savings.get_name()}")
        self.label_6.setText("Savings")
        self.label_7.setText(f"${savings.get_balance():.2f}")
        self.label_8.setText("")
        self.pushButton.clicked.connect(self.deposit)
        self.pushButton_2.clicked.connect(self.withdraw)
        self.actionOpen.triggered.connect(self.open)
        self.actionSave.triggered.connect(self.save)
        

    def deposit(self):
        try:
            try:
                amount = round(float(self.plainTextEdit.toPlainText()), 2)
            except ValueError:
                raise ValueError("Enter valid number")
            if self.radioButton.isChecked():
                checking.deposit(amount)
                self.label_4.setText(f"${checking.get_balance():.2f}")
                self.label_3.setText("")
                self.label_8.setText("Deposit successful!")
            elif self.radioButton_2.isChecked():
                savings.deposit(amount)
                self.label_7.setText(f"${savings.get_balance():.2f}")
                self.label_3.setText("")
                self.label_8.setText("Deposit successful!")
            else:
                self.label_8.setText("")
                self.label_3.setText("Select account")
        except ValueError as ve:
            self.label_8.setText("")
            self.label_3.setText(f"{ve}")

    def withdraw(self):
        try:
            try:
                amount = round(float(self.plainTextEdit.toPlainText()), 2)
            except ValueError:
                raise ValueError("Enter valid number")
            if self.radioButton.isChecked():
                checking.withdraw(amount)
                self.label_4.setText(f"${checking.get_balance():.2f}")
                self.label_3.setText("")
                self.label_8.setText("Withdraw successful!")
            elif self.radioButton_2.isChecked():
                savings.withdraw(amount)
                self.label_7.setText(f"${savings.get_balance():.2f}")
                self.label_3.setText("")
                self.label_8.setText("Withdraw successful!")
            else:
                self.label_8.setText("")
                self.label_3.setText("Select account")
        except ValueError as ve:
            self.label_8.setText("")
            self.label_3.setText(f"{ve}")

    def save(self):
        try:
            data = [
                ['Name', 'Balance', 'deposit_count'],
                [checking.get_name(), checking.get_balance(), ''],
                [savings.get_name(), savings.get_balance(), savings.get_count()]
            ]
            with open('data.csv', mode='w', newline='', encoding='utf-8') as file:
                csv_writer = csv.writer(file)
                csv_writer.writerows(data)
            self.label_3.setText("")
            self.label_8.setText("Save successful!")
        except:
            self.label_8.setText("")
            self.label_3.setText("Save failed")

    def open(self):
        try:
            with open('data.csv', mode='r', encoding='utf-8') as file:
                csv_reader = csv.reader(file)
                next(csv_reader)
                rows = list(csv_reader)
                checking.set_name(rows[0][0])
                checking.set_balance(float(rows[0][1]))
                savings.set_name(rows[1][0])
                savings.set_balance(float(rows[1][1]))
                self.label_4.setText(f"${checking.get_balance():.2f}")
                self.label_7.setText(f"${savings.get_balance():.2f}")
                savings.set_count(int(rows[1][2]))
            self.label_3.setText("")
            self.label_8.setText("Open successful!")
                    

        except Exception as err:
            self.label_8.setText("")
            self.label_3.setText(f"{err}")
