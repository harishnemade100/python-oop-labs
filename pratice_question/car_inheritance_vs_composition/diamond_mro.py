# ---------- Part 1: the diamond ----------
class Vehicle:
    def start(self):
        print("Vehicle starts")


class PetrolCar(Vehicle):
    def start(self):
        print("PetrolCar starts")


class ElectricCar(Vehicle):
    def start(self):
        print("ElectricCar starts")


class HybridCar(PetrolCar, ElectricCar):
    pass


# ---------- Part 2: swapped parent order ----------
class HybridCar2(ElectricCar, PetrolCar):
    pass


# ---------- Part 3: bonus, super() follows the MRO ----------
class V:
    def start(self):
        print("V")


class P(V):
    def start(self):
        print("P")
        super().start()


class E(V):
    def start(self):
        print("E")
        super().start()


class H(P, E):
    def start(self):
        print("H")
        super().start()


if __name__ == "__main__":
    # PREDICT FIRST, then run.
    print("--- HybridCar(PetrolCar, ElectricCar) ---")
    print(HybridCar.__mro__)
    HybridCar().start()

    print("--- HybridCar2(ElectricCar, PetrolCar) ---")
    print(HybridCar2.__mro__)
    HybridCar2().start()

    print("--- Bonus: super() chain ---")
    print([c.__name__ for c in H.__mro__])
    H().start()