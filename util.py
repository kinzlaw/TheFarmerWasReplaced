# change the whole grid to *ground_type*
def till_grid(ground_type, plant_sunflower = False):
    for i in range(get_world_size()):
        for j in range(get_world_size()):
            harvest()
            if get_ground_type() != ground_type:
                till()
            if plant_sunflower and ground_type == Grounds.Soil: 
                plant(Entities.Sunflower)
            move(North)
        move(West)
    move(West) # back to the very first tile, so can_harvest()

