
class Details:
    def __init__(self, name="", age=0):
        self.name = name
        self.age = age

    def getName(self):
        return self.name

    def getAge(self):
        return self.age



class Employee(Details):
    def __init__(self, name, age, employee_id, department):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.department = department

    def getEmployeeDetails(self):
        print("\n--- Employee Details ---")
        print(f"Name        : {self.getName()}")
        print(f"Age         : {self.getAge()}")
        print(f"Employee ID : {self.employee_id}")
        print(f"Department  : {self.department}")



class Patient(Details):
    def __init__(self, name, age, patient_id, disease):
        super().__init__(name, age)
        self.patient_id = patient_id
        self.disease = disease

    def getPatientDetails(self):
        print("\n--- Patient Details ---")
        print(f"Name        : {self.getName()}")
        print(f"Age         : {self.getAge()}")
        print(f"Patient ID  : {self.patient_id}")
        print(f"Disease     : {self.disease}")



print("Enter Employee Details:")
emp_name = input("Name: ")
emp_age = int(input("Age: "))
emp_id = input("Employee ID: ")
emp_dept = input("Department: ")
emp = Employee(emp_name, emp_age, emp_id, emp_dept)


print("\nEnter Patient Details:")
pat_name = input("Name: ")
pat_age = int(input("Age: "))
pat_id = input("Patient ID: ")
pat_disease = input("Disease: ")
pat = Patient(pat_name, pat_age, pat_id, pat_disease)


pat.getPatientDetails()