import util

util.till_grid(Grounds.Soil, True)

GRID_SIZE = get_world_size()

while True:
    start_time = get_time()
    start_tick = get_tick_count()
    start_power = num_items(Items.Power)

    # harvest
    for petals in range(15, 6, -1):
        for i in range(get_world_size()):
            for j in range(get_world_size()):
                if measure() and measure() >= petals:
                    harvest()
                move(North)
            move(West)

    # plant
    for i in range(get_world_size()):
        for j in range(get_world_size()):
            plant(Entities.Sunflower)
            move(North)
        move(West)

    quick_print(get_time() - start_time, get_tick_count() - start_tick, num_items(Items.Power) - start_power)