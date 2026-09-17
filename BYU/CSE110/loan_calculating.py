loan = int(input("Enter de rating of the loan (1-10): "))
credit_history = int(input("How is your credit history? (1-10): "))
income = int(input("How high is your income? (1-10): "))
down_payment = int(input("How large is your down payment? (1-10): "))

initial_loan = False

if loan >= 5:

    if credit_history >= 7 and income >= 7:
        initial_loan = True
    elif (credit_history >= 7 or income >= 7) and down_payment >= 5:
        initial_loan = True
    else:
        initial_loan = False
else: #loan < 5:
    if credit_history < 4:
        initial_loan = False
        print(f"The decision is: No")
    else:
        if income >= 7 or down_payment >= 7:
            initial_loan_loan = True
        elif income >= 4 and down_payment >= 4:
            initial_loan_loan = True
        else:
            initial_loan_loan = False

if initial_loan_loan:
    print("The decision is yes. This is a good loan.")
else:
    print("The decision is no. You should not loan this money.")
        




