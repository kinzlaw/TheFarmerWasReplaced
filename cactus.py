import util

# util.till_grid(Grounds.Soil, Entities.Cactus)

GRID_SIZE = get_world_size()

while True:
    start_time = get_time()
    start_tick = get_tick_count()
    start_cactus = num_items(Items.Cactus)

    # sort rows(bubble sort)
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            # sort out the remaining smallest item
            util.move_to(get_pos_x(), get_pos_y(), GRID_SIZE - 1, row)
            for pos in range(GRID_SIZE - 1, col, -1):
                if measure() < measure(West):
                    swap(West)
                move(West)

    # sort columns(bubble sort)
    for col in range(GRID_SIZE):
        for row in range(GRID_SIZE):
            # sort out the remaining smallest item
            util.move_to(get_pos_x(), get_pos_y(), col, GRID_SIZE - 1)
            for pos in range(GRID_SIZE - 1, row, -1):
                if measure() < measure(South):
                    swap(South)
                move(South)

    harvest()

    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            harvest()
            plant(Entities.Cactus)
            move(North)
        move(East)

    quick_print(get_time() - start_time, get_tick_count() - start_tick, num_items(Items.Cactus) - start_cactus)