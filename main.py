from functions import (
    register_user,
    login_user,
    calculate_chargeable_income,
    calculate_tax_before_rebate,
    calculate_tax_rebate,
    calculate_final_tax,
    save_tax_record,
    view_tax_records
)

def user_menu(user_id):
    while True:
        print("          USER MENU        ")
        print("1.Calculate Tax")
        print("2.View Tax Record")
        print("3.Logout")

        choice = input("Enter your choice:")

        if choice == "1":
            annual_income = float(input("Enter Annual Income (RM):"))
            total_tax_relief = float(input("Enter Total Tax Relief (RM):"))
            chargeable_income = calculate_chargeable_income(annual_income, total_tax_relief)
            tax_before_rebate = calculate_tax_before_rebate(chargeable_income)
            tax_rebate = calculate_tax_rebate(chargeable_income, tax_before_rebate)
            final_tax = calculate_final_tax(tax_before_rebate, tax_rebate)

            print("     TAX RESULT     ")
            print(f"Chargeable Income: RM {chargeable_income:.2f}")
            print(f"Tax Before Rebate: RM {tax_before_rebate:.2f}")
            print(f"Tax Rebate: RM {tax_rebate:.2f}")
            print(f"Final Tax Payable: RM {final_tax:.2f}")

            save_tax_record( user_id,
                            annual_income,
                            total_tax_relief,
                            chargeable_income,
                            tax_before_rebate,
                            tax_rebate,
                            final_tax)
            print("Tax record saved successfully!")

        elif choice == "2":
            records = view_tax_records(user_id)

            if records.empty:
                print("No tax records found.")
            else:
                print("     TAX RECORDS     ")
                print(records.to_string(index=False))

        elif choice == "3":
            print("Logged out successfully!")
            break
        else:
            print("Invalid choise. Please try again.")

def main():
    print(" MALAYSIAN TAX INPUT PROGRAM")
    print("          YA 2026")

    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        user_id = input("Enter User ID: ")
        ic_number = input("Enter IC Number: ")

        success, message = register_user(user_id, ic_number)
        print(message)

    elif choice == "2":
        user_id = input("Enter User ID: ")
        password = input("Enter password: ")

        success, message = login_user(user_id, password)
        print(message)
        if success: 
            user_menu(user_id)

    elif choice == "3":
        print("Thank you for using the program!")

    else:
        print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()