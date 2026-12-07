class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = []

        # Pair each car's position with its speed
        for i in range(len(position)):
            pairs.append((position[i], speed[i]))

        # Sort from closest to farthest from target
        pairs.sort(reverse=True)

        fleets = 0
        fleet_time = 0

        for position, speed in pairs:
            arrival_time = (target - position) / speed

            # Cannot catch up with the fleet ahead
            if arrival_time > fleet_time:
                fleets += 1
                fleet_time = arrival_time

        return fleets