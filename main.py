class Vehicle:
    def __init__(self, plate_number, fuel_level=50, mileage=0):
        self.plate_number = plate_number
        self.__fuel_level = fuel_level
        self.__mileage = mileage


    def _refuel(self, manager, amount):
        if isinstance(manager, FleetManager):
            if amount > 0:
                self.__fuel_level += amount
                print(f" {self.plate_number} mashinaga {amount} litr yonilg‘i quyildi.")
                print(f"   Hozirgi yoqilg‘i miqdori: {self.__fuel_level} litr")
            else:
                print(" Yonilg‘i miqdori musbat bo‘lishi kerak!")
        else:
            print(" Faqat FleetManager yonilg‘i quyishi mumkin!")


    def drive(self, driver, distance):
        if not isinstance(driver, Driver):
            print(" Faqat haydovchi transportni boshqarishi mumkin!")
            return

        fuel_needed = distance * 0.1

        if self.__fuel_level >= fuel_needed:
            self.__fuel_level -= fuel_needed
            self.__mileage += distance
            print(f" {self.plate_number} mashinasi {distance} km masofa bosdi.")
            print(f"   Qolgan yonilg‘i: {round(self.__fuel_level,2)} litr")
        else:
            print(" Yetarli yonilg‘i yo‘q, harakatni boshlash mumkin emas!")


    def get_status(self):
        return {
            "plate_number": self.plate_number,
            "fuel_level": self.__fuel_level,
            "mileage": self.__mileage
        }


class FleetManager:
    def __init__(self, name):
        self.name = name

    def refuel_vehicle(self, vehicle, amount):
        vehicle._refuel(self, amount)

    def check_vehicle(self, vehicle):
        info = vehicle.get_status()
        print(f" Menejer {self.name} {info['plate_number']} mashinani tekshirdi:")
        print(f"   Yonilg‘i: {info['fuel_level']} litr, Bosib o‘tilgan masofa: {info['mileage']} km")


class Driver:
    def __init__(self, name):
        self.name = name

    def drive_vehicle(self, vehicle, distance):
        print(f"️ Haydovchi {self.name} mashinani haydayapti...")
        vehicle.drive(self, distance)



car1 = Vehicle("01A777AA", fuel_level=30, mileage=10000)
manager1 = FleetManager("Dilshod")
driver1 = Driver("Aziz")


manager1.check_vehicle(car1)

driver1.drive_vehicle(car1, 50)

driver1.drive_vehicle(car1, 300)

manager1.refuel_vehicle(car1, 40)

driver1.drive_vehicle(car1, 100)

manager1.check_vehicle(car1)
