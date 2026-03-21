# turn to soil
import util
util.till_grid(Grounds.Soil, Entities.Pumpkin)

def plant_single_pumpkin():
    # while get_water() < 0.75:
    #     use_item(Items.Water)
    plant(Entities.Pumpkin)

GRID_SIZE = get_world_size()

while True:
    # check and replant
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            while get_entity_type() == Entities.Dead_Pumpkin:
                plant_single_pumpkin()
                while (not can_harvest()) and (get_entity_type() != Entities.Dead_Pumpkin):
                    use_item(Items.Fertilizer)
            move(North)
        move(East)

    # harvest
    harvest()

    # plant
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            plant_single_pumpkin()
            move(North)
        move(East)
    