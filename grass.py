# turn to Grasslands
import util
util.till_grid(Grounds.Grassland)

GRID_SIZE = get_world_size()

while True:
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            harvest()
            if (i % 2 == 0) and (j % 2 == 0):
                # while get_water() < 0.75:
                #     use_item(Items.Water)
                plant(Entities.Tree)
            move(North)
        move(East)