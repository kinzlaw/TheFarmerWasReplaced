# turn to soil
for i in range(get_world_size()):
    for j in range(get_world_size()):
        harvest()
        if get_ground_type() != Grounds.Soil:
            till()
        move(North)
    move(East)

while True:
    for i in range(get_world_size()):
        for j in range(get_world_size()):
            harvest()
            # while get_water() < 0.75:
            #     use_item(Items.Water)
            plant(Entities.Carrot)
            move(North)
        move(West)