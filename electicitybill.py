import json

FILE = "bills.json"


class ElectricityBill:
    def __init__(self, meter, units, month, late_fee):
        self.meter = meter
        self.units = units
        self.month = month
        self.late_fee = late_fee

    def calculate(self):
        if self.units <= 100:
            slab = self.units * 10
        elif self.units <= 200:
            slab = 100 * 10 + (self.units - 100) * 15
        elif self.units <= 300:
            slab = 100 * 10 + 100 * 15 + (self.units - 200) * 20
        else:
            slab = 100 * 10 + 100 * 15 + 100 * 20 + (self.units - 300) * 25

        fixed = 150
        total = slab + fixed + self.late_fee

        return slab, fixed, total

    def show_bill(self):
        slab, fixed, total = self.calculate()

        print("\n" + "=" * 40)
        print("ELECTRICITY BILL")
        print("=" * 40)
        print(f"Meter Number : {self.meter}")
        print(f"Month        : {self.month}")
        print(f"Units        : {self.units}")
        print(f"Slab Charges : Rs. {slab:.2f}")
        print(f"Fixed Charges: Rs. {fixed:.2f}")
        print(f"Late Fee     : Rs. {self.late_fee:.2f}")
        print(f"Total Bill   : Rs. {total:.2f}")
        print("=" * 40)

        return {
            "meter": self.meter,
            "month": self.month,
            "units": self.units,
            "slab": slab,
            "fixed": fixed,
            "late_fee": self.late_fee,
            "total": total
        }


class BillStorage:
    @staticmethod
    def save(bill):
        try:
            with open(FILE, "r") as file:
                bills = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            bills = []

        bills.append(bill)

        with open(FILE, "w") as file:
            json.dump(bills, file, indent=4)

    @staticmethod
    def show():
        try:
            with open(FILE, "r") as file:
                bills = json.load(file)

            for bill in bills:
                print(
                    f"Meter: {bill['meter']} | "
                    f"Month: {bill['month']} | "
                    f"Units: {bill['units']} | "
                    f"Total: Rs. {bill['total']:.2f}"
                )

        except (FileNotFoundError, json.JSONDecodeError):
            print("No bills found.")


def main():
    while True:
        print("\n1. Generate Bill")
        print("2. Show Bills")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            meter = input("Enter meter number: ")
            units = float(input("Enter units consumed: "))
            month = input("Enter month: ")

            late = input("Late payment? (y/n): ").lower()
            late_fee = 500 if late == "y" else 0

            bill = ElectricityBill(meter, units, month, late_fee)
            data = bill.show_bill()
            BillStorage.save(data)

        elif choice == "2":
            BillStorage.show()

        elif choice == "3":
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()