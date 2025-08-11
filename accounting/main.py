import datetime
from application.salary import calculate_salary
from application.db.people import get_employees

if __name__ == '__main__':
    current_date = datetime.date.today()
    print(f"Текущая дата: {current_date}")

    salary_info = calculate_salary()
    print(f"Информация о зарплате: {salary_info}")

    employees = get_employees()
    print("Список сотрудников:")
    for employee in employees:
        print(employee)