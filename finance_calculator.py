import math
# User inputs thier choice of calculator
print(" Investment - to calculate the amount of interest you'll earn on your investment.")
print(" Bond - to calculate the amount you'll have to pay on a home loan.")
calculator = input("Enter either 'Investment' or 'Bond' from the menu above to proceed: ")

calculator = calculator.lower()

# Works out the calculations for the investment
if calculator =="investment":
    Principal_amount=float(input("Enter the amount of money you are depositing: "))
    Interest_rate=float(input("Enter the interest rate (as a number): "))
    Investment_years=float(input("Enter the number of years that the money is being invested: "))
    interest_type=input("Enter either 'simple' or 'compound' to calculate the type of interest: ")

    if interest_type=="simple":
        A = Principal_amount * (1 + (Interest_rate/100) * Investment_years)
        print("The total amount after", Investment_years, "years will be:", A)

    elif interest_type == "compound":
        A = Principal_amount * math.pow((1 + (Interest_rate/100)), Investment_years)
        print("The total amount of interest after", Investment_years, "years will be:", A)

# Works out the calculations for the bond
elif calculator =="bond":
    Present_value=float(input("Enter the present value of the house: "))
    interest_rate=float(input("Enter the annual interest rate (as a number): "))
    Number_of_months=float(input("Enter the number of months you plan to take to repay the bond: "))

    monthley_rate= (interest_rate/100)/12
    monthly_payment=(monthley_rate * Present_value) / (1 - (1 + monthley_rate) ** (-Number_of_months))
    print("The amount you will have to pay each month is:", monthly_payment)

else:
    print("You have not entered a valid option. Please enter either 'Investment' or 'Bond'.")
