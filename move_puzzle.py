import numpy as np

def move(grid, direction):
    r, c = np.where(grid == 0)
    r, c = r[0], c[0]
    
    new_r, new_c = r, c
    if direction == "up":
        new_r -= 1
    elif direction == "down":
        new_r += 1
    elif direction == "left":
        new_c -= 1
    elif direction == "right":
        new_c += 1

    if 0 <= new_r < 3 and 0 <= new_c < 3:
        grid[r, c], grid[new_r, new_c] = grid[new_r, new_c], grid[r, c]
    return grid

# Initial puzzle state
grid = np.random.randint(0,8)

# Winning state
goal = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]])

# Game loop
while not np.array_equal(grid, goal):
    print("Current Grid:\n", grid)
    inp = input("Enter the direction (right, left, up, down): ").strip().lower()
    if inp not in ["up", "down", "left", "right"]:
        print("Invalid direction. Try again.")
        continue
    grid = move(grid, inp)

print("Congratulations! You solved the puzzle!")
