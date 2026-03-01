# doctor.py

class Doctor:
    def __init__(self, doctor_id, name, specialization, department):
        """
        Constructor to initialize doctor details
        """
        self.doctor_id = doctor_id
        self.name = name
        self.specialization = specialization
        self.department = department

    def display_details(self):
        """
        Display doctor details
        """
        print("\n----- Doctor Details -----")
        print(f"Doctor ID      : {self.doctor_id}")
        print(f"Name           : {self.name}")
        print(f"Specialization : {self.specialization}")
        print(f"Department     : {self.department}")
        print("----------------------------")

    def save_to_file(self):
        """
        Save doctor details to doctors.txt
        """
        try:
            with open("doctors.txt", "a") as file:
                file.write(f"{self.doctor_id}, {self.name}, {self.specialization}, {self.department}\n")
            print("Doctor record saved successfully.")
        except Exception as e:
            print("Error saving file:", e)