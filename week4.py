# robot_location = "room 3"
# print(ronbot_location)

# # #single fact / representaion one label / one value

# rooms = ["Room 1", "Room 2", "Room 3"]
# print [rooms]
# print(len(rooms))

# robot_status ={
#     "location" : "Room 3",
#     "battery" : 80,
#     "carrying_item" : False
# }
# print(robot_status['location'])
#dictionary can hold several related facts about a single entity

# state = "off"

# def toggle(state):
#     return "on" if state == "off" else "off" #rules

# state = toggle(state) #action
# print(state)

# Connections = {
#     "Room 1" : ["Room 2"],
#     "Room 2" : ["Room 1", "Room 2"],
#     "Room 3" : ["Room 5", "Room 1", "Room 3"],
#     "Room 4" : ["Room 4"]

#     current_state = "Room 3"# state
#     print("Possible action", Connections[current_state])#action
#  }

# def can_dispense(balance, price):
#     return balance >= price

# balance, price = 20,15 #State
# if can_dispense(balance, price):#rules
#     balance -= price #action
#     print("Dispensed, Remaining: ", balance)
# else:
#     print("Blocked: Insufficient balance")    

# maze = {"A" : ["B"], "B" : ["A", "C"], "C" : ["B", "D"], "D" : ["C"]}

# start, goal = "A", "D"
# frontier = maze[start]
# search_space= list(maze.keys())

# # start = "B"
# # start = "C"
# frontier = goal

# print(frontier)
# print(search_space)
# print(goal in frontier)

# maze = {
#     "A" : ["C", "D"],
#     "B" : ["A", "C", "B"],
#     "C" : ["D", "E"],
#     "D" : ["A", "B"],
#     "E" : ["A", "G"],
#     "F" : ["D", "F"],
#     "G" : ["A"]
# }

# def dfs_find_path(maze, start, goal, path=None):
#     if path is None:
#         path = [start]
#     else:
#         path = path[start]

#     print("Visiting:", start, "| Path so far:", path)

#     if start == goal:
#         return path
#     for neighbor in maze[start]:
#         if neighbor not in path:
#             result = dfs_find_path(maze, neighbor, goal, path)
#             if result:
#                 return result
#     return None
# print(dfs_find_path(maze, "A", "G"))  

from collections import deque
maze = {
    "A" : ["C", "D"],
    "B" : ["A", "C", "B"],
    "C" : ["D", "E"],
    "D" : ["A", "B"],
    "E" : ["A", "G"],
    "F" : ["D", "F"],
    "G" : ["A"]
}

def bfs_find_path(maze, start, goal):
    queue = deque ([[start]])
    visited = set()

    while queue:
        path + queue.popleft()
        node = path[-1]

        print("Exploring:", path)

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)
            for neighbor in maze[node]:
                queue.append(path +[neighbor])
    return None
print(bfs_find_path(maze, "A", "G"))
            