class Car:
    def __init__(self, name, fuel):
        self.name = name
        self.fuel = fuel
        self.running = False
        self.distance = 0

    def start(self):
        if self.fuel > 0:
            if not self.running:
                self.running = True
                print(" Engine started!")
            else:
                print(" Car already running!")
        else:
            print(" No fuel!")

    def drive(self):
        if self.running:
            if self.fuel > 0:
                self.fuel -= 1
                self.distance += 10
                print(" Driving...")
                print("Fuel left:", self.fuel)
                print("Distance:", self.distance, "km")
            else:
                print(" Out of fuel!")
                self.running = False
        else:
            print(" Start the car first!")

    def stop(self):
        if self.running:
            self.running = False
            print(" Car stopped.")
        else:
            print("Car is already stopped.")

    def refuel(self):
        self.fuel += 5
        print(" Refueled! Fuel is now:", self.fuel)

    def status(self):
        print("\n --- CAR STATUS ---")
        print("Car name:", self.name)
        print("Fuel:", self.fuel)
        print("Distance:", self.distance, "km")
        print("Running:", self.running)


# create car object
car_name = input("Enter your car name: ")
my_car = Car(car_name, 5)

# game loop
while True:
    print("\n --- CAR GAME MENU ---")
    print("1. Start Car")
    print("2. Drive")
    print("3. Stop")
    print("4. Refuel")
    print("5. Status")
    print("6. Quit")

    choice = input("Choose option: ")

    if choice == "1":
        my_car.start()

    elif choice == "2":
        my_car.drive()

    elif choice == "3":
        my_car.stop()

    elif choice == "4":
        my_car.refuel()

    elif choice == "5":
        my_car.status()

    elif choice == "6":
        print(" Thanks for playing!")
        break