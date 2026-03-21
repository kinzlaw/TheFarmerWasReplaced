import util

util.till_grid(Grounds.Soil, Entities.Sunflower)

GRID_SIZE = get_world_size()

while True:
    start_time = get_time()
    start_tick = get_tick_count()
    start_power = num_items(Items.Power)

    # collect all measure() value and harvest 15
    sunflowers_by_measure = []
    for _ in range(15):
        sunflowers_by_measure.append([])
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            val = measure()
            if val == 15:
                harvest()
            else:
                sunflowers_by_measure[val].append((get_pos_x(), get_pos_y()))
            move(North)
        move(East)
        
    # harvest
    for i in range(14, 6, -1):
        for j in range(len(sunflowers_by_measure[i])):
            util.move_to(get_pos_x(), get_pos_y(), sunflowers_by_measure[i][j][0], sunflowers_by_measure[i][j][1])
            harvest()

    # plant
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            plant(Entities.Sunflower)
            move(North)
        move(East)

    quick_print(get_time() - start_time, get_tick_count() - start_tick, num_items(Items.Power) - start_power)