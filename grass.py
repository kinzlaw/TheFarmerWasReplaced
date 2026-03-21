# turn to Grasslands
for i in range(get_world_size()):
    for j in range(get_world_size()):
        harvest()
        if get_ground_type() != Grounds.Grassland:
            till()
        move(North)
    move(East)

while True:
    for i in range(get_world_size()):
        for j in range(get_world_size()):
            harvest()
            if (i % 2 == 0) and (j % 2 == 0):
                # while get_water() < 0.75:
                #     use_item(Items.Water)
                plant(Entities.Tree)
            move(North)
        move(West)