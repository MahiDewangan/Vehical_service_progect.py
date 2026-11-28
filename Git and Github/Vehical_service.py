class ServiceRecord:
    prices = {
        "Oil Change": 1500,
        "Wheel Alignment": 1800,
        "Full Service": 4500,
        "Brake Repair": 2200
    }

    def __init__(self, reg_no, owner, vehicle, service):
        self.reg_no = reg_no
        self.owner = owner
        self.vehicle = vehicle
        self.service = service
        self.status = "Pending"

    def cost(self):
        return round(self.prices[self.service] * 1.18, 2)

    def display(self):
        return (f"{self.reg_no} | {self.owner} | {self.vehicle} | "
                f"{self.service} | Cost incl. 18% GST: Rs. {self.cost()} "
                f"| Status: {self.status}")


records = []

while True:
    print("\n1. Add  2. View  3. Update status  4. Delete  5. Exit")
    choice = input("Choice: ")

    if choice == "1":
        reg = input("Registration number: ")
        owner = input("Owner name: ")
        vehicle = input("Vehicle: ")
        print("Choose: Oil Change, Wheel Alignment, Full Service, Brake Repair")
        service = input("Service: ")

        if service not in ServiceRecord.prices:
            print("Invalid service type.")
        else:
            records.append(ServiceRecord(reg, owner, vehicle, service))
            print("Record added.")

    elif choice == "2":
        if not records:
            print("No records.")
        else:
            for record in records:
                print(record.display())

    elif choice == "3":
        reg = input("Registration number: ")
        found = False
        for record in records:
            if record.reg_no == reg:
                record.status = input("New status (Pending/Completed): ")
                print("Status updated.")
                found = True
                break
        if not found:
            print("No record found.")

    elif choice == "4":
        reg = input("Registration number: ")
        found = False
        for record in records:
            if record.reg_no == reg:
                records.remove(record)
                print("Record deleted.")
                found = True
                break
        if not found:
            print("No record found.")

    elif choice == "5":
        break

    else:
        print("Invalid choice.")