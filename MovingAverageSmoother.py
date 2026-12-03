class Hospital:
    def __init__(self, name):
        self.name = name
        self.staff = []

    def add_staff(self, member):
        self.staff.append(member)

    def count_staff(self):
        return len(self.staff)

    def count_doctors(self):
        count = 0
        for member in self.staff:
            if isinstance(member, Doctor):
                count += 1
        return count

    def count_nurses(self):
        count = 0
        for member in self.staff:
            if isinstance(member, Nurse):
                count += 1
        return count

    def print_doctors(self):
        for member in self.staff:
            if isinstance(member, Doctor):
                print(member)

    def print_nurses(self):
        for member in self.staff:
            if isinstance(member, Nurse):
                print(member)

    def search_for_doctor(self, name):
        for member in self.staff:
            if isinstance(member, Doctor) and member.name.lower() == name.lower():
                return member
        return None


class Doctor:
    def __init__(self, name, age, specialty="General"):
        self.name = name
        self.age = age
        self.specialty = specialty

    def __str__(self):
        return "Dr Name: " + self.name + ", Specialty: " + self.specialty + ", Age: " + str(self.age)

    def __repr__(self):
        return "Doctor(" + self.name + ", " + str(self.age) + ", " + self.specialty + ")"


class Nurse:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return "Nurse Name: " + self.name + ", Age: " + str(self.age)

    def __repr__(self):
        return "Nurse(" + self.name + ", " + str(self.age) + ")"


myHospital = Hospital("St Georges Hospital")

myHospital.add_staff(Nurse("Katie", 25))
myHospital.add_staff(Nurse("Alice", 30))
myHospital.add_staff(Doctor("John", 40, "Heart"))
myHospital.add_staff(Doctor("David", 35, "Neuro"))
myHospital.add_staff(Nurse("Bob", 28))
myHospital.add_staff(Nurse("Malachi", 32))
myHospital.add_staff(Nurse("William", 26))
myHospital.add_staff(Nurse("Charlotte", 29))

print("Total staff:", myHospital.count_staff())
print("Number of doctors:", myHospital.count_doctors())
print("Number of nurses:", myHospital.count_nurses())

print("All doctors:")
myHospital.print_doctors()

print("All nurses:")
myHospital.print_nurses()

print(myHospital.staff)

name = input("Enter the name of the doctor you want to search for: ")
found = myHospital.search_for_doctor(name)
if found is not None:
    print("Doctor found:", found)
else:
    print("Doctor not found.")