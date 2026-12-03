class Hospital:
    def __init__(self, name):
        """Creates a hospital with a name and an empty staff list."""
        self.name = name
        self.staff = []

    def add_staff(self, member):
        """Adds a Doctor or Nurse to the hospital's staff list."""
        self.staff.append(member)

    def count_staff(self):
        """Returns the total number of staff in the hospital."""
        return len(self.staff)

    def count_doctors(self):
        """Returns the number of doctors in the hospital."""
        count = 0
        for member in self.staff:
            if isinstance(member, Doctor):
                count += 1
        return count

    def count_nurses(self):
        """Returns the number of nurses in the hospital."""
        count = 0
        for member in self.staff:
            if isinstance(member, Nurse):
                count += 1
        return count

    def print_doctors(self):
        """Prints every doctor in the hospital."""
        for member in self.staff:
            if isinstance(member, Doctor):
                print(member)

    def print_nurses(self):
        """Prints every nurse in the hospital."""
        for member in self.staff:
            if isinstance(member, Nurse):
                print(member)

    def search_for_doctor(self, name):
        """Finds a doctor by name, ignoring capitals. Returns the Doctor or None."""
        for member in self.staff:
            if isinstance(member, Doctor) and member.name.lower() == name.lower():
                return member
        return None


class Doctor:
    """A doctor. Independent class with no superclass."""
    def __init__(self, name, age, specialty="General"):
        """Creates a doctor with a name, age and optional specialty."""
        self.name = name
        self.age = age
        self.specialty = specialty

    def __str__(self):
        """Returns a readable description of the doctor."""
        return f"Dr Name: {self.name}, Specialty: {self.specialty}, Age: {self.age}"

    def __repr__(self):
        """Returns a short description used when printing lists."""
        return f"Doctor({self.name!r}, {self.age}, {self.specialty!r})"


class Nurse:
    """A nurse. Independent class with no superclass."""
    def __init__(self, name, age):
        """Creates a nurse with a name and age."""
        self.name = name
        self.age = age

    def __str__(self):
        """Returns a readable description of the nurse."""
        return f"Nurse Name: {self.name}, Age: {self.age}"

    def __repr__(self):
        """Returns a short description used when printing lists."""
        return f"Nurse({self.name!r}, {self.age})"


myHospital = Hospital("St Georges Hospital")

staff_members = [
    Nurse("Katie", 25),
    Nurse("Alice", 30),
    Doctor("John", 40, "Heart"),
    Doctor("David", 35, "Neuro"),
    Nurse("Bob", 28),
    Nurse("Malachi", 32),
    Nurse("William", 26),
    Nurse("Charlotte", 29),
]
for member in staff_members:
    myHospital.add_staff(member)

print(f"Total staff: {myHospital.count_staff()}")
print(f"Number of doctors: {myHospital.count_doctors()}")
print(f"Number of nurses: {myHospital.count_nurses()}")
print("All doctors:")
myHospital.print_doctors()
print(myHospital.staff)   # uses __repr__

name = input("Enter the name of the doctor you want to search for: ")
found = myHospital.search_for_doctor(name)
if found is not None:
    print("Doctor found:", found)
else:
    print("Doctor not found.")