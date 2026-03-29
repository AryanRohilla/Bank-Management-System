import streamlit as st
import json
import random
import string
from pathlib import Path

# ------------------ BANK CLASS ------------------
class Bank:
    database = "data.json"

    def __init__(self):
        self.data = self.load_data()

    def load_data(self):
        if Path(self.database).exists():
            with open(self.database) as f:
                return json.load(f)
        return []

    def save_data(self):
        with open(self.database, "w") as f:
            json.dump(self.data, f, indent=4)

    def generate_account(self):
        return ''.join(random.choices(string.ascii_letters + string.digits, k=7))

    def create_account(self, name, age, email, pin):
        if age < 18 or len(str(pin)) != 4:
            return "Invalid age or PIN"

        account = {
            "name": name,
            "age": age,
            "email": email,
            "pin": pin,
            "accountNo": self.generate_account(),
            "balance": 0
        }

        self.data.append(account)
        self.save_data()
        return account

    def get_user(self, acc, pin):
        for user in self.data:
            if user["accountNo"] == acc and user["pin"] == pin:
                return user
        return None

    def deposit(self, acc, pin, amount):
        user = self.get_user(acc, pin)
        if not user:
            return "User not found"

        if amount > 10000:
            return "Limit exceeded"

        user["balance"] += amount
        self.save_data()
        return "Deposit successful"

    def withdraw(self, acc, pin, amount):
        user = self.get_user(acc, pin)
        if not user:
            return "User not found"

        if user["balance"] < amount:
            return "Insufficient balance"

        user["balance"] -= amount
        self.save_data()
        return "Withdrawal successful"

    def delete_account(self, acc, pin):
        user = self.get_user(acc, pin)
        if not user:
            return "User not found"

        self.data.remove(user)
        self.save_data()
        return "Account deleted"


# ------------------ STREAMLIT UI ------------------
st.title("🏦 Bank Management System")

bank = Bank()

menu = st.sidebar.selectbox("Menu", [
    "Create Account",
    "Deposit",
    "Withdraw",
    "Check Details",
    "Delete Account"
])

# ------------------ CREATE ACCOUNT ------------------
if menu == "Create Account":
    st.header("Create Account")

    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1)
    email = st.text_input("Email")
    pin = st.text_input("PIN", type="password")

    if st.button("Create"):
        result = bank.create_account(name, age, email, int(pin))
        if isinstance(result, dict):
            st.success("Account Created!")
            st.write(result)
        else:
            st.error(result)

# ------------------ DEPOSIT ------------------
elif menu == "Deposit":
    st.header("Deposit Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Deposit"):
        result = bank.deposit(acc, int(pin), amount)
        st.success(result)

# ------------------ WITHDRAW ------------------
elif menu == "Withdraw":
    st.header("Withdraw Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Withdraw"):
        result = bank.withdraw(acc, int(pin), amount)
        st.success(result)

# ------------------ CHECK DETAILS ------------------
elif menu == "Check Details":
    st.header("Account Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Show"):
        user = bank.get_user(acc, int(pin))
        if user:
            st.json(user)
        else:
            st.error("User not found")

# ------------------ DELETE ------------------
elif menu == "Delete Account":
    st.header("Delete Account")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Delete"):
        result = bank.delete_account(acc, int(pin))
        st.warning(result)