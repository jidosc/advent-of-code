input = open("2026/day2.txt").read().strip()

class LinkedNode:
    value: str

    def __init__(self, value, next):
        self.value = value
        self.next = next

class CircularLinkedList:
    first: LinkedNode = None
    size: int = 0

    def append(self, value):
        if not self.first:
            self.first = LinkedNode(value, None)
            self.first.next = self.first
            return
        curr = self.first
        while curr.next is not self.first:
            curr = curr.next
        curr.next = LinkedNode(value, self.first)
        self.size += 1

waypoints = CircularLinkedList();waypoints.append("r");waypoints.append("o");waypoints.append("y");waypoints.append("g");waypoints.append("b");waypoints.append("v")

def sort_waypoints(program):
    return sorted(program,key=lambda c: {"r":0,"v":1,"b":2,"g":3,"y":4,"o":5,}[c],)

def calculate_distance(program):
    curr_waypoint = waypoints.first

    total_distance = 0
    for step in program:
        if curr_waypoint.value == step: 
            total_distance += waypoints.size
            continue
        while curr_waypoint.value != step:
            total_distance += 1
            curr_waypoint = curr_waypoint.next
    return total_distance


print(calculate_distance(input))
print(calculate_distance(sort_waypoints(input)))
