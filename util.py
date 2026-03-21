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
    if abs(dx) > GRID_SIZE / 2:
        # 如果直接距离大于一半，说明跨界走更近(朝目标反向走)
        if tx > cx: # 目标在右边,往左走
            for _ in range(tx - GRID_SIZE, cx):
                move(West)
        else: # 目标在左边,往右走
            for _ in range(cx - GRID_SIZE, tx):
                move(East)
    else: # 朝目标正向走
        if tx > cx: # 目标在右边
            for _ in range(cx, tx):
                move(East)
        else: # 目标在左边
            for _ in range(tx, cx):
                move(West)

    # 处理 y 轴方向
    dy = ty - cy
    if abs(dy) > GRID_SIZE / 2:
        # 如果直接距离大于一半，说明跨界走更近(朝目标反向走)
        if ty > cy: # 目标在上边,往下走
            for _ in range(ty - GRID_SIZE, cy):
                move(South)
        else: # 目标在下边,往上走
            for _ in range(cy - GRID_SIZE, ty):
                move(North)
    else: # 朝目标正向走
        if ty > cy: # 目标在上边
            for _ in range(cy, ty):
                move(North)
        else: # 目标在下边
            for _ in range(ty, cy):
                move(South)
