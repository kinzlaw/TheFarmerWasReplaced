while True:
    plant(Entities.Bush)
    if can_harvest():
        harvest()
    move(North)