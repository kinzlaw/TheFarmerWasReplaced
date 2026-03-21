import util

util.till_grid(Grounds.Soil, Entities.Sunflower)

GRID_SIZE = get_world_size()

while True:
    start_time = get_time()
    start_tick = get_tick_count()
    start_power = num_items(Items.Power)

    # harvest
    for petals in range(15, 6, -1):
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                if measure() and measure() >= petals:
                    harvest()
                move(North)
            move(East)

    # plant
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            plant(Entities.Sunflower)
            move(North)
        move(East)

    quick_print(get_time() - start_time, get_tick_count() - start_tick, num_items(Items.Power) - start_power)