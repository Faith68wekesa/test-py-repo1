import random

# Function to display the environment
def display(room):
    for row in room:
        print(row)

# Initialize room (4x4) with random dirt
room = [[random.choice([0, 1]) for _ in range(4)] for _ in range(4)]
print("Initial Room State:")
display(room)

goal_state = 0
x, y = 0, 0
cleaned_cells = 0

# Agent loop
while x < 4:
   
    while y < 4:
        current_cell = room[x][y]

        if current_cell != goal_state:
            print(f"[Agent Goal Check] Dirt detected at ({x}, {y})")
            print("Action: CLEAN")
            room[x][y] = 0
            cleaned_cells += 1
        else:
            print(f"[Agent Goal Check] Location ({x}, {y}) already clean")

        # MOVE to next cell
        print("Action: MOVE to next cell")
        y += 1  
# Move to the next row
    x += 1 
    y = 0 
print("\nFinal Room State(Goal Achieved):")
display(room)
performance = 100 - ((cleaned_cells/16)*100)
print(f"\nPerformance = {performance:.2f}%")