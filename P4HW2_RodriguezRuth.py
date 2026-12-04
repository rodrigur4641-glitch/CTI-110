# Ruth Rodriguez
# December 2,2026
# P3HW2
# Salary Calculator with loops 

# Request employees information
name = input("Enter employee's name or done to finish: ")


#Create accumulator variables for overtime pay, regular pay, gross pay, and employee count. 
overtime_pay_total = 0
regular_pay_total = 0
gross_pay_total = 0
employee_count = 0

while name != "done":
    # Add employee count plus 1 
    employee_count += 1
    # Ask for employee's info
    hours = float(input("How many hours did " +name+ " work this week? "))
    rate = float(input("What is " +name+ "'s pay rate? "))

    # Evaluate overtime 
    if hours > 40:
        # calculate the overtime hours 
        overtime_hours = hours - 40 
        # calculate the over pay 
        overtime_pay = overtime_hours * (rate * 1.5)
        # calculate the regular pay 
        regular_pay = 40 * rate 
        # calcuate the gross pay 
        gross_pay = regular_pay + overtime_pay 
    else:
        overtime_pay = 0
        overtime_hours = 0 
        regular_pay = hours * rate
        gross_pay = regular_pay

    # Add cumulator variables 
    overtime_pay_total += overtime_pay
    regular_pay_total += regular_pay
    gross_pay_total += gross_pay
    

    # Display the results 
    print("-----------------------------------------------------------------------------------------------")
    print("Employee Name: ", name)
    print(f'{"Hours Worked":<15}{"Pay Rate":<12}{"Overtime Pay":<15}{"Regular Pay":<15}{"Gross Pay":<15}')
    print("-----------------------------------------------------------------------------------------------")
    print(f'{hours:<15}{rate:<12}{overtime_pay:<15}{regular_pay:<15}{gross_pay:<15}')

    # Request employees information
    name = input("Enter employee's name or done to finish: ")


    print()
    print("-----------------------------------------------------------------------------------------------")
    print("Total number of employees entered: ", employee_count)
    print("Total amount paid for overtime: $", format(overtime_pay_total, ',.2f'))
    print("Total amount paid for regular hours: $", format(regular_pay_total, ',.2f'))
    print("Total amount paid in gross pay: $", format(gross_pay_total, ',.2f'))