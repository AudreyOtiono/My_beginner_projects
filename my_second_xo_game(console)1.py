global_o = "O"
global_x = "X"
abs_grid = [["0", "1", "2"], ["3", "4", "5"], ["6", "7", "8"]]
vertical_wins = {"1st_way_to_win": [(0, 0), (1, 0), (2, 0)], "2nd_way_to_win": [(0, 1), (1, 1), (2, 1)],
                 "3rd_way_to_win": [(0, 2), (1, 2), (2, 2)]}
horizontal_wins = {"1st_way_to_win": [(0, 0), (0, 1), (0, 2)], "2nd_way_to_win": [(1, 0), (1, 1), (1, 2)],
                   "3rd_way_to_win": [(2, 0), (2, 1), (2, 2)]}
diagonal_wins = {"1st_way_to_win": [(0, 0), (1, 1), (2, 2)], "2nd_way_to_win": [(0, 2), (1, 1), (2, 0)]}
game_is_on = 1


def grid_display_func():
    """This function is responsible for the display or printing of the updated grid after players have chosen
     where to play their x and o. by modifying the values in the index position of the abstract function."""
    grid_holder = f"""
            | {abs_grid[0][0]} | {abs_grid[0][1]} | {abs_grid[0][2]} | 
            -------------
            | {abs_grid[1][0]} | {abs_grid[1][1]} | {abs_grid[1][2]} |
            -------------
            | {abs_grid[2][0]} | {abs_grid[2][1]} | {abs_grid[2][2]} |
           """
    print(grid_holder)


def update_cell_func(user_cell_choice, x_or_o_move):
    """This function is actually responsible for replacing the values that are displayed in the grid with new values
    (be it x or o) that players which to play into the grid. The abstract grid is list which contains three other lists
    and so in other to access the values in the grid, we have to loop through the outer list to access the inner list
    which contains the values.
    """
    for i in range(0, 3):
        for j in range(0, 3):
            if abs_grid[i][j] == str(user_cell_choice):
                abs_grid[i][j] = x_or_o_move


def check_type_of_win(type_of_win, user_value_played):
    """This function is responsible for checking if a specific type of win was achieved by inserting a sequence of
    specific coordinates by which a win can be achieved be it vertically, horizontally or diagonally. so it accepts
    a set of cell coordinates in the grid and checks if the player played all the moves in that winning sequence which
    means that it checks if the player's input of what to play has replaced all the cell elements in a set of winning
    sequence to know if they've won"""
    for element in type_of_win:
        store = 0
        count = len(type_of_win[element])
        for single_value in type_of_win[element]:
            index_1 = single_value[0]
            index_2 = single_value[1]
            if abs_grid[index_1][index_2] == user_value_played:
                store += 1
            if store == count:
                return 1


def check_all_wins(user_value_played):
    """This is a function responsible for checking all possible wins a single player can achieve to win.
    That means that this function checks all ways a player can win be it vertically, diagonally or horizontally."""
    v_win = check_type_of_win(vertical_wins, user_value_played)
    h_win = check_type_of_win(horizontal_wins, user_value_played)
    d_win = check_type_of_win(diagonal_wins, user_value_played)
    if v_win == 1 or h_win == 1 or d_win == 1:
        print(f"PLAYER OF {user_value_played} HAS WON")
        return 1
    else:
        return 0


def end_game_for_win_func(plyr):
    """This useless function is responsible for accepting a specific input from
    the check_all_wins function that returns 1 or 0 (which is almost the same
    thing as true or false). It then returns true or false, depending on the input
     received from the previous function and is used to end the game"""
    if check_all_wins(plyr) == 1:
        return True
    else:
        return False


def cell_checker_func():
    count_x = 0
    count_o = 0
    for j in range(0, len(abs_grid)):
        for i in range(0, 3):
            if abs_grid[i][j] == "X":
                count_x += 1
                print(f"current count of x: {count_x}")
            elif abs_grid[i][j] == "O":
                count_o += 1
                print(f"current count of O: {count_o}")
    total_xo = count_x + count_o
    print(total_xo)
    num_of_cells = len(abs_grid[0]) + len(abs_grid[1]) + len(abs_grid[2])
    if total_xo == num_of_cells:
        print("TRUE DETECTED")
        return True


print("Greetings and welcome to Audrey's console X and O game.")
print("\nPlease determine who be player of 'X' and player of 'O' to continue the game")
plyr1 = input("\nPlayer of X who will be playing first, Please input your name: ").title()
plyr2 = input("\nPlayer of O who will be playing after player of X, Please input your name: ").title()
print(f"-----------{plyr1} VS {plyr2}-------------")
grid_display_func()

while game_is_on:
    user_1_box_choice = int(
        input(f"player 1, Please Enter the number in the cell above to change input to {global_x}: "))
    update_cell_func(user_1_box_choice, global_x)
    print(f"-----------{plyr1} VS {plyr2}-------------")
    grid_display_func()

    if end_game_for_win_func(global_x):
        print(f"Player {plyr1} won so the game ends now")
        game_is_on = 0
        break  # Stop the game immediately after Player 1 wins

    if cell_checker_func():
        print("A draw has occurred so no one wins")
        game_is_on = 0
        break

    user_2_box_choice = int(
        input(f"player 2, Please Enter the number in the cell above to change input to {global_o}: "))
    print(f"-----------{plyr1} VS {plyr2}-------------")
    update_cell_func(user_2_box_choice, global_o)
    grid_display_func()

    if end_game_for_win_func(global_o):
        print(f"Player {plyr2} won so the game ends now")
        game_is_on = 0
        break  # Stop the game immediately after Player 2 wins

    if cell_checker_func():
        print("A draw has occurred so no one wins")
        game_is_on = 0
        break


