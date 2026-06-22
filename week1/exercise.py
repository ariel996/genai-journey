class Car:
    def __init__(self, color: str, mileage: int):
        self.color = color
        self.mileage = mileage
           
    def __str__(self):
        return f"{self.color} car with {self.mileage} miles."
        
blue_car = Car(color="Blue", mileage=20000)
print(blue_car)