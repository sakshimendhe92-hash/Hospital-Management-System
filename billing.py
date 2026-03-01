# billing.py

class Billing:
    def __init__(self, patient_id, consultation_fee, room_charge, medicine_charge):
        """
        Constructor to initialize billing details
        """
        self.patient_id = patient_id
        self.consultation_fee = consultation_fee
        self.room_charge = room_charge
        self.medicine_charge = medicine_charge

    def calculate_total(self):
        """
        Calculate total bill
        """
        total = self.consultation_fee + self.room_charge + self.medicine_charge
        return total

    def generate_bill(self):
        """
        Display and save bill details
        """
        total_amount = self.calculate_total()

        print("\n----- BILL DETAILS -----")
        print(f"Patient ID         : {self.patient_id}")
        print(f"Consultation Fee   : {self.consultation_fee}")
        print(f"Room Charge        : {self.room_charge}")
        print(f"Medicine Charge    : {self.medicine_charge}")
        print(f"Total Amount       : {total_amount}")
        print("-------------------------")

        # Save bill to file
        try:
            with open("bills.txt", "a") as file:
                file.write(f"{self.patient_id}, {self.consultation_fee}, {self.room_charge}, {self.medicine_charge}, {total_amount}\n")
            print("Bill saved successfully.")
        except Exception as e:
            print("Error saving bill:", e)