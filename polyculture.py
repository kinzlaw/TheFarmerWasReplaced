import util

util.till_grid(Grounds.Soil, Entities.Carrot)

GRID_SIZE = get_world_size()

while True:
   plant_type, (x, y) = get_companion()