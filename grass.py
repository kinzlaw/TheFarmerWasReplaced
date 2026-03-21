while True:
    for i in range(get_world_size()):
        for j in range(get_world_size()):
            harvest()
            if (i % 2 == 0) and (j % 2 == 0):
                plant(Entities.Tree)
            else:
                plant(Entities.Grass)
            move(North)
        move(West)