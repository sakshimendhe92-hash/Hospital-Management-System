# patient.py

class Patient:
    def __init__(self, patient_id, name, age, disease, department):
        """
        Constructor to initialize patient details
        """
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.disease = disease
        self.department = department

    def display_details(self):
        """
        Display patient details
        """
        print("\n----- Patient Details -----")
        print(f"Patient ID   : {self.patient_id}")
        print(f"Name         : {self.name}")
        print(f"Age          : {self.age}")
        print(f"Disease      : {self.disease}")
        print(f"Department   : {self.department}")
        print("----------------------------")

    def save_to_file(self):
        """
        Save patient details to patients.txt file
        """
        try:
            with open("patients.txt", "a") as file:
                file.write(f"{self.patient_id}, {self.name}, {self.age}, {self.disease}, {self.department}\n")
            print("Patient record saved successfully.")
        except Exception as e:
            print("Error saving file:", e)