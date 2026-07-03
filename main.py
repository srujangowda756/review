from abc import ABC,abstractmethod

class Employee(ABC):
    def __init__(self,id,name,email):
        self.id=id
        self.name=name
        self.email=email
    
    @abstractmethod
    def calculateSalary(self):
        pass


class RegularEmployee(Employee):
    def __init__(self,id,name,email):
        super().__init__(id,name,email)
        self._base_salary=0
        
    def setBaseSalary(self,base_salary):
        if base_salary>0:
            self._base_salary=base_salary
        else:
            print("Invalid salary")
    
    def calculateSalary(self):
        return f"employee salary is {self._base_salary}"

class Manager(Employee):
    def __init__(self, id, name, email):
        super().__init__(id, name, email)
        self._base_salary=0
    
    def setBaseSalary(self,base_salary):
        if base_salary>0:
            self._base_salary=base_salary
        else:
            print("Invalid salary")
    
    def calculateSalary(self):
        return f"Manager salary is {self._base_salary*1.2}"

class Contractor(Employee):
    def __init__(self, id, name, email,hours_worked,hour_rate):
        super().__init__(id, name, email)
        self.hours_worked=hours_worked
        self.hour_rate=hour_rate
    
    def calculateSalary(self):
        return self.hour_rate*self.hours_worked
    

manager=Manager(1,"s","dffref@mail.com")
manager.setBaseSalary(100)

emp1=RegularEmployee(1,"a","example@gmail.com")
emp1.setBaseSalary(100)
print(emp1.calculateSalary())
emp2=Manager(2,"b","example@gmail.com")
emp2.setBaseSalary(100)
print(emp2.calculateSalary())
emp3=Contractor(3,"c","example@gmail.com",10,10)
print(emp3.calculateSalary())