class vehicle:
    def __init__(self, seats):
        self.seats = seats

    def getfare(self):
        return self.seats * 100

class bus(vehicle):
    def getfare(self):
        basefare = super().getfare()
        maintenancecharge = 0.10 * basefare
        finalfare = basefare + maintenancecharge
        return finalfare

bus1 = bus(50)
print("The final fare for the bus is: "+str(bus1.getfare())+" rupees")