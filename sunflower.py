import util

util.till_grid(Grounds.Soil, True)

while True:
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