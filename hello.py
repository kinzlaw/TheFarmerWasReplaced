while True:
    for i in range(3):
        for j in range(get_world_size()):
            harvest()
            plant(Entities.Bush)
            move(North)
        move(West)