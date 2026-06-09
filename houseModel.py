import json
import AbstractHouseModel
import houseEnv
import houseView


class HouseModel(AbstractHouseModel.AbstractHouseModel):
    def __init__(self):
        self.setRelationships(houseEnv.HouseEnv, houseView.HouseView)
        # Ventura
        # Modified by Santiago
        with open("environment.json", "r") as file:
            data = json.load(file)

        self.grid = [[int(x) for x in row] for row in data["grid"]]
        self.symbols = data["symbols"]

        for key, value in data.items():
            if key not in data["notElements"]:
                self.setAttribute(key, value)

    def addDrug(self, object, quantity):
        # Ventura
        # Modified by Santiago
        self.modifyNumericalAttributeFromDict(object, "numberDrugs", quantity)

    def getDrug(self, object):
        # Ventura
        # Modified by Santiago
        return self.getAttributeFromDict(object, "numberDrugs")

    def getOpenStatus(self, object):
        # Ventura-Lucas
        # Modified by Santiago
        return self.getAttributeFromDict(object, "open")

    def setOpenStatus(self, object, status):
        # Ventura-Lucas
        # Modified by Santiago
        self.setAttributeFromDict(object, "open", status)

    def getCapacity(self, object):
        # Ventura
        # Modified by Santiago
        return self.getAttributeFromDict(object, "maxCapacity")

    def changePosition(self, originX, originY, destinationX, destinationY):
        # Created by Santiago-Antón Varela Mosquera
        value = self.getPosition(originX, originY)
        self.setPosition(originX, originY, "0")
        self.setPosition(destinationX, destinationY, value)

    def getPosition(self, x, y):
        # Created by Antón Varela Mosquera
        return self.grid[x][y]

    def setPosition(self, x, y, value):
        # Created by Antón Varela Mosquera
        self.grid[x][y] = value

    def removeValue(self, value):
        # Antón OF
        simbolValue = self.getAttributeFromDict(value, "symbol")
        for file in range(len(self.getAttribute("grid"))):
            for simbol in range(len(self.getAttributeFromDict("grid", file))):
                if self.getAttributeFromDict("grid", file)[simbol] == simbolValue:
                    index = self.getAttributeFromDict("grid", file).index(simbolValue)
                    self.getAttributeFromDict("grid", file)[index] = 0
                    break

    def getPositionOf(self, value):
        # Antón OF
        simbolValue = self.getAttributeFromDict(value, "symbol")
        position = False
        found = False
        for file in range(len(self.getAttribute("grid"))):
            for simbol in range(len(self.getAttributeFromDict("grid", file))):
                if self.getAttributeFromDict("grid", file)[simbol] == simbolValue:
                    position = [file, simbol]
                    found = True
                    break
                elif not self.checkIfPrime(
                    self.getAttributeFromDict("grid", file)[simbol]
                ):
                    if simbolValue in self.PrimeFactorization(
                        self.getAttributeFromDict("grid", file)[simbol]
                    ):
                        position = [file, simbol]
                        found = True
                        break
            if found == True:
                break
        return position

    def getOpenableStatus(self, object):
        # Antón OF
        return self.getAttributeFromDict(object, "openable")

    def getSemisolidStatus(self, object):
        # Antón OF
        return self.getAttributeFromDict(object, "semisolid")
