name=input('What is your family name? ')
income=float(input('Tell your monthly income: '))
print('\n Fixed Expenses')
rent = float(input('Mortgage/Rent: '))
insurance = float(input('Insurance: '))
car_payment = float(input('Car Payment: '))
utilities = float(input('Utilities: '))
print('\n  Variable Expenses ')
groceries = float(input('Groceries: '))
childcare = float(input('Childcare: '))
activities = float(input('Family Activities: '))
print('\n Vacation Info ')
current_fund = float(input('Current Vacation Fund Balance: '))
vacation_cost = float(input('Target Vacation Cost: '))
months_until_vacation = int(input('Months Until Vacation Date: '))

fixed_expenses = rent + insurance + car_payment + utilities
variable_expenses = groceries + childcare + activities
total_expenses = fixed_expenses + variable_expenses
monthly_savings = income - total_expenses
savings_rate = (monthly_savings / income) * 100
projected_fund = current_fund + (monthly_savings * months_until_vacation)
total_needed = vacation_cost - current_fund
monthly_needed = total_needed / months_until_vacation
monthly_gap = monthly_savings - monthly_needed

emergency = savings_rate < 10
needs_improvement = 10 <= savings_rate < 15
stable = 15 <= savings_rate < 25
strong = savings_rate >= 25
vacation_affordable = projected_fund >= vacation_cost

print(f'\n{"="*50}')
print(f'Budget  and vacation analysis for the {name}')
print('\n Income and expenses breakdown(itemized) ')
print(f'Monthly Income: ${income:.2f}')
print(f'Fixed Expenses:')
print(f'  Mortgage/Rent: ${rent:.2f}')
print(f'  Car Payment:   ${car_payment:.2f}')
print(f'  Utilities:     ${utilities:.2f}')
print(f'Total Fixed Expenses: ${fixed_expenses:.2f}')

print(f'\n Variable Expenses:')
print(f'  Groceries:       ${groceries:.2f}')
print(f'  Childcare:       ${childcare:.2f}')
print(f'  Family Activities: ${activities:.2f}')
print(f'Total Variable Expenses: ${variable_expenses:.2f}')

print(f'\nTotal Monthly Expenses: ${total_expenses:.2f}')

print('\n Saving metrics ')
print(f'Monthly saving potental: ${monthly_savings:.2f}')
print(f'Savings rate percentage:  {savings_rate:.2f}%')
print(f'Current vacation fund: ${current_fund:.2f}')
print(f'Projected fund at vacation date: ${projected_fund:.2f}')

print('\n Vacation goal analysis')

print(f'Target Vacation Cost: ${vacation_cost:.2f}')
print(f'Total Needed: ${total_needed:.2f}')
print(f'Monthly Savings Needed: ${monthly_needed:.2f}')
print(f'Monthly shortfall/surplus: ${monthly_gap:.2f}')

print('\n Financial Health Indicators ')
print(f'Emergency (savings_rate < 10%): {emergency}')
print(f'Needs Improvement (10% ≤ rate < 15%): {needs_improvement}')
print(f'Stable (15% ≤ rate < 25%): {stable}')
print(f'Strong (rate ≥ 25%): {strong}')
print(f'Vacation Affordable: {vacation_affordable}')