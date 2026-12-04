# Use hashmap to store key-value pairs
# To store the time, we will use an array as the hashmap value
# Set is strictly increasing, so just use time frequency - 1
# When searching for value use binary search

class TimeMap:

    def __init__(self):
        self.map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.map.setdefault(key, []).append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        values = self.map.get(key, [])

        left = 0
        right = len(values) - 1
        closest = (-1, "")
        while left <= right:
            mid = left + (right - left) // 2
            mid_timestamp, mid_value = values[mid]

            if mid_timestamp == timestamp:
                return mid_value
            elif mid_timestamp < timestamp:
                closest = mid_timestamp, mid_value
                left = mid + 1
            else:
                right = mid - 1

        # If the exact timestamp exists, return the value; otherwise ""
        return closest[1]

