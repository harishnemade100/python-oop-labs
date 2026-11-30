# ---------- Step 1: the parts (each is its own small class) ----------
class PetrolEngine:
    def start(self):
        print("petrol engine starts")


class ElectricMotor:
    def start(self):
        print("electric motor starts silently")


class Manual:
    def shift(self):
        print("manual gear shifts")


class GPS:
    def navigate(self):
        print("navigating")


# ---------- Step 5 helper: a hybrid power source ----------
# It looks like an engine from the outside (has start()),
# but inside it holds two power sources.
class HybridDrive:
    def __init__(self, petrol, motor):
        self.petrol = petrol
        self.motor = motor

    def start(self):
        self.motor.start()   # hybrids usually start on electric
        self.petrol.start()


# ---------- Step 2: Car HAS its parts ----------
class Car:
    def __init__(self, engine, transmission, gps):
        self.engine = engine
        self.transmission = transmission
        self.gps = gps

    def start(self):
        self.engine.start()          # delegate the work

    def shift(self):
        if self.transmission is None:
            print("no gearbox: nothing to shift")
        else:
            self.transmission.shift()

    def navigate(self):
        self.gps.navigate()


# ---------- Run and observe ----------
if __name__ == "__main__":
    print("--- Petrol car ---")
    petrol_car = Car(PetrolEngine(), Manual(), GPS())
    petrol_car.start()
    petrol_car.shift()
    petrol_car.navigate()

    print("--- Electric car (no new class) ---")
    ev = Car(ElectricMotor(), None, GPS())
    ev.start()      # correct: electric motor
    ev.shift()      # handled cleanly: no gearbox

    print("--- Hybrid (no change to Car) ---")
    hybrid = Car(HybridDrive(PetrolEngine(), ElectricMotor()), Manual(), GPS())
    hybrid.start()  # both power sources start

    print("--- Swap a part at runtime ---")
    petrol_car.engine = ElectricMotor()
    petrol_car.start()