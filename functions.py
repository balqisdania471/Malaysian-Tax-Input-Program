import pandas as pd
import os

# File to store registered users
USER_FILE = "users.csv"


def register_user(user_id, ic_number):
    """
    Register a new user using User ID and IC number.
    """

    # Remove unnecessary spaces
    user_id = user_id.strip()
    ic_number = ic_number.strip()

    # Check whether User ID is empty
    if user_id == "":
        return False, "User ID cannot be empty."

    # Check IC number format
    if not ic_number.isdigit() or len(ic_number) != 12:
        return False, "IC number must contain 12 digits."

    # Create users.csv if it does not exist
    if not os.path.exists(USER_FILE):
        users = pd.DataFrame(columns=["User ID", "IC Number"])
        users.to_csv(USER_FILE, index=False)

    # Read existing user information
    users = pd.read_csv(USER_FILE, dtype=str)

    # Check for duplicate User ID
    if user_id in users["User ID"].values:
        return False, "User ID already exists."

    # Store new user information
    new_user = {
        "User ID": user_id,
        "IC Number": ic_number
    }

    # Convert dictionary into DataFrame
    new_user_df = pd.DataFrame([new_user])

    # Add new user to existing records
    users = pd.concat([users, new_user_df], ignore_index=True)

    # Save information into CSV
    users.to_csv(USER_FILE, index=False)

    return True, "Registration successful!"

def login_user(user_id, password):
    """
    Authenticate user using User Id and the last four digit of IC number
    """
    # users.csv exits
    if not os.path.exists(USER_FILE):
        return False, "No registered users found."

    # Read registered users
    users = pd.read_csv(USER_FILE, dtype=str)

    # Check whether User Id exists
    user = users[users["User ID"] == user_id.strip()]

    if user.empty:
        return False, "User ID not found"

    # registered IC number
    ic_number = user.iloc[0]["IC Number"]

    # Last 4 digit of IC number
    correct_password = ic_number[-4:]

    # Verify password 
    if password.strip() == correct_password:
        return True, "Login Successful!"

    return False, "Incorrect Password"

def calculate_chargeable_income(annual_income, total_tax_relief):
    """
    Calculate chargeable income.
    """
    chargeable_income = annual_income - total_tax_relief

    if chargeable_income < 0:
        chargeable_income = 0

    return round(chargeable_income, 2)

def calculate_tax_before_rebate(chargeable_income):
    """
    Calculate income tax based on YA 2026 tax rates.
    """
    tax_brackets = [
        (5000, 0.00),
        (20000, 0.01),
        (35000, 0.03),
        (50000, 0.06),
        (70000, 0.11),
        (100000, 0.19),
        (400000, 0.25),
        (600000, 0.26),
        (2000000, 0.28)
    ]
    tax = 0
    previous_limit = 0

    for limit, rate in tax_brackets:
        taxable_amount = min(chargeable_income, limit) - previous_limit

        if taxable_amount > 0:
            tax += taxable_amount * rate

        previous_limit = limit

        if chargeable_income <= limit:
            break

    if chargeable_income > 2000000:
        tax += (chargeable_income - 2000000) * 0.30

    return round(tax, 2)

def calculate_tax_rebate(chargeable_income, tax_before_rebate):
    """
    Calculate individual tax rebate
    """
    if chargeable_income <= 35000:
        rebate = min(400, tax_before_rebate)
    else :
        rebate = 0
    return round(rebate, 2)

def calculate_final_tax(tax_before_rebate, tax_rebate):
    """
    Calculate final tax payable
    """
    final_tax = tax_before_rebate - tax_rebate
    if final_tax < 0:
        final_tax = 0
    return round(final_tax, 2)

TAX_FILE = "tax_records.csv"

def save_tax_record(user_id, annual_income, total_tax_relief, chargeable_income, tax_before_rebate, tax_rebate, final_tax, 
                    test_case_id = ""):
    """
    Save tax calculate results into CSV.
    """
    columns = [
        "User ID",
        "Test Case ID",
        "YA",
        "Annual Income",
        "Total Tax Relief",
        "Chargeable Income",
        "Tax Before Rebate",
        "Tax Rebate",
        "Final Tax Payable"
    ]
    new_record = {
        "User ID": user_id,
        "Test Case ID": test_case_id,
        "YA": 2026,
        "Annual Income": annual_income,
        "Total Tax Relief": total_tax_relief,
        "Chargeable Income": chargeable_income,
        "Tax Before Rebate": tax_before_rebate,
        "Tax Rebate": tax_rebate,
        "Final Tax Payable": final_tax
    }

    new_record_df = pd.DataFrame([new_record], columns=columns)
    if os.path.exists(TAX_FILE):
        records = pd.read_csv(TAX_FILE)
        records = pd.concat([records, new_record_df], ignore_index=True)
    else :
        records = new_record_df
    records.to_csv(TAX_FILE, index=False)

    return "Tax record saved successfully!"

def view_tax_records(user_id):
    """
    Retrieve and display tax record for a user.
    """
    if not os.path.exists(TAX_FILE):
        return pd.DataFrame()
    records = pd.read_csv(TAX_FILE)

    if records.empty:
        return pd.DataFrame()

    user_records = records[records["User ID"] == user_id]

    return user_id