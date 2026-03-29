# Bank Management System

A comprehensive bank management system built in Python, featuring both a command-line interface (CLI) and a graphical user interface (GUI) using Streamlit. This project allows users to perform basic banking operations such as creating accounts, depositing and withdrawing money, checking account details, and managing accounts.

## Features

### Core Banking Operations
- **Create Account**: Register new bank accounts with user details (name, age, email, PIN)
- **Deposit Money**: Add funds to an account (maximum deposit limit: $10,000)
- **Withdraw Money**: Withdraw funds from an account (subject to available balance)
- **Check Account Details**: View complete account information
- **Delete Account**: Permanently remove an account

### Additional Features (CLI Version)
- **Update Account Details**: Modify name, email, and PIN

### Security Features
- PIN-based authentication (4-digit PIN required)
- Age verification (minimum 18 years)
- Account number generation (unique 7-character alphanumeric codes)

## Project Structure

```
Bank Management System/
├── app.py          # Streamlit GUI application
├── main.py         # Command-line interface application
├── data.json       # JSON database for storing account data
└── README.md       # Project documentation
```

## Requirements

- Python 3.6 or higher
- Streamlit (for GUI version)

## Installation

1. **Clone or Download** the project files to your local machine.

2. **Install Dependencies**:
   ```bash
   pip install streamlit
   ```

3. **Ensure Python Environment**:
   - Make sure Python is installed and accessible from your command line.
   - The project uses standard library modules: `json`, `random`, `string`, `pathlib`

## Usage

### GUI Version (Recommended)

1. **Run the Application**:
   ```bash
   streamlit run app.py
   ```

2. **Access the Interface**:
   - Open your web browser and navigate to the URL displayed in the terminal (usually `http://localhost:8501`)
   - Use the sidebar menu to select operations

3. **Available Operations**:
   - **Create Account**: Fill in the form with name, age, email, and PIN
   - **Deposit**: Enter account number, PIN, and deposit amount
   - **Withdraw**: Enter account number, PIN, and withdrawal amount
   - **Check Details**: Enter account number and PIN to view account information
   - **Delete Account**: Enter account number and PIN to delete the account

### CLI Version

1. **Run the Application**:
   ```bash
   python main.py
   ```

2. **Follow Prompts**:
   - Select an option from the menu (1-6)
   - Enter required information as prompted
   - Follow on-screen instructions

3. **Available Operations**:
   - Create account
   - Deposit money
   - Withdraw money
   - Show account details
   - Update account details
   - Delete account

## Data Storage

- All account data is stored in `data.json` as a JSON array of account objects
- Each account contains: name, age, email, PIN, account number, and balance
- Data persists between application runs

## Security Notes

- PINs are stored in plain text (for educational purposes only)
- In a production environment, implement proper encryption and security measures
- Account numbers are randomly generated but not cryptographically secure

## Limitations

- No concurrent access handling (single-user system)
- No transaction history logging
- Basic validation only
- No interest calculations or advanced banking features

## Contributing

This is an educational project. Feel free to enhance it with additional features like:
- Transaction history
- Interest calculations
- Multi-user support
- Improved security
- Database integration

## License

This project is for educational purposes. Use at your own discretion.