from abc import ABC,abstractmethod

class Employee:
    def __init__(self, employee_id, name):
        self.employee_id = employee_id
        self.name = name

    @abstractmethod
    def calculate_salary():
        pass

    @abstractmethod
    def get_status():
        pass

class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, base_salary, bonus):
        super().__init__(employee_id, name)
        self.base_salary = base_salary
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.bonus
    
    def get_status(self):
        return "Full-time"
    
class PartTimeEmployee(Employee):
    def __init__(self, employee_id, name, working_hours, hourly_rate):
        super().__init__(employee_id, name)
        self.working_hours = working_hours
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.working_hours * self.hourly_rate
    
    def get_status(self):
        return "Part-time"
    
class InternEmployee(Employee):
    def __init__(self, employee_id, name, allowance):
        super().__init__(employee_id, name)
        self.allowance = allowance

    def calculate_salary(self):
        return self.allowance
    
    def get_status(self):
        return "Intern"
    
def display_info(employees):
    print("--- DANH SÁCH NHÂN VIÊN ---")
    for i in employees:
        print(f"Mã NV: {i.employee_id}| Họ tên: {i.name} | Loại: {i.get_status()}")
        
def display_salaries(employees):
    print("--- BẢNG LƯƠNG NHÂN VIÊN ---")
    for i in employees:
        print(f"Mã NV: {i.employee_id}| Họ tên: {i.name} | Lương: {i.calculate_salary()}")

    
employees = [
    FullTimeEmployee("E001", "Nguyen Van A", 15000000, 3000000),
    PartTimeEmployee("E002", "Tran Thi B", 80, 50000),
    InternEmployee("E003", "Le Van C", 3000000)
]



if __name__ == "__main__":
    while True:
        choice = int(input("""=== EMPLOYEE SALARY MANAGER ===
1. Xem danh sách nhân viên
2. Tính lương toàn bộ nhân viên
3. Thoát chương trình
================================
Chọn chức năng (1-3): """))
        match choice:
            case 1:
                display_info(employees)
            case 2:
                display_salaries(employees)
            case 3:
                print("Thoát chương trình")
                break
            case _:
                print("Lỗi vui lòng nhập lại(1-4)")