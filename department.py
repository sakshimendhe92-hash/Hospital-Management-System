# department.py

class Department:
    def __init__(self, name, total_beds):
        """
        Constructor to initialize department details
        """
        self.name = name
        self.total_beds = total_beds
        self.available_beds = total_beds

    def assign_bed(self):
        """
        Assign a bed if available
        """
        if self.available_beds > 0:
            self.available_beds -= 1
            print(f"Bed assigned in {self.name}.")
            print(f"Available Beds: {self.available_beds}")
        else:
            print(f"No beds available in {self.name}.")

    def release_bed(self):
        """
        Release a bed
        """
        if self.available_beds < self.total_beds:
            self.available_beds += 1
            print(f"Bed released in {self.name}.")
            print(f"Available Beds: {self.available_beds}")
        else:
            print("All beds are already free.")

    def display_status(self):
        """
        Display department bed status
        """
        print("\n----- Department Status -----")
        print(f"Department Name  : {self.name}")
        print(f"Total Beds       : {self.total_beds}")
        print(f"Available Beds   : {self.available_beds}")
        print("-------------------------------")