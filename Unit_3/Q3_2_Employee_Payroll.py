# Name: Aditi Kumari
# Roll Number: RU-25-10072
# Unit: 3
# Question Number: 3.2
# Program: University Employee & Payroll System

class Employee:
    def __init__(self,emp_id,name,department,base_salary):
        self.emp_id=emp_id; self.name=name; self.department=department; self.base_salary=base_salary
    def calculate_salary(self): return self.base_salary
    def display_info(self): print(f'{self.emp_id:6} {self.name:15} {self.department:12} {self.calculate_salary():10.2f}')
class FullTimeEmployee(Employee):
    def __init__(self,emp_id,name,department,base_salary,hra,da,bonus):
        super().__init__(emp_id,name,department,base_salary); self.hra=hra; self.da=da; self.bonus=bonus
    def calculate_salary(self): return self.base_salary+self.hra+self.da+self.bonus
class PartTimeEmployee(Employee):
    def __init__(self,emp_id,name,department,hourly_rate,hours):
        super().__init__(emp_id,name,department,0); self.hourly_rate=hourly_rate; self.hours=hours
    def calculate_salary(self): return self.hourly_rate*self.hours
class Intern(Employee):
    def __init__(self,emp_id,name,department,stipend,attendance):
        super().__init__(emp_id,name,department,stipend); self.attendance=attendance
    def calculate_salary(self): return self.base_salary*self.attendance
employees=[FullTimeEmployee('E01','Ananya','CSE',40000,8000,4000,2000),PartTimeEmployee('E02','Rohan','Math',500,40),Intern('E03','Meera','IT',10000,.9)]
print('MONTHLY PAYROLL (INR)')
for e in employees: e.display_info()
print('Total expenditure:',sum(e.calculate_salary() for e in employees))
