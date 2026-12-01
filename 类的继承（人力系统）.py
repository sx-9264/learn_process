#人力系统
#-员工分为两类：全职员工FullTimeEmployee、兼职员工PartTimeEmployee
#-全职和兼职都有“姓名 name”、“工号 id”属性
# 都具备“打印信息print_info”（打印姓名、工号）方法
#-全职有“月薪monthly_salary”属性
# 兼职有“日薪daily_salary”属性、“每月工作天数work_days”的属性
#-全职和兼职都有“计算月薪calculate_monthly_pay”的方法，但具体计算过程不一样

class Employee:
    def __init__(self,name,employee_id):
        self.name = name
        self.employee_id = employee_id
    def print_info(self):
        print(f"员工名字：{self.name},工号：{self.employee_id}")

class FullTimeEmployee(Employee):
    def __init__(self,name,employee_id,monthly_salary):
        super().__init__(name,employee_id)
        self.monthly_salary = monthly_salary

    def calculate_monthly_salary(self):
        return self.monthly_salary

class PartiTimeEmployee(Employee):
    def __init__(self,name,employee_id,daily_salary,work_days):
        super().__init__(name,employee_id)
        self.work_days = work_days
        self.daily_salary = daily_salary

    def calculate_work_days(self):
        return self.daily_salary * self.work_days

zhangsan = FullTimeEmployee("张三","1001",6000)
lisi = PartiTimeEmployee("李四","1002",230,15)
zhangsan.print_info()
lisi.print_info()
print(zhangsan.calculate_monthly_salary())
print(lisi.calculate_work_days())