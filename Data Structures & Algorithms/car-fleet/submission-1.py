class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # Car 1 (HONK) -> Car 2 (Temp plate) -> Car 3 (Broken bumper) -> Car 4 (modded truck)

        # [position, speed] -> [position, speed] ...

        # Let's combine, then sort
        # [0, 1], [1, 2], [4, 2], [7, 1]
       
        # Formula to determine when car will match car
        # hours_needed = (p2 - p1) / (r1 - r2)

        # Start with car that is furthest along
        # Then check if car can meet it
        # If car can, it is part of same fleet
        # Otherwise, it is part of a different fleet
        # Because sorted, each car will be stuck by previous car

        # We always have at least one fleet
        fleet_count = 1
        sorted_cars = sorted(zip(position, speed), reverse=True)
        last_position, last_speed = sorted_cars[0]
        for current in range(1, len(sorted_cars)):
            current_position, current_speed = sorted_cars[current]
            
            # Must check for divide by zero and update carefully
            time_delta = last_position - current_position
            speed_delta = current_speed - last_speed
            time = time_delta / speed_delta if speed_delta > 0 else float("inf")

            # Last speed and position could be used instead
            required_distance = time * current_speed
            if current_position + required_distance > target:
                fleet_count += 1
                last_position, last_speed = current_position, current_speed

        return fleet_count