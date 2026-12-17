import functions as fn

def main():

    while True:
        grid_size = input("Enter a grid size: ") #enter a single digit
        if grid_size.isnumeric() and int(grid_size) > 4:
            grid_size = int(grid_size)
            break
        else:
            print("Error try again")

    while True:
        grid_colours = input("Enter the grid layout: ") #enter as a string e.g. bbgy
        if len(grid_colours) == grid_size**2:
            break
        else:
            print("Error try again") 

    grid = fn.grid_creator(grid_size, grid_colours)
    for i in grid:
        print(i)


if __name__ == "__main__":
    main()