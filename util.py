GRID_SIZE = get_world_size()

# change the whole grid to *ground_type*
def till_grid(ground_type, seed = None):
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            harvest()
            if get_ground_type() != ground_type:
                till()
            if seed: 
                plant(seed)
            move(North)
        move(East)
    move(East) # back to the very first tile, so can_harvest()

# move with least movements
def move_to(cx, cy, tx, ty):
    # 处理 X 轴方向
    dx = tx - cx
    # if abs(dx) > GRID_SIZE / 2:
    #     # 如果直接距离大于一半，说明跨界走更近
    #     move_x = -1 if dx > 0 else 1
    # elif dx == 0:
    #     move_x = 0
    # else:
    #     move_x = 1 if dx > 0 else -1

    # # 如果 X 轴已经对齐，处理 Y 轴
    # if move_x != 0:
    #     next_x = (cx + move_x) % GRID_SIZE
    #     return (next_x, cy)

    # # 处理 Y 轴方向
    # dy = ty - cy
    # if abs(dy) > GRID_SIZE / 2:
    #     move_y = -1 if dy > 0 else 1
    # elif dy == 0:
    #     move_y = 0
    # else:
    #     move_y = 1 if dy > 0 else -1
        
    # next_y = (cy + move_y) % GRID_SIZE
    # return (cx, next_y)