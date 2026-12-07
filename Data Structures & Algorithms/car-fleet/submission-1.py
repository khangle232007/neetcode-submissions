class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = []

        for i in range(len(position)):
            pairs.append((position[i], speed[i]))
        
        pairs.sort(reverse=True)
        
        fleets = 0
        time_fleet = 0
        for position, speed in pairs:
            arrival_time = (target - position) / speed
            if arrival_time > time_fleet:
                fleets += 1
                time_fleet = arrival_time
        return fleets