from abc import ABC, abstractmethod

class Scaler(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def scale(self, value):
        pass

    def describe(self, value):
        scaled = self.scale(value)
        return f"{self.name}: {value} -> {scaled}"
        
class InchesToCentimeters(Scaler):
    def __init__(self):
        super().__init__("InchesToCentimeters")

    def scale(self, value):
        return round(value * 2.54, 2)
       
class GallonsToLiters(Scaler):
    def __init__(self):
        super().__init__("GallonsToLiters")

    def scale(self, value):
        return round(value * 3.78541, 2)
        
class MilesToKilometers(Scaler):
    def __init__(self):
        super().__init__("MilesToKilometers")

    def scale(self, value):
        return round(value * 1.60934, 2)
        
class CustomScaler:
    def __init__(self, name, factor):
        self.name = name
        self.factor = factor

    def scale(self, value):
        return round(value * self.factor, 2)

    def describe(self, value):
        scaled = self.scale(value)
        return f"{self.name}: {value} -> {scaled}"
        
class ScalingHistory:
    def __init__(self):
        self.entries = []

    def record(self, scaler_name, original, scaled):
        entry = f"{scaler_name}: {original} -> {scaled}"
        self.entries.append(entry)
        return None
        
    def show(self):
        for entry in self.entries:
            print(entry)
        return None
        
class Workshop:
    def __init__(self, name):
        self.name = name
        self.scalers = []
        self.history = ScalingHistory()

    def add_scaler(self, scaler):
        self.scalers.append(scaler)
        return None

    def scale_all(self, value):
        print(f"=== {self.name} ===")
        for s in self.scalers:
            description = s.describe(value)
            print(description)

            scaled_value = s.scale(value)
            self.history.record(s.name, value, scaled_value)
        return None    

    def show_history(self):
        print(f"--- History for {self.name} ---")
        self.history.show()
        return None
        
workshop = Workshop('Engineering Bay')
workshop.add_scaler(InchesToCentimeters())
workshop.add_scaler(GallonsToLiters())
workshop.add_scaler(MilesToKilometers())
workshop.add_scaler(CustomScaler('OuncesToGrams', 28.3495))

workshop.scale_all(10)
print()
workshop.scale_all(25)
print()
workshop.show_history()

try:
    s = Scaler('test')
except TypeError:
    print('Cannot instantiate abstract class')