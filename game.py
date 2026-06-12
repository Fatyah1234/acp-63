def find_maze_paths(r, c, max_r, max_c, current_path):
    if r == max_r - 1 and c == max_c - 1:
        print(current_path)
        return
    if c < max_c - 1:
        find_maze_paths(r, c + 1, max_r, max_c, current_path + "r")
    if r < max_r - 1:
        find_maze_paths(r + 1, c, max_r, max_c, current_path + "d")


try:
    rows = int(input("Enter number of rows : "))
    cols = int(input("Enter number of columns: "))
    if rows > 0 and cols > 0:
        find_maze_paths(0, 0, rows, cols, "")
except ValueError:
    pass
