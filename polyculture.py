import util

# util.till_grid(Grounds.Soil, Entities.Carrot)

GRID_SIZE = get_world_size()

PLANTED_LEN = 100
planted = []
planted.append((get_pos_x(), get_pos_y()))
while True:
    plant_type, (x, y) = get_companion()
    util.move_to(get_pos_x(), get_pos_y(), x, y)
    if get_entity_type():
        while not can_harvest():
            use_item(Items.Fertilizer)
        harvest()
    plant(plant_type)
    planted.append((get_pos_x(), get_pos_y()))

    if len(planted) > PLANTED_LEN:
        util.move_to(get_pos_x(), get_pos_y(), planted[0][0], planted[0][1])
        if get_entity_type():
            while not can_harvest():
                use_item(Items.Fertilizer)
            harvest()
        planted.pop(0)
        util.move_to(get_pos_x(), get_pos_y(), planted[-1][0], planted[-1][1])