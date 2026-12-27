class employee:
    salary=873
    increment=80
    @property
    def salaryafterincrement(self):
        return (self.salary+ (self.salary*self.increment/100))

e=employee()  
print(e.salaryafterincrement)