import employee


name = input("Enter employee name:")
department = input("Enter employee department:")
employee.employee_details(name, department)

basic_salary = float(input("Enter basic salary:"))
bonus = float(input("Enter bonus:"))
employee.calculate_salary(basic_salary, bonus)