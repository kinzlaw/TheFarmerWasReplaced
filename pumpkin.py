# turn to soil
for i in range(get_world_size()):
    for j in range(get_world_size()):
        harvest()
        if get_ground_type() != Grounds.Soil:
            till()
        move(North)
    move(East)

def plant_single_pumpkin():
    # while get_water() < 0.75:
    #     use_item(Items.Water)
    plant(Entities.Pumpkin)

while True:
    # plant
    for i in range(get_world_size()):
        for j in range(get_world_size()):
            plant_single_pumpkin()
            move(North)
        move(West)
    
    # check and replant
    for i in range(get_world_size()):
        for j in range(get_world_size()):
            while get_entity_type() == Entities.Dead_Pumpkin:
                plant_single_pumpkin()
                while (not can_harvest()) and (get_entity_type() != Entities.Dead_Pumpkin):
                    use_item(Items.Fertilizer)
            move(North)
        move(West)

    # harvest
    harvest()
