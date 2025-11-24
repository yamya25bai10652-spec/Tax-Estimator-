def calculate_tax(income):
    if income <= 300000:
        return 0
    elif income <= 700000:
        return (income - 300000) * 0.05
    elif income <= 1000000:
        return (400000 * 0.05) + (income - 700000) * 0.10
    else:
        return (400000 * 0.05) + (300000 * 0.10) + (income - 1000000) * 0.15
        
tax_deduction=0

while True:
    print("\n===== TAX ESTIMATOR MENU =====")
    print("1. Calculate Tax")
    print("2. Exit")

    choice = int(input("Enter your choice (1 or 2): "))

    if choice == 1:
        income = float(input("Enter your annual income (₹): "))
        tax_deduction = float(input("Enter your TAX Deduction"))
        tax = (calculate_tax(income))-tax_deduction
        print("Estimated Tax: ₹",tax)

    elif choice == 2:
        print("Exiting... Thank you!")
        break

    else:
        print("Invalid choice! Please try again.")