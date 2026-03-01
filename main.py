from patient import Patient
from doctor import Doctor
from department import Department
from billing import Billing

# Dictionary to store patients
patients = {}

# Create Departments
icu = Department("ICU", 5)
general = Department("General", 10)
opd = Department("OPD", 15)

while True:
    print("\n====== HOSPITAL MANAGEMENT SYSTEM ======")
    print("1. Add Patient")
    print("2. Search Patient")
    print("3. Add Doctor")
    print("4. Assign Bed")
    print("5. Generate Bill")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # ADD PATIENT
    if choice == "1":
        pid = int(input("Enter Patient ID: "))
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        disease = input("Enter Disease: ")
        dept = input("Enter Department (ICU/General/OPD): ")

        patient = Patient(pid, name, age, disease, dept)
        patients[pid] = patient
        patient.save_to_file()
        print("Patient added successfully.")

    # SEARCH PATIENT
    elif choice == "2":
        pid = int(input("Enter Patient ID to search: "))
        if pid in patients:
            patients[pid].display_details()
        else:
            print("Patient not found.")

    # ADD DOCTOR
    elif choice == "3":
        did = int(input("Enter Doctor ID: "))
        name = input("Enter Doctor Name: ")
        spec = input("Enter Specialization: ")
        dept = input("Enter Department: ")

        doctor = Doctor(did, name, spec, dept)
        doctor.display_details()
        doctor.save_to_file()

    # ASSIGN BED
    elif choice == "4":
        dept_choice = input("Enter Department (ICU/General/OPD): ")

        if dept_choice.lower() == "icu":
            icu.assign_bed()
        elif dept_choice.lower() == "general":
            general.assign_bed()
        elif dept_choice.lower() == "opd":
            opd.assign_bed()
        else:
            print("Invalid Department.")

    # GENERATE BILL
    elif choice == "5":
        pid = int(input("Enter Patient ID: "))
        consult = float(input("Enter Consultation Fee: "))
        room = float(input("Enter Room Charge: "))
        medicine = float(input("Enter Medicine Charge: "))

        bill = Billing(pid, consult, room, medicine)
        bill.generate_bill()

    # EXIT
    elif choice == "6":
        print("Exiting system...")
        break

    else:
        print("Invalid choice. Try again.")