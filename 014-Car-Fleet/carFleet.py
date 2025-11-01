class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = [] #(position, speed, time)
        for i in range(0, len(speed)):
            cars.append((position[i], speed[i], ((target-position[i])/speed[i])))
        cars.sort(key=lambda val: val[0])
        fleetCount = 0
        for i,car in enumerate(cars):
            if i+1 == len(cars):
                fleetCount += 1
                continue
            if car[2] > cars[i+1][2]:
                fleetCount += 1
                continue
        return fleetCount
