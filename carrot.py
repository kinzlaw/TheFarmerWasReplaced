# turn to soil
import util
util.till_grid(Grounds.Soil, Entities.Carrot)

GRID_SIZE = get_world_size()

while True:
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            harvest()
            # while get_water() < 0.75:
            #     use_item(Items.Water)
            plant(Entities.Carrot)
            move(North)
        move(East)