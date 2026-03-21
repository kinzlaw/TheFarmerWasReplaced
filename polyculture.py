import util

util.till_grid(Grounds.Soil)

# frist seed
harvest()
plant(Entities.Carrot)
while True:
   plant_type, (x, y) = get_companion()