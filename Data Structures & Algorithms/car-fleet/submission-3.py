class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        sorted_cars = sorted(zip(position, speed), reverse=True)
        fleet_count = 0
        slowest = 0
        for index in range(len(sorted_cars)):
            current_position, current_speed = sorted_cars[index]
            time = (target - current_position) / current_speed

            if time > slowest:
                fleet_count += 1
                slowest = time

        return fleet_count