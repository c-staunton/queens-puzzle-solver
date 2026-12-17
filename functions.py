def grid_creator(size, colours):

    grid = []

    for i in range(size):
        start_index = size * i
        end_index = start_index + size
        grid.append(colours[start_index:end_index])

    return grid