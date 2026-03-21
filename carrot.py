while True:
    for i in range(get_world_size()):
        for j in range(get_world_size()):
            harvest()
            while get_water() < 0.75:
                use_item(Items.Water)
            plant(Entities.Carrot)
            move(North)
        move(West)