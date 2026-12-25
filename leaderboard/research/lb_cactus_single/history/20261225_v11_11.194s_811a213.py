from __builtins__ import *
# 完整轮时间：0:11.174（2026-12-09，原版场景游戏随机 645 轮，累计 7207.178 游戏秒，每轮 131792 Cactus）。

def lb_cactus_single():
    deadline = 0
    move(West)
    till()
    plant(Entities.Cactus)
    v7 = measure()
    move(East)
    till()
    plant(Entities.Cactus)
    v0 = measure()
    move(East)
    till()
    plant(Entities.Cactus)
    v1 = measure()
    if v0 > v1:
        swap(West)
        tmp = v1
        v1 = v0
        v0 = tmp
    move(South)
    till()
    plant(Entities.Cactus)
    v57 = measure()
    move(West)
    till()
    plant(Entities.Cactus)
    v56 = measure()
    if v56 > v57:
        swap(East)
        tmp = v56
        v56 = v57
        v57 = tmp
    move(South)
    till()
    plant(Entities.Cactus)
    v48 = measure()
    if v48 > v56:
        swap(North)
        tmp = v48
        v48 = v56
        v56 = tmp
    move(East)
    till()
    plant(Entities.Cactus)
    v49 = measure()
    again = True
    while again:
        best = 0
        edge = -1
        score = v48 - v49
        if score > best:
            best = score
            edge = 48
        score = v49 - v57
        if score > best:
            best = score
            edge = 57
        if edge == 48:
            swap(West)
            tmp = v49
            v49 = v48
            v48 = tmp
        elif edge == 57:
            swap(North)
            tmp = v49
            v49 = v57
            v57 = tmp
        else:
            again = False
    move(South)
    till()
    plant(Entities.Cactus)
    v41 = measure()
    if v41 > v49:
        swap(North)
        tmp = v41
        v41 = v49
        v49 = tmp
    move(East)
    till()
    plant(Entities.Cactus)
    v42 = measure()
    if v41 > v42:
        swap(West)
        tmp = v42
        v42 = v41
        v41 = tmp
    move(South)
    till()
    plant(Entities.Cactus)
    v34 = measure()
    if v34 > v42:
        swap(North)
        tmp = v34
        v34 = v42
        v42 = tmp
    move(East)
    till()
    plant(Entities.Cactus)
    v35 = measure()
    if v34 > v35:
        swap(West)
        tmp = v35
        v35 = v34
        v34 = tmp
    move(South)
    till()
    plant(Entities.Cactus)
    v27 = measure()
    if v27 > v35:
        swap(North)
        tmp = v27
        v27 = v35
        v35 = tmp
    move(East)
    till()
    plant(Entities.Cactus)
    v28 = measure()
    if v27 > v28:
        swap(West)
        tmp = v28
        v28 = v27
        v27 = tmp
    move(South)
    till()
    plant(Entities.Cactus)
    v20 = measure()
    if v20 > v28:
        swap(North)
        tmp = v20
        v20 = v28
        v28 = tmp
    move(East)
    till()
    plant(Entities.Cactus)
    v21 = measure()
    if v20 > v21:
        swap(West)
        tmp = v21
        v21 = v20
        v20 = tmp
    move(South)
    till()
    plant(Entities.Cactus)
    v13 = measure()
    if v13 > v21:
        swap(North)
        tmp = v13
        v13 = v21
        v21 = tmp
    move(East)
    till()
    plant(Entities.Cactus)
    v14 = measure()
    if v13 > v14:
        swap(West)
        tmp = v14
        v14 = v13
        v13 = tmp
    move(South)
    till()
    plant(Entities.Cactus)
    v6 = measure()
    if v7 <= v14:
        if v6 > v7:
            swap(East)
            tmp = v6
            v6 = v7
            v7 = tmp
    else:
        if v6 > v14:
            swap(North)
            tmp = v6
            v6 = v14
            v14 = tmp
    move(West)
    till()
    plant(Entities.Cactus)
    v5 = measure()
    if v6 <= v13:
        if v5 > v6:
            swap(East)
            tmp = v5
            v5 = v6
            v6 = tmp
    else:
        if v5 > v13:
            swap(North)
            tmp = v5
            v5 = v13
            v13 = tmp
    move(West)
    till()
    plant(Entities.Cactus)
    v4 = measure()
    if v4 > v5:
        swap(East)
        tmp = v4
        v4 = v5
        v5 = tmp
    move(West)
    till()
    plant(Entities.Cactus)
    v3 = measure()
    if v3 > v4:
        swap(East)
        tmp = v3
        v3 = v4
        v4 = tmp
    move(South)
    till()
    plant(Entities.Cactus)
    v59 = measure()
    move(South)
    till()
    plant(Entities.Cactus)
    v51 = measure()
    if v51 > v59:
        swap(North)
        tmp = v51
        v51 = v59
        v59 = tmp
    move(East)
    till()
    plant(Entities.Cactus)
    v52 = measure()
    if v51 > v52:
        swap(West)
        tmp = v52
        v52 = v51
        v51 = tmp
    move(South)
    till()
    plant(Entities.Cactus)
    v44 = measure()
    if v44 > v52:
        swap(North)
        tmp = v44
        v44 = v52
        v52 = tmp
    move(East)
    till()
    plant(Entities.Cactus)
    v45 = measure()
    if v44 > v45:
        swap(West)
        tmp = v45
        v45 = v44
        v44 = tmp
    move(South)
    till()
    plant(Entities.Cactus)
    v37 = measure()
    if v37 > v45:
        swap(North)
        tmp = v37
        v37 = v45
        v45 = tmp
    move(East)
    till()
    plant(Entities.Cactus)
    v38 = measure()
    if v37 > v38:
        swap(West)
        tmp = v38
        v38 = v37
        v37 = tmp
    move(South)
    till()
    plant(Entities.Cactus)
    v30 = measure()
    if v30 > v38:
        swap(North)
        tmp = v30
        v30 = v38
        v38 = tmp
    move(East)
    till()
    plant(Entities.Cactus)
    v31 = measure()
    if v30 > v31:
        swap(West)
        tmp = v31
        v31 = v30
        v30 = tmp
    move(South)
    till()
    plant(Entities.Cactus)
    v23 = measure()
    if v23 > v31:
        swap(North)
        tmp = v23
        v23 = v31
        v31 = tmp
    move(East)
    till()
    plant(Entities.Cactus)
    v16 = measure()
    move(South)
    till()
    plant(Entities.Cactus)
    v8 = measure()
    again = True
    while again:
        best = 0
        edge = -1
        score = v0 - v8
        if score > best:
            best = score
            edge = 0
        score = v8 - v16
        if score > best:
            best = score
            edge = 16
        if edge == 0:
            swap(South)
            tmp = v8
            v8 = v0
            v0 = tmp
        elif edge == 16:
            swap(North)
            tmp = v8
            v8 = v16
            v16 = tmp
        else:
            again = False
    move(East)
    move(North)
    till()
    plant(Entities.Cactus)
    v17 = measure()
    if v16 > v17:
        swap(West)
        tmp = v17
        v17 = v16
        v16 = tmp
    move(East)
    till()
    plant(Entities.Cactus)
    v18 = measure()
    if v17 > v18:
        swap(West)
        tmp = v18
        v18 = v17
        v17 = tmp
    move(South)
    till()
    plant(Entities.Cactus)
    v10 = measure()
    if v10 > v18:
        swap(North)
        tmp = v10
        v10 = v18
        v18 = tmp
    move(East)
    till()
    plant(Entities.Cactus)
    v11 = measure()
    if v10 >= v3:
        if v10 > v11:
            swap(West)
            tmp = v11
            v11 = v10
            v10 = tmp
    else:
        if v3 > v11:
            swap(South)
            tmp = v11
            v11 = v3
            v3 = tmp
    move(West)
    move(South)
    move(South)
    till()
    plant(Entities.Cactus)
    v58 = measure()
    again = True
    while again:
        best = 0
        edge = -1
        score = v57 - v58
        if score > best:
            best = score
            edge = 57
        score = v58 - v59
        if score > best:
            best = score
            edge = 59
        if edge == 57:
            swap(West)
            tmp = v58
            v58 = v57
            v57 = tmp
        elif edge == 59:
            swap(East)
            tmp = v58
            v58 = v59
            v59 = tmp
        else:
            again = False
    pos = 58
    dirty = True
    while dirty:
        dirty = False
        if pos == 58:
            if v57 > v58:
                best = 6 * (v57 - v58) - 15
                edge = 0
                if v58 > v59:
                    score = 6 * (v58 - v59) - 15
                    if score > best:
                        edge = 6
                        best = score
                if edge == 0:
                    swap(West)
                    tmp = v58
                    v58 = v57
                    v57 = tmp
                    pos = 58
                    dirty = True
                elif edge == 6:
                    swap(East)
                    tmp = v58
                    v58 = v59
                    v59 = tmp
                    pos = 58
                    dirty = True
            elif v58 > v59:
                swap(East)
                tmp = v58
                v58 = v59
                v59 = tmp
                pos = 58
                dirty = True
            elif v56 > v57:
                best = 6 * (v56 - v57) - 20
                edge = 1
                if v49 > v57:
                    score = 6 * (v49 - v57) - 20
                    if score > best:
                        edge = 4
                        best = score
                if edge == 1:
                    move(West)
                    swap(West)
                    tmp = v57
                    v57 = v56
                    v56 = tmp
                    pos = 57
                    dirty = True
                elif edge == 4:
                    move(West)
                    swap(South)
                    tmp = v57
                    v57 = v49
                    v49 = tmp
                    pos = 57
                    dirty = True
            elif v49 > v57:
                move(West)
                swap(South)
                tmp = v57
                v57 = v49
                v49 = tmp
                pos = 57
                dirty = True
            elif v48 > v49:
                best = 6 * (v48 - v49) - 25
                edge = 2
                if v48 > v56:
                    score = 6 * (v48 - v56) - 15
                    if score > best:
                        edge = 3
                        best = score
                if v41 > v49:
                    score = 6 * (v41 - v49) - 25
                    if score > best:
                        edge = 5
                        best = score
                if edge == 2:
                    move(West)
                    move(South)
                    swap(West)
                    tmp = v49
                    v49 = v48
                    v48 = tmp
                    pos = 49
                    dirty = True
                elif edge == 3:
                    move(West)
                    move(West)
                    swap(South)
                    tmp = v56
                    v56 = v48
                    v48 = tmp
                    pos = 56
                    dirty = True
                elif edge == 5:
                    move(West)
                    move(South)
                    swap(South)
                    tmp = v49
                    v49 = v41
                    v41 = tmp
                    pos = 49
                    dirty = True
            elif v48 > v56:
                best = 6 * (v48 - v56) - 15
                edge = 3
                if v41 > v49:
                    score = 6 * (v41 - v49) - 25
                    if score > best:
                        edge = 5
                        best = score
                if edge == 3:
                    move(West)
                    move(West)
                    swap(South)
                    tmp = v56
                    v56 = v48
                    v48 = tmp
                    pos = 56
                    dirty = True
                elif edge == 5:
                    move(West)
                    move(South)
                    swap(South)
                    tmp = v49
                    v49 = v41
                    v41 = tmp
                    pos = 49
                    dirty = True
            elif v41 > v49:
                move(West)
                move(South)
                swap(South)
                tmp = v49
                v49 = v41
                v41 = tmp
                pos = 49
                dirty = True
        elif pos == 57:
            if v57 > v58:
                best = 6 * (v57 - v58) - 20
                edge = 0
                if v56 > v57:
                    score = 6 * (v56 - v57) - 20
                    if score > best:
                        edge = 1
                        best = score
                if v49 > v57:
                    score = 6 * (v49 - v57) - 20
                    if score > best:
                        edge = 4
                        best = score
                if edge == 0:
                    swap(East)
                    tmp = v57
                    v57 = v58
                    v58 = tmp
                    pos = 57
                    dirty = True
                elif edge == 1:
                    swap(West)
                    tmp = v57
                    v57 = v56
                    v56 = tmp
                    pos = 57
                    dirty = True
                elif edge == 4:
                    swap(South)
                    tmp = v57
                    v57 = v49
                    v49 = tmp
                    pos = 57
                    dirty = True
            elif v56 > v57:
                best = 6 * (v56 - v57) - 20
                edge = 1
                if v49 > v57:
                    score = 6 * (v49 - v57) - 20
                    if score > best:
                        edge = 4
                        best = score
                if edge == 1:
                    swap(West)
                    tmp = v57
                    v57 = v56
                    v56 = tmp
                    pos = 57
                    dirty = True
                elif edge == 4:
                    swap(South)
                    tmp = v57
                    v57 = v49
                    v49 = tmp
                    pos = 57
                    dirty = True
            elif v49 > v57:
                swap(South)
                tmp = v57
                v57 = v49
                v49 = tmp
                pos = 57
                dirty = True
            elif v48 > v49:
                best = 6 * (v48 - v49) - 25
                edge = 2
                if v48 > v56:
                    score = 6 * (v48 - v56) - 15
                    if score > best:
                        edge = 3
                        best = score
                if v41 > v49:
                    score = 6 * (v41 - v49) - 25
                    if score > best:
                        edge = 5
                        best = score
                if v58 > v59:
                    score = 6 * (v58 - v59) - 15
                    if score > best:
                        edge = 6
                        best = score
                if edge == 2:
                    move(South)
                    swap(West)
                    tmp = v49
                    v49 = v48
                    v48 = tmp
                    pos = 49
                    dirty = True
                elif edge == 3:
                    move(West)
                    swap(South)
                    tmp = v56
                    v56 = v48
                    v48 = tmp
                    pos = 56
                    dirty = True
                elif edge == 5:
                    move(South)
                    swap(South)
                    tmp = v49
                    v49 = v41
                    v41 = tmp
                    pos = 49
                    dirty = True
                elif edge == 6:
                    move(East)
                    swap(East)
                    tmp = v58
                    v58 = v59
                    v59 = tmp
                    pos = 58
                    dirty = True
            elif v48 > v56:
                best = 6 * (v48 - v56) - 15
                edge = 3
                if v41 > v49:
                    score = 6 * (v41 - v49) - 25
                    if score > best:
                        edge = 5
                        best = score
                if v58 > v59:
                    score = 6 * (v58 - v59) - 15
                    if score > best:
                        edge = 6
                        best = score
                if edge == 3:
                    move(West)
                    swap(South)
                    tmp = v56
                    v56 = v48
                    v48 = tmp
                    pos = 56
                    dirty = True
                elif edge == 5:
                    move(South)
                    swap(South)
                    tmp = v49
                    v49 = v41
                    v41 = tmp
                    pos = 49
                    dirty = True
                elif edge == 6:
                    move(East)
                    swap(East)
                    tmp = v58
                    v58 = v59
                    v59 = tmp
                    pos = 58
                    dirty = True
            elif v41 > v49:
                best = 6 * (v41 - v49) - 25
                edge = 5
                if v58 > v59:
                    score = 6 * (v58 - v59) - 15
                    if score > best:
                        edge = 6
                        best = score
                if edge == 5:
                    move(South)
                    swap(South)
                    tmp = v49
                    v49 = v41
                    v41 = tmp
                    pos = 49
                    dirty = True
                elif edge == 6:
                    move(East)
                    swap(East)
                    tmp = v58
                    v58 = v59
                    v59 = tmp
                    pos = 58
                    dirty = True
            elif v58 > v59:
                move(East)
                swap(East)
                tmp = v58
                v58 = v59
                v59 = tmp
                pos = 58
                dirty = True
        elif pos == 56:
            if v56 > v57:
                best = 6 * (v56 - v57) - 15
                edge = 1
                if v48 > v56:
                    score = 6 * (v48 - v56) - 15
                    if score > best:
                        edge = 3
                        best = score
                if edge == 1:
                    swap(East)
                    tmp = v56
                    v56 = v57
                    v57 = tmp
                    pos = 56
                    dirty = True
                elif edge == 3:
                    swap(South)
                    tmp = v56
                    v56 = v48
                    v48 = tmp
                    pos = 56
                    dirty = True
            elif v48 > v56:
                swap(South)
                tmp = v56
                v56 = v48
                v48 = tmp
                pos = 56
                dirty = True
            elif v57 > v58:
                best = 6 * (v57 - v58) - 20
                edge = 0
                if v48 > v49:
                    score = 6 * (v48 - v49) - 20
                    if score > best:
                        edge = 2
                        best = score
                if v49 > v57:
                    score = 6 * (v49 - v57) - 20
                    if score > best:
                        edge = 4
                        best = score
                if edge == 0:
                    move(East)
                    swap(East)
                    tmp = v57
                    v57 = v58
                    v58 = tmp
                    pos = 57
                    dirty = True
                elif edge == 2:
                    move(South)
                    swap(East)
                    tmp = v48
                    v48 = v49
                    v49 = tmp
                    pos = 48
                    dirty = True
                elif edge == 4:
                    move(East)
                    swap(South)
                    tmp = v57
                    v57 = v49
                    v49 = tmp
                    pos = 57
                    dirty = True
            elif v48 > v49:
                best = 6 * (v48 - v49) - 20
                edge = 2
                if v49 > v57:
                    score = 6 * (v49 - v57) - 20
                    if score > best:
                        edge = 4
                        best = score
                if edge == 2:
                    move(South)
                    swap(East)
                    tmp = v48
                    v48 = v49
                    v49 = tmp
                    pos = 48
                    dirty = True
                elif edge == 4:
                    move(East)
                    swap(South)
                    tmp = v57
                    v57 = v49
                    v49 = tmp
                    pos = 57
                    dirty = True
            elif v49 > v57:
                move(East)
                swap(South)
                tmp = v57
                v57 = v49
                v49 = tmp
                pos = 57
                dirty = True
            elif v41 > v49:
                best = 6 * (v41 - v49) - 25
                edge = 5
                if v58 > v59:
                    score = 6 * (v58 - v59) - 15
                    if score > best:
                        edge = 6
                        best = score
                if edge == 5:
                    move(East)
                    move(South)
                    swap(South)
                    tmp = v49
                    v49 = v41
                    v41 = tmp
                    pos = 49
                    dirty = True
                elif edge == 6:
                    move(East)
                    move(East)
                    swap(East)
                    tmp = v58
                    v58 = v59
                    v59 = tmp
                    pos = 58
                    dirty = True
            elif v58 > v59:
                move(East)
                move(East)
                swap(East)
                tmp = v58
                v58 = v59
                v59 = tmp
                pos = 58
                dirty = True
        elif pos == 48:
            if v48 > v49:
                best = 6 * (v48 - v49) - 20
                edge = 2
                if v48 > v56:
                    score = 6 * (v48 - v56) - 20
                    if score > best:
                        edge = 3
                        best = score
                if edge == 2:
                    swap(East)
                    tmp = v48
                    v48 = v49
                    v49 = tmp
                    pos = 48
                    dirty = True
                elif edge == 3:
                    swap(North)
                    tmp = v48
                    v48 = v56
                    v56 = tmp
                    pos = 48
                    dirty = True
            elif v48 > v56:
                swap(North)
                tmp = v48
                v48 = v56
                v56 = tmp
                pos = 48
                dirty = True
            elif v56 > v57:
                best = 6 * (v56 - v57) - 15
                edge = 1
                if v49 > v57:
                    score = 6 * (v49 - v57) - 25
                    if score > best:
                        edge = 4
                        best = score
                if v41 > v49:
                    score = 6 * (v41 - v49) - 25
                    if score > best:
                        edge = 5
                        best = score
                if edge == 1:
                    move(North)
                    swap(East)
                    tmp = v56
                    v56 = v57
                    v57 = tmp
                    pos = 56
                    dirty = True
                elif edge == 4:
                    move(East)
                    swap(North)
                    tmp = v49
                    v49 = v57
                    v57 = tmp
                    pos = 49
                    dirty = True
                elif edge == 5:
                    move(East)
                    swap(South)
                    tmp = v49
                    v49 = v41
                    v41 = tmp
                    pos = 49
                    dirty = True
            elif v49 > v57:
                best = 6 * (v49 - v57) - 25
                edge = 4
                if v41 > v49:
                    score = 6 * (v41 - v49) - 25
                    if score > best:
                        edge = 5
                        best = score
                if edge == 4:
                    move(East)
                    swap(North)
                    tmp = v49
                    v49 = v57
                    v57 = tmp
                    pos = 49
                    dirty = True
                elif edge == 5:
                    move(East)
                    swap(South)
                    tmp = v49
                    v49 = v41
                    v41 = tmp
                    pos = 49
                    dirty = True
            elif v41 > v49:
                move(East)
                swap(South)
                tmp = v49
                v49 = v41
                v41 = tmp
                pos = 49
                dirty = True
            elif v57 > v58:
                move(East)
                move(North)
                swap(East)
                tmp = v57
                v57 = v58
                v58 = tmp
                pos = 57
                dirty = True
            elif v58 > v59:
                move(East)
                move(East)
                move(North)
                swap(East)
                tmp = v58
                v58 = v59
                v59 = tmp
                pos = 58
                dirty = True
        elif pos == 49:
            if v48 > v49:
                best = 6 * (v48 - v49) - 25
                edge = 2
                if v49 > v57:
                    score = 6 * (v49 - v57) - 25
                    if score > best:
                        edge = 4
                        best = score
                if v41 > v49:
                    score = 6 * (v41 - v49) - 25
                    if score > best:
                        edge = 5
                        best = score
                if edge == 2:
                    swap(West)
                    tmp = v49
                    v49 = v48
                    v48 = tmp
                    pos = 49
                    dirty = True
                elif edge == 4:
                    swap(North)
                    tmp = v49
                    v49 = v57
                    v57 = tmp
                    pos = 49
                    dirty = True
                elif edge == 5:
                    swap(South)
                    tmp = v49
                    v49 = v41
                    v41 = tmp
                    pos = 49
                    dirty = True
            elif v49 > v57:
                best = 6 * (v49 - v57) - 25
                edge = 4
                if v41 > v49:
                    score = 6 * (v41 - v49) - 25
                    if score > best:
                        edge = 5
                        best = score
                if edge == 4:
                    swap(North)
                    tmp = v49
                    v49 = v57
                    v57 = tmp
                    pos = 49
                    dirty = True
                elif edge == 5:
                    swap(South)
                    tmp = v49
                    v49 = v41
                    v41 = tmp
                    pos = 49
                    dirty = True
            elif v41 > v49:
                swap(South)
                tmp = v49
                v49 = v41
                v41 = tmp
                pos = 49
                dirty = True
            elif v57 > v58:
                best = 6 * (v57 - v58) - 20
                edge = 0
                if v56 > v57:
                    score = 6 * (v56 - v57) - 20
                    if score > best:
                        edge = 1
                        best = score
                if v48 > v56:
                    score = 6 * (v48 - v56) - 20
                    if score > best:
                        edge = 3
                        best = score
                if edge == 0:
                    move(North)
                    swap(East)
                    tmp = v57
                    v57 = v58
                    v58 = tmp
                    pos = 57
                    dirty = True
                elif edge == 1:
                    move(North)
                    swap(West)
                    tmp = v57
                    v57 = v56
                    v56 = tmp
                    pos = 57
                    dirty = True
                elif edge == 3:
                    move(West)
                    swap(North)
                    tmp = v48
                    v48 = v56
                    v56 = tmp
                    pos = 48
                    dirty = True
            elif v56 > v57:
                best = 6 * (v56 - v57) - 20
                edge = 1
                if v48 > v56:
                    score = 6 * (v48 - v56) - 20
                    if score > best:
                        edge = 3
                        best = score
                if edge == 1:
                    move(North)
                    swap(West)
                    tmp = v57
                    v57 = v56
                    v56 = tmp
                    pos = 57
                    dirty = True
                elif edge == 3:
                    move(West)
                    swap(North)
                    tmp = v48
                    v48 = v56
                    v56 = tmp
                    pos = 48
                    dirty = True
            elif v48 > v56:
                move(West)
                swap(North)
                tmp = v48
                v48 = v56
                v56 = tmp
                pos = 48
                dirty = True
            elif v58 > v59:
                move(East)
                move(North)
                swap(East)
                tmp = v58
                v58 = v59
                v59 = tmp
                pos = 58
                dirty = True
        elif pos == 41:
            if v41 > v49:
                swap(North)
                tmp = v41
                v41 = v49
                v49 = tmp
                pos = 41
                dirty = True
            elif v48 > v49:
                best = 6 * (v48 - v49) - 25
                edge = 2
                if v49 > v57:
                    score = 6 * (v49 - v57) - 25
                    if score > best:
                        edge = 4
                        best = score
                if edge == 2:
                    move(North)
                    swap(West)
                    tmp = v49
                    v49 = v48
                    v48 = tmp
                    pos = 49
                    dirty = True
                elif edge == 4:
                    move(North)
                    swap(North)
                    tmp = v49
                    v49 = v57
                    v57 = tmp
                    pos = 49
                    dirty = True
            elif v49 > v57:
                move(North)
                swap(North)
                tmp = v49
                v49 = v57
                v57 = tmp
                pos = 49
                dirty = True
            elif v57 > v58:
                best = 6 * (v57 - v58) - 20
                edge = 0
                if v56 > v57:
                    score = 6 * (v56 - v57) - 20
                    if score > best:
                        edge = 1
                        best = score
                if v48 > v56:
                    score = 6 * (v48 - v56) - 20
                    if score > best:
                        edge = 3
                        best = score
                if edge == 0:
                    move(North)
                    move(North)
                    swap(East)
                    tmp = v57
                    v57 = v58
                    v58 = tmp
                    pos = 57
                    dirty = True
                elif edge == 1:
                    move(North)
                    move(North)
                    swap(West)
                    tmp = v57
                    v57 = v56
                    v56 = tmp
                    pos = 57
                    dirty = True
                elif edge == 3:
                    move(West)
                    move(North)
                    swap(North)
                    tmp = v48
                    v48 = v56
                    v56 = tmp
                    pos = 48
                    dirty = True
            elif v56 > v57:
                best = 6 * (v56 - v57) - 20
                edge = 1
                if v48 > v56:
                    score = 6 * (v48 - v56) - 20
                    if score > best:
                        edge = 3
                        best = score
                if edge == 1:
                    move(North)
                    move(North)
                    swap(West)
                    tmp = v57
                    v57 = v56
                    v56 = tmp
                    pos = 57
                    dirty = True
                elif edge == 3:
                    move(West)
                    move(North)
                    swap(North)
                    tmp = v48
                    v48 = v56
                    v56 = tmp
                    pos = 48
                    dirty = True
            elif v48 > v56:
                move(West)
                move(North)
                swap(North)
                tmp = v48
                v48 = v56
                v56 = tmp
                pos = 48
                dirty = True
            elif v58 > v59:
                move(East)
                move(North)
                move(North)
                swap(East)
                tmp = v58
                v58 = v59
                v59 = tmp
                pos = 58
                dirty = True
        elif pos == 59:
            if v58 > v59:
                swap(West)
                tmp = v59
                v59 = v58
                v58 = tmp
                pos = 59
                dirty = True
            elif v57 > v58:
                move(West)
                swap(West)
                tmp = v58
                v58 = v57
                v57 = tmp
                pos = 58
                dirty = True
            elif v56 > v57:
                best = 6 * (v56 - v57) - 20
                edge = 1
                if v49 > v57:
                    score = 6 * (v49 - v57) - 20
                    if score > best:
                        edge = 4
                        best = score
                if edge == 1:
                    move(West)
                    move(West)
                    swap(West)
                    tmp = v57
                    v57 = v56
                    v56 = tmp
                    pos = 57
                    dirty = True
                elif edge == 4:
                    move(West)
                    move(West)
                    swap(South)
                    tmp = v57
                    v57 = v49
                    v49 = tmp
                    pos = 57
                    dirty = True
            elif v49 > v57:
                move(West)
                move(West)
                swap(South)
                tmp = v57
                v57 = v49
                v49 = tmp
                pos = 57
                dirty = True
            elif v48 > v49:
                best = 6 * (v48 - v49) - 25
                edge = 2
                if v48 > v56:
                    score = 6 * (v48 - v56) - 15
                    if score > best:
                        edge = 3
                        best = score
                if v41 > v49:
                    score = 6 * (v41 - v49) - 25
                    if score > best:
                        edge = 5
                        best = score
                if edge == 2:
                    move(West)
                    move(West)
                    move(South)
                    swap(West)
                    tmp = v49
                    v49 = v48
                    v48 = tmp
                    pos = 49
                    dirty = True
                elif edge == 3:
                    move(West)
                    move(West)
                    move(West)
                    swap(South)
                    tmp = v56
                    v56 = v48
                    v48 = tmp
                    pos = 56
                    dirty = True
                elif edge == 5:
                    move(West)
                    move(West)
                    move(South)
                    swap(South)
                    tmp = v49
                    v49 = v41
                    v41 = tmp
                    pos = 49
                    dirty = True
            elif v48 > v56:
                best = 6 * (v48 - v56) - 15
                edge = 3
                if v41 > v49:
                    score = 6 * (v41 - v49) - 25
                    if score > best:
                        edge = 5
                        best = score
                if edge == 3:
                    move(West)
                    move(West)
                    move(West)
                    swap(South)
                    tmp = v56
                    v56 = v48
                    v48 = tmp
                    pos = 56
                    dirty = True
                elif edge == 5:
                    move(West)
                    move(West)
                    move(South)
                    swap(South)
                    tmp = v49
                    v49 = v41
                    v41 = tmp
                    pos = 49
                    dirty = True
            elif v41 > v49:
                move(West)
                move(West)
                move(South)
                swap(South)
                tmp = v49
                v49 = v41
                v41 = tmp
                pos = 49
                dirty = True
    if pos == 58:
        move(East)
        move(East)
        move(East)
    elif pos == 57:
        move(East)
        move(East)
        move(East)
        move(East)
    elif pos == 56:
        move(West)
        move(West)
        move(West)
    elif pos == 48:
        move(West)
        move(West)
        move(West)
        move(North)
    elif pos == 49:
        move(East)
        move(East)
        move(East)
        move(East)
        move(North)
    elif pos == 41:
        move(East)
        move(East)
        move(East)
        move(East)
        move(North)
        move(North)
    elif pos == 59:
        move(East)
        move(East)
    till()
    plant(Entities.Cactus)
    v61 = measure()
    pos = 61
    dirty = True
    while dirty:
        dirty = False
        if pos == 61:
            if v5 > v6:
                best = 6 * (v5 - v6) - 10
                edge = 4
                if v5 > v13:
                    score = 6 * (v5 - v13) - 10
                    if score > best:
                        edge = 5
                        best = score
                if v4 > v5:
                    score = 6 * (v4 - v5) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 4:
                    move(North)
                    swap(East)
                    tmp = v5
                    v5 = v6
                    v6 = tmp
                    pos = 5
                    dirty = True
                elif edge == 5:
                    move(North)
                    swap(North)
                    tmp = v5
                    v5 = v13
                    v13 = tmp
                    pos = 5
                    dirty = True
                elif edge == 6:
                    move(North)
                    swap(West)
                    tmp = v5
                    v5 = v4
                    v4 = tmp
                    pos = 5
                    dirty = True
            elif v5 > v13:
                best = 6 * (v5 - v13) - 10
                edge = 5
                if v4 > v5:
                    score = 6 * (v4 - v5) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 5:
                    move(North)
                    swap(North)
                    tmp = v5
                    v5 = v13
                    v13 = tmp
                    pos = 5
                    dirty = True
                elif edge == 6:
                    move(North)
                    swap(West)
                    tmp = v5
                    v5 = v4
                    v4 = tmp
                    pos = 5
                    dirty = True
            elif v4 > v5:
                move(North)
                swap(West)
                tmp = v5
                v5 = v4
                v4 = tmp
                pos = 5
                dirty = True
            elif v13 > v14:
                best = 6 * (v13 - v14) - 15
                edge = 0
                if v13 > v21:
                    score = 6 * (v13 - v21) - 15
                    if score > best:
                        edge = 1
                        best = score
                if v6 > v7:
                    score = 6 * (v6 - v7) - 5
                    if score > best:
                        edge = 2
                        best = score
                if v6 > v14:
                    score = 6 * (v6 - v14) - 5
                    if score > best:
                        edge = 3
                        best = score
                if v3 > v4:
                    score = 6 * (v3 - v4) - 15
                    if score > best:
                        edge = 7
                        best = score
                if edge == 0:
                    move(North)
                    move(North)
                    swap(East)
                    tmp = v13
                    v13 = v14
                    v14 = tmp
                    pos = 13
                    dirty = True
                elif edge == 1:
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
                elif edge == 2:
                    move(East)
                    move(North)
                    swap(East)
                    tmp = v6
                    v6 = v7
                    v7 = tmp
                    pos = 6
                    dirty = True
                elif edge == 3:
                    move(East)
                    move(North)
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
                elif edge == 7:
                    move(West)
                    move(North)
                    swap(West)
                    tmp = v4
                    v4 = v3
                    v3 = tmp
                    pos = 4
                    dirty = True
            elif v13 > v21:
                best = 6 * (v13 - v21) - 15
                edge = 1
                if v6 > v7:
                    score = 6 * (v6 - v7) - 5
                    if score > best:
                        edge = 2
                        best = score
                if v6 > v14:
                    score = 6 * (v6 - v14) - 5
                    if score > best:
                        edge = 3
                        best = score
                if v3 > v4:
                    score = 6 * (v3 - v4) - 15
                    if score > best:
                        edge = 7
                        best = score
                if edge == 1:
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
                elif edge == 2:
                    move(East)
                    move(North)
                    swap(East)
                    tmp = v6
                    v6 = v7
                    v7 = tmp
                    pos = 6
                    dirty = True
                elif edge == 3:
                    move(East)
                    move(North)
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
                elif edge == 7:
                    move(West)
                    move(North)
                    swap(West)
                    tmp = v4
                    v4 = v3
                    v3 = tmp
                    pos = 4
                    dirty = True
            elif v6 > v7:
                best = 6 * (v6 - v7) - 5
                edge = 2
                if v6 > v14:
                    score = 6 * (v6 - v14) - 5
                    if score > best:
                        edge = 3
                        best = score
                if v3 > v4:
                    score = 6 * (v3 - v4) - 15
                    if score > best:
                        edge = 7
                        best = score
                if edge == 2:
                    move(East)
                    move(North)
                    swap(East)
                    tmp = v6
                    v6 = v7
                    v7 = tmp
                    pos = 6
                    dirty = True
                elif edge == 3:
                    move(East)
                    move(North)
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
                elif edge == 7:
                    move(West)
                    move(North)
                    swap(West)
                    tmp = v4
                    v4 = v3
                    v3 = tmp
                    pos = 4
                    dirty = True
            elif v6 > v14:
                best = 6 * (v6 - v14) - 5
                edge = 3
                if v3 > v4:
                    score = 6 * (v3 - v4) - 15
                    if score > best:
                        edge = 7
                        best = score
                if edge == 3:
                    move(East)
                    move(North)
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
                elif edge == 7:
                    move(West)
                    move(North)
                    swap(West)
                    tmp = v4
                    v4 = v3
                    v3 = tmp
                    pos = 4
                    dirty = True
            elif v3 > v4:
                move(West)
                move(North)
                swap(West)
                tmp = v4
                v4 = v3
                v3 = tmp
                pos = 4
                dirty = True
        elif pos == 13:
            if v13 > v14:
                best = 6 * (v13 - v14) - 15
                edge = 0
                if v13 > v21:
                    score = 6 * (v13 - v21) - 15
                    if score > best:
                        edge = 1
                        best = score
                if v5 > v13:
                    score = 6 * (v5 - v13) - 15
                    if score > best:
                        edge = 5
                        best = score
                if edge == 0:
                    swap(East)
                    tmp = v13
                    v13 = v14
                    v14 = tmp
                    pos = 13
                    dirty = True
                elif edge == 1:
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
                elif edge == 5:
                    swap(South)
                    tmp = v13
                    v13 = v5
                    v5 = tmp
                    pos = 13
                    dirty = True
            elif v13 > v21:
                best = 6 * (v13 - v21) - 15
                edge = 1
                if v5 > v13:
                    score = 6 * (v5 - v13) - 15
                    if score > best:
                        edge = 5
                        best = score
                if edge == 1:
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
                elif edge == 5:
                    swap(South)
                    tmp = v13
                    v13 = v5
                    v5 = tmp
                    pos = 13
                    dirty = True
            elif v5 > v13:
                swap(South)
                tmp = v13
                v13 = v5
                v5 = tmp
                pos = 13
                dirty = True
            elif v6 > v14:
                best = 6 * (v6 - v14) - 10
                edge = 3
                if v5 > v6:
                    score = 6 * (v5 - v6) - 10
                    if score > best:
                        edge = 4
                        best = score
                if v4 > v5:
                    score = 6 * (v4 - v5) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 3:
                    move(East)
                    swap(South)
                    tmp = v14
                    v14 = v6
                    v6 = tmp
                    pos = 14
                    dirty = True
                elif edge == 4:
                    move(South)
                    swap(East)
                    tmp = v5
                    v5 = v6
                    v6 = tmp
                    pos = 5
                    dirty = True
                elif edge == 6:
                    move(South)
                    swap(West)
                    tmp = v5
                    v5 = v4
                    v4 = tmp
                    pos = 5
                    dirty = True
            elif v5 > v6:
                best = 6 * (v5 - v6) - 10
                edge = 4
                if v4 > v5:
                    score = 6 * (v4 - v5) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 4:
                    move(South)
                    swap(East)
                    tmp = v5
                    v5 = v6
                    v6 = tmp
                    pos = 5
                    dirty = True
                elif edge == 6:
                    move(South)
                    swap(West)
                    tmp = v5
                    v5 = v4
                    v4 = tmp
                    pos = 5
                    dirty = True
            elif v4 > v5:
                move(South)
                swap(West)
                tmp = v5
                v5 = v4
                v4 = tmp
                pos = 5
                dirty = True
            elif v6 > v7:
                best = 6 * (v6 - v7) - 5
                edge = 2
                if v3 > v4:
                    score = 6 * (v3 - v4) - 15
                    if score > best:
                        edge = 7
                        best = score
                if edge == 2:
                    move(East)
                    move(South)
                    swap(East)
                    tmp = v6
                    v6 = v7
                    v7 = tmp
                    pos = 6
                    dirty = True
                elif edge == 7:
                    move(West)
                    move(South)
                    swap(West)
                    tmp = v4
                    v4 = v3
                    v3 = tmp
                    pos = 4
                    dirty = True
            elif v3 > v4:
                move(West)
                move(South)
                swap(West)
                tmp = v4
                v4 = v3
                v3 = tmp
                pos = 4
                dirty = True
        elif pos == 14:
            if v13 > v14:
                best = 6 * (v13 - v14) - 10
                edge = 0
                if v6 > v14:
                    score = 6 * (v6 - v14) - 10
                    if score > best:
                        edge = 3
                        best = score
                if edge == 0:
                    swap(West)
                    tmp = v14
                    v14 = v13
                    v13 = tmp
                    pos = 14
                    dirty = True
                elif edge == 3:
                    swap(South)
                    tmp = v14
                    v14 = v6
                    v6 = tmp
                    pos = 14
                    dirty = True
            elif v6 > v14:
                swap(South)
                tmp = v14
                v14 = v6
                v6 = tmp
                pos = 14
                dirty = True
            elif v13 > v21:
                best = 6 * (v13 - v21) - 15
                edge = 1
                if v6 > v7:
                    score = 6 * (v6 - v7) - 5
                    if score > best:
                        edge = 2
                        best = score
                if v5 > v6:
                    score = 6 * (v5 - v6) - 5
                    if score > best:
                        edge = 4
                        best = score
                if v5 > v13:
                    score = 6 * (v5 - v13) - 15
                    if score > best:
                        edge = 5
                        best = score
                if edge == 1:
                    move(West)
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
                elif edge == 2:
                    move(South)
                    swap(East)
                    tmp = v6
                    v6 = v7
                    v7 = tmp
                    pos = 6
                    dirty = True
                elif edge == 4:
                    move(South)
                    swap(West)
                    tmp = v6
                    v6 = v5
                    v5 = tmp
                    pos = 6
                    dirty = True
                elif edge == 5:
                    move(West)
                    swap(South)
                    tmp = v13
                    v13 = v5
                    v5 = tmp
                    pos = 13
                    dirty = True
            elif v6 > v7:
                best = 6 * (v6 - v7) - 5
                edge = 2
                if v5 > v6:
                    score = 6 * (v5 - v6) - 5
                    if score > best:
                        edge = 4
                        best = score
                if v5 > v13:
                    score = 6 * (v5 - v13) - 15
                    if score > best:
                        edge = 5
                        best = score
                if edge == 2:
                    move(South)
                    swap(East)
                    tmp = v6
                    v6 = v7
                    v7 = tmp
                    pos = 6
                    dirty = True
                elif edge == 4:
                    move(South)
                    swap(West)
                    tmp = v6
                    v6 = v5
                    v5 = tmp
                    pos = 6
                    dirty = True
                elif edge == 5:
                    move(West)
                    swap(South)
                    tmp = v13
                    v13 = v5
                    v5 = tmp
                    pos = 13
                    dirty = True
            elif v5 > v6:
                best = 6 * (v5 - v6) - 5
                edge = 4
                if v5 > v13:
                    score = 6 * (v5 - v13) - 15
                    if score > best:
                        edge = 5
                        best = score
                if edge == 4:
                    move(South)
                    swap(West)
                    tmp = v6
                    v6 = v5
                    v5 = tmp
                    pos = 6
                    dirty = True
                elif edge == 5:
                    move(West)
                    swap(South)
                    tmp = v13
                    v13 = v5
                    v5 = tmp
                    pos = 13
                    dirty = True
            elif v5 > v13:
                move(West)
                swap(South)
                tmp = v13
                v13 = v5
                v5 = tmp
                pos = 13
                dirty = True
            elif v4 > v5:
                move(West)
                move(South)
                swap(West)
                tmp = v5
                v5 = v4
                v4 = tmp
                pos = 5
                dirty = True
            elif v3 > v4:
                move(West)
                move(West)
                move(South)
                swap(West)
                tmp = v4
                v4 = v3
                v3 = tmp
                pos = 4
                dirty = True
        elif pos == 21:
            if v13 > v21:
                swap(South)
                tmp = v21
                v21 = v13
                v13 = tmp
                pos = 21
                dirty = True
            elif v13 > v14:
                best = 6 * (v13 - v14) - 15
                edge = 0
                if v5 > v13:
                    score = 6 * (v5 - v13) - 15
                    if score > best:
                        edge = 5
                        best = score
                if edge == 0:
                    move(South)
                    swap(East)
                    tmp = v13
                    v13 = v14
                    v14 = tmp
                    pos = 13
                    dirty = True
                elif edge == 5:
                    move(South)
                    swap(South)
                    tmp = v13
                    v13 = v5
                    v5 = tmp
                    pos = 13
                    dirty = True
            elif v5 > v13:
                move(South)
                swap(South)
                tmp = v13
                v13 = v5
                v5 = tmp
                pos = 13
                dirty = True
            elif v6 > v14:
                best = 6 * (v6 - v14) - 10
                edge = 3
                if v5 > v6:
                    score = 6 * (v5 - v6) - 10
                    if score > best:
                        edge = 4
                        best = score
                if v4 > v5:
                    score = 6 * (v4 - v5) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 3:
                    move(East)
                    move(South)
                    swap(South)
                    tmp = v14
                    v14 = v6
                    v6 = tmp
                    pos = 14
                    dirty = True
                elif edge == 4:
                    move(South)
                    move(South)
                    swap(East)
                    tmp = v5
                    v5 = v6
                    v6 = tmp
                    pos = 5
                    dirty = True
                elif edge == 6:
                    move(South)
                    move(South)
                    swap(West)
                    tmp = v5
                    v5 = v4
                    v4 = tmp
                    pos = 5
                    dirty = True
            elif v5 > v6:
                best = 6 * (v5 - v6) - 10
                edge = 4
                if v4 > v5:
                    score = 6 * (v4 - v5) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 4:
                    move(South)
                    move(South)
                    swap(East)
                    tmp = v5
                    v5 = v6
                    v6 = tmp
                    pos = 5
                    dirty = True
                elif edge == 6:
                    move(South)
                    move(South)
                    swap(West)
                    tmp = v5
                    v5 = v4
                    v4 = tmp
                    pos = 5
                    dirty = True
            elif v4 > v5:
                move(South)
                move(South)
                swap(West)
                tmp = v5
                v5 = v4
                v4 = tmp
                pos = 5
                dirty = True
            elif v6 > v7:
                best = 6 * (v6 - v7) - 5
                edge = 2
                if v3 > v4:
                    score = 6 * (v3 - v4) - 15
                    if score > best:
                        edge = 7
                        best = score
                if edge == 2:
                    move(East)
                    move(South)
                    move(South)
                    swap(East)
                    tmp = v6
                    v6 = v7
                    v7 = tmp
                    pos = 6
                    dirty = True
                elif edge == 7:
                    move(West)
                    move(South)
                    move(South)
                    swap(West)
                    tmp = v4
                    v4 = v3
                    v3 = tmp
                    pos = 4
                    dirty = True
            elif v3 > v4:
                move(West)
                move(South)
                move(South)
                swap(West)
                tmp = v4
                v4 = v3
                v3 = tmp
                pos = 4
                dirty = True
        elif pos == 6:
            if v6 > v7:
                best = 6 * (v6 - v7) - 5
                edge = 2
                if v6 > v14:
                    score = 6 * (v6 - v14) - 5
                    if score > best:
                        edge = 3
                        best = score
                if v5 > v6:
                    score = 6 * (v5 - v6) - 5
                    if score > best:
                        edge = 4
                        best = score
                if edge == 2:
                    swap(East)
                    tmp = v6
                    v6 = v7
                    v7 = tmp
                    pos = 6
                    dirty = True
                elif edge == 3:
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
                elif edge == 4:
                    swap(West)
                    tmp = v6
                    v6 = v5
                    v5 = tmp
                    pos = 6
                    dirty = True
            elif v6 > v14:
                best = 6 * (v6 - v14) - 5
                edge = 3
                if v5 > v6:
                    score = 6 * (v5 - v6) - 5
                    if score > best:
                        edge = 4
                        best = score
                if edge == 3:
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
                elif edge == 4:
                    swap(West)
                    tmp = v6
                    v6 = v5
                    v5 = tmp
                    pos = 6
                    dirty = True
            elif v5 > v6:
                swap(West)
                tmp = v6
                v6 = v5
                v5 = tmp
                pos = 6
                dirty = True
            elif v13 > v14:
                best = 6 * (v13 - v14) - 10
                edge = 0
                if v5 > v13:
                    score = 6 * (v5 - v13) - 10
                    if score > best:
                        edge = 5
                        best = score
                if v4 > v5:
                    score = 6 * (v4 - v5) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 0:
                    move(North)
                    swap(West)
                    tmp = v14
                    v14 = v13
                    v13 = tmp
                    pos = 14
                    dirty = True
                elif edge == 5:
                    move(West)
                    swap(North)
                    tmp = v5
                    v5 = v13
                    v13 = tmp
                    pos = 5
                    dirty = True
                elif edge == 6:
                    move(West)
                    swap(West)
                    tmp = v5
                    v5 = v4
                    v4 = tmp
                    pos = 5
                    dirty = True
            elif v5 > v13:
                best = 6 * (v5 - v13) - 10
                edge = 5
                if v4 > v5:
                    score = 6 * (v4 - v5) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 5:
                    move(West)
                    swap(North)
                    tmp = v5
                    v5 = v13
                    v13 = tmp
                    pos = 5
                    dirty = True
                elif edge == 6:
                    move(West)
                    swap(West)
                    tmp = v5
                    v5 = v4
                    v4 = tmp
                    pos = 5
                    dirty = True
            elif v4 > v5:
                move(West)
                swap(West)
                tmp = v5
                v5 = v4
                v4 = tmp
                pos = 5
                dirty = True
            elif v13 > v21:
                best = 6 * (v13 - v21) - 15
                edge = 1
                if v3 > v4:
                    score = 6 * (v3 - v4) - 15
                    if score > best:
                        edge = 7
                        best = score
                if edge == 1:
                    move(West)
                    move(North)
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
                elif edge == 7:
                    move(West)
                    move(West)
                    swap(West)
                    tmp = v4
                    v4 = v3
                    v3 = tmp
                    pos = 4
                    dirty = True
            elif v3 > v4:
                move(West)
                move(West)
                swap(West)
                tmp = v4
                v4 = v3
                v3 = tmp
                pos = 4
                dirty = True
        elif pos == 7:
            if v6 > v7:
                swap(West)
                tmp = v7
                v7 = v6
                v6 = tmp
                pos = 7
                dirty = True
            elif v6 > v14:
                best = 6 * (v6 - v14) - 5
                edge = 3
                if v5 > v6:
                    score = 6 * (v5 - v6) - 5
                    if score > best:
                        edge = 4
                        best = score
                if edge == 3:
                    move(West)
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
                elif edge == 4:
                    move(West)
                    swap(West)
                    tmp = v6
                    v6 = v5
                    v5 = tmp
                    pos = 6
                    dirty = True
            elif v5 > v6:
                move(West)
                swap(West)
                tmp = v6
                v6 = v5
                v5 = tmp
                pos = 6
                dirty = True
            elif v13 > v14:
                best = 6 * (v13 - v14) - 10
                edge = 0
                if v5 > v13:
                    score = 6 * (v5 - v13) - 10
                    if score > best:
                        edge = 5
                        best = score
                if v4 > v5:
                    score = 6 * (v4 - v5) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 0:
                    move(West)
                    move(North)
                    swap(West)
                    tmp = v14
                    v14 = v13
                    v13 = tmp
                    pos = 14
                    dirty = True
                elif edge == 5:
                    move(West)
                    move(West)
                    swap(North)
                    tmp = v5
                    v5 = v13
                    v13 = tmp
                    pos = 5
                    dirty = True
                elif edge == 6:
                    move(West)
                    move(West)
                    swap(West)
                    tmp = v5
                    v5 = v4
                    v4 = tmp
                    pos = 5
                    dirty = True
            elif v5 > v13:
                best = 6 * (v5 - v13) - 10
                edge = 5
                if v4 > v5:
                    score = 6 * (v4 - v5) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 5:
                    move(West)
                    move(West)
                    swap(North)
                    tmp = v5
                    v5 = v13
                    v13 = tmp
                    pos = 5
                    dirty = True
                elif edge == 6:
                    move(West)
                    move(West)
                    swap(West)
                    tmp = v5
                    v5 = v4
                    v4 = tmp
                    pos = 5
                    dirty = True
            elif v4 > v5:
                move(West)
                move(West)
                swap(West)
                tmp = v5
                v5 = v4
                v4 = tmp
                pos = 5
                dirty = True
            elif v13 > v21:
                best = 6 * (v13 - v21) - 15
                edge = 1
                if v3 > v4:
                    score = 6 * (v3 - v4) - 15
                    if score > best:
                        edge = 7
                        best = score
                if edge == 1:
                    move(West)
                    move(West)
                    move(North)
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
                elif edge == 7:
                    move(West)
                    move(West)
                    move(West)
                    swap(West)
                    tmp = v4
                    v4 = v3
                    v3 = tmp
                    pos = 4
                    dirty = True
            elif v3 > v4:
                move(West)
                move(West)
                move(West)
                swap(West)
                tmp = v4
                v4 = v3
                v3 = tmp
                pos = 4
                dirty = True
        elif pos == 5:
            if v5 > v6:
                best = 6 * (v5 - v6) - 10
                edge = 4
                if v5 > v13:
                    score = 6 * (v5 - v13) - 10
                    if score > best:
                        edge = 5
                        best = score
                if v4 > v5:
                    score = 6 * (v4 - v5) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 4:
                    swap(East)
                    tmp = v5
                    v5 = v6
                    v6 = tmp
                    pos = 5
                    dirty = True
                elif edge == 5:
                    swap(North)
                    tmp = v5
                    v5 = v13
                    v13 = tmp
                    pos = 5
                    dirty = True
                elif edge == 6:
                    swap(West)
                    tmp = v5
                    v5 = v4
                    v4 = tmp
                    pos = 5
                    dirty = True
            elif v5 > v13:
                best = 6 * (v5 - v13) - 10
                edge = 5
                if v4 > v5:
                    score = 6 * (v4 - v5) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 5:
                    swap(North)
                    tmp = v5
                    v5 = v13
                    v13 = tmp
                    pos = 5
                    dirty = True
                elif edge == 6:
                    swap(West)
                    tmp = v5
                    v5 = v4
                    v4 = tmp
                    pos = 5
                    dirty = True
            elif v4 > v5:
                swap(West)
                tmp = v5
                v5 = v4
                v4 = tmp
                pos = 5
                dirty = True
            elif v13 > v14:
                best = 6 * (v13 - v14) - 15
                edge = 0
                if v13 > v21:
                    score = 6 * (v13 - v21) - 15
                    if score > best:
                        edge = 1
                        best = score
                if v6 > v7:
                    score = 6 * (v6 - v7) - 5
                    if score > best:
                        edge = 2
                        best = score
                if v6 > v14:
                    score = 6 * (v6 - v14) - 5
                    if score > best:
                        edge = 3
                        best = score
                if v3 > v4:
                    score = 6 * (v3 - v4) - 15
                    if score > best:
                        edge = 7
                        best = score
                if edge == 0:
                    move(North)
                    swap(East)
                    tmp = v13
                    v13 = v14
                    v14 = tmp
                    pos = 13
                    dirty = True
                elif edge == 1:
                    move(North)
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
                elif edge == 2:
                    move(East)
                    swap(East)
                    tmp = v6
                    v6 = v7
                    v7 = tmp
                    pos = 6
                    dirty = True
                elif edge == 3:
                    move(East)
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
                elif edge == 7:
                    move(West)
                    swap(West)
                    tmp = v4
                    v4 = v3
                    v3 = tmp
                    pos = 4
                    dirty = True
            elif v13 > v21:
                best = 6 * (v13 - v21) - 15
                edge = 1
                if v6 > v7:
                    score = 6 * (v6 - v7) - 5
                    if score > best:
                        edge = 2
                        best = score
                if v6 > v14:
                    score = 6 * (v6 - v14) - 5
                    if score > best:
                        edge = 3
                        best = score
                if v3 > v4:
                    score = 6 * (v3 - v4) - 15
                    if score > best:
                        edge = 7
                        best = score
                if edge == 1:
                    move(North)
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
                elif edge == 2:
                    move(East)
                    swap(East)
                    tmp = v6
                    v6 = v7
                    v7 = tmp
                    pos = 6
                    dirty = True
                elif edge == 3:
                    move(East)
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
                elif edge == 7:
                    move(West)
                    swap(West)
                    tmp = v4
                    v4 = v3
                    v3 = tmp
                    pos = 4
                    dirty = True
            elif v6 > v7:
                best = 6 * (v6 - v7) - 5
                edge = 2
                if v6 > v14:
                    score = 6 * (v6 - v14) - 5
                    if score > best:
                        edge = 3
                        best = score
                if v3 > v4:
                    score = 6 * (v3 - v4) - 15
                    if score > best:
                        edge = 7
                        best = score
                if edge == 2:
                    move(East)
                    swap(East)
                    tmp = v6
                    v6 = v7
                    v7 = tmp
                    pos = 6
                    dirty = True
                elif edge == 3:
                    move(East)
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
                elif edge == 7:
                    move(West)
                    swap(West)
                    tmp = v4
                    v4 = v3
                    v3 = tmp
                    pos = 4
                    dirty = True
            elif v6 > v14:
                best = 6 * (v6 - v14) - 5
                edge = 3
                if v3 > v4:
                    score = 6 * (v3 - v4) - 15
                    if score > best:
                        edge = 7
                        best = score
                if edge == 3:
                    move(East)
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
                elif edge == 7:
                    move(West)
                    swap(West)
                    tmp = v4
                    v4 = v3
                    v3 = tmp
                    pos = 4
                    dirty = True
            elif v3 > v4:
                move(West)
                swap(West)
                tmp = v4
                v4 = v3
                v3 = tmp
                pos = 4
                dirty = True
        elif pos == 4:
            if v4 > v5:
                best = 6 * (v4 - v5) - 15
                edge = 6
                if v3 > v4:
                    score = 6 * (v3 - v4) - 15
                    if score > best:
                        edge = 7
                        best = score
                if edge == 6:
                    swap(East)
                    tmp = v4
                    v4 = v5
                    v5 = tmp
                    pos = 4
                    dirty = True
                elif edge == 7:
                    swap(West)
                    tmp = v4
                    v4 = v3
                    v3 = tmp
                    pos = 4
                    dirty = True
            elif v3 > v4:
                swap(West)
                tmp = v4
                v4 = v3
                v3 = tmp
                pos = 4
                dirty = True
            elif v5 > v6:
                best = 6 * (v5 - v6) - 10
                edge = 4
                if v5 > v13:
                    score = 6 * (v5 - v13) - 10
                    if score > best:
                        edge = 5
                        best = score
                if edge == 4:
                    move(East)
                    swap(East)
                    tmp = v5
                    v5 = v6
                    v6 = tmp
                    pos = 5
                    dirty = True
                elif edge == 5:
                    move(East)
                    swap(North)
                    tmp = v5
                    v5 = v13
                    v13 = tmp
                    pos = 5
                    dirty = True
            elif v5 > v13:
                move(East)
                swap(North)
                tmp = v5
                v5 = v13
                v13 = tmp
                pos = 5
                dirty = True
            elif v13 > v14:
                best = 6 * (v13 - v14) - 15
                edge = 0
                if v13 > v21:
                    score = 6 * (v13 - v21) - 15
                    if score > best:
                        edge = 1
                        best = score
                if v6 > v7:
                    score = 6 * (v6 - v7) - 5
                    if score > best:
                        edge = 2
                        best = score
                if v6 > v14:
                    score = 6 * (v6 - v14) - 5
                    if score > best:
                        edge = 3
                        best = score
                if edge == 0:
                    move(East)
                    move(North)
                    swap(East)
                    tmp = v13
                    v13 = v14
                    v14 = tmp
                    pos = 13
                    dirty = True
                elif edge == 1:
                    move(East)
                    move(North)
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
                elif edge == 2:
                    move(East)
                    move(East)
                    swap(East)
                    tmp = v6
                    v6 = v7
                    v7 = tmp
                    pos = 6
                    dirty = True
                elif edge == 3:
                    move(East)
                    move(East)
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
            elif v13 > v21:
                best = 6 * (v13 - v21) - 15
                edge = 1
                if v6 > v7:
                    score = 6 * (v6 - v7) - 5
                    if score > best:
                        edge = 2
                        best = score
                if v6 > v14:
                    score = 6 * (v6 - v14) - 5
                    if score > best:
                        edge = 3
                        best = score
                if edge == 1:
                    move(East)
                    move(North)
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
                elif edge == 2:
                    move(East)
                    move(East)
                    swap(East)
                    tmp = v6
                    v6 = v7
                    v7 = tmp
                    pos = 6
                    dirty = True
                elif edge == 3:
                    move(East)
                    move(East)
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
            elif v6 > v7:
                best = 6 * (v6 - v7) - 5
                edge = 2
                if v6 > v14:
                    score = 6 * (v6 - v14) - 5
                    if score > best:
                        edge = 3
                        best = score
                if edge == 2:
                    move(East)
                    move(East)
                    swap(East)
                    tmp = v6
                    v6 = v7
                    v7 = tmp
                    pos = 6
                    dirty = True
                elif edge == 3:
                    move(East)
                    move(East)
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
            elif v6 > v14:
                move(East)
                move(East)
                swap(North)
                tmp = v6
                v6 = v14
                v14 = tmp
                pos = 6
                dirty = True
        elif pos == 3:
            if v3 > v4:
                swap(East)
                tmp = v3
                v3 = v4
                v4 = tmp
                pos = 3
                dirty = True
            elif v4 > v5:
                move(East)
                swap(East)
                tmp = v4
                v4 = v5
                v5 = tmp
                pos = 4
                dirty = True
            elif v5 > v6:
                best = 6 * (v5 - v6) - 10
                edge = 4
                if v5 > v13:
                    score = 6 * (v5 - v13) - 10
                    if score > best:
                        edge = 5
                        best = score
                if edge == 4:
                    move(East)
                    move(East)
                    swap(East)
                    tmp = v5
                    v5 = v6
                    v6 = tmp
                    pos = 5
                    dirty = True
                elif edge == 5:
                    move(East)
                    move(East)
                    swap(North)
                    tmp = v5
                    v5 = v13
                    v13 = tmp
                    pos = 5
                    dirty = True
            elif v5 > v13:
                move(East)
                move(East)
                swap(North)
                tmp = v5
                v5 = v13
                v13 = tmp
                pos = 5
                dirty = True
            elif v13 > v14:
                best = 6 * (v13 - v14) - 15
                edge = 0
                if v13 > v21:
                    score = 6 * (v13 - v21) - 15
                    if score > best:
                        edge = 1
                        best = score
                if v6 > v7:
                    score = 6 * (v6 - v7) - 5
                    if score > best:
                        edge = 2
                        best = score
                if v6 > v14:
                    score = 6 * (v6 - v14) - 5
                    if score > best:
                        edge = 3
                        best = score
                if edge == 0:
                    move(East)
                    move(East)
                    move(North)
                    swap(East)
                    tmp = v13
                    v13 = v14
                    v14 = tmp
                    pos = 13
                    dirty = True
                elif edge == 1:
                    move(East)
                    move(East)
                    move(North)
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
                elif edge == 2:
                    move(East)
                    move(East)
                    move(East)
                    swap(East)
                    tmp = v6
                    v6 = v7
                    v7 = tmp
                    pos = 6
                    dirty = True
                elif edge == 3:
                    move(East)
                    move(East)
                    move(East)
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
            elif v13 > v21:
                best = 6 * (v13 - v21) - 15
                edge = 1
                if v6 > v7:
                    score = 6 * (v6 - v7) - 5
                    if score > best:
                        edge = 2
                        best = score
                if v6 > v14:
                    score = 6 * (v6 - v14) - 5
                    if score > best:
                        edge = 3
                        best = score
                if edge == 1:
                    move(East)
                    move(East)
                    move(North)
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
                elif edge == 2:
                    move(East)
                    move(East)
                    move(East)
                    swap(East)
                    tmp = v6
                    v6 = v7
                    v7 = tmp
                    pos = 6
                    dirty = True
                elif edge == 3:
                    move(East)
                    move(East)
                    move(East)
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
            elif v6 > v7:
                best = 6 * (v6 - v7) - 5
                edge = 2
                if v6 > v14:
                    score = 6 * (v6 - v14) - 5
                    if score > best:
                        edge = 3
                        best = score
                if edge == 2:
                    move(East)
                    move(East)
                    move(East)
                    swap(East)
                    tmp = v6
                    v6 = v7
                    v7 = tmp
                    pos = 6
                    dirty = True
                elif edge == 3:
                    move(East)
                    move(East)
                    move(East)
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
            elif v6 > v14:
                move(East)
                move(East)
                move(East)
                swap(North)
                tmp = v6
                v6 = v14
                v14 = tmp
                pos = 6
                dirty = True
    if pos == 61:
        move(East)
    elif pos == 13:
        move(East)
        move(South)
        move(South)
    elif pos == 14:
        move(South)
        move(South)
    elif pos == 21:
        move(East)
        move(South)
        move(South)
        move(South)
    elif pos == 6:
        move(South)
    elif pos == 7:
        move(West)
        move(South)
    elif pos == 5:
        move(East)
        move(South)
    elif pos == 4:
        move(East)
        move(East)
        move(South)
    elif pos == 3:
        move(East)
        move(East)
        move(East)
        move(South)
    till()
    plant(Entities.Cactus)
    v62 = measure()
    if v61 > v62:
        swap(West)
        tmp = v62
        v62 = v61
        v61 = tmp
    move(South)
    till()
    plant(Entities.Cactus)
    v54 = measure()
    if v54 > v62:
        swap(North)
        tmp = v54
        v54 = v62
        v62 = tmp
    move(East)
    till()
    plant(Entities.Cactus)
    v55 = measure()
    if v54 > v55:
        swap(West)
        tmp = v55
        v55 = v54
        v54 = tmp
    move(South)
    till()
    deadline = get_time() + 1.002
    plant(Entities.Cactus)
    v47 = measure()
    if v47 > v55:
        swap(North)
        tmp = v47
        v47 = v55
        v55 = tmp
    move(South)
    till()
    plant(Entities.Cactus)
    use_item(Items.Fertilizer, 1)
    v39 = measure()
    again = True
    while again:
        best = 0
        edge = -1
        score = v38 - v39
        if score > best:
            best = score
            edge = 38
        score = v31 - v39
        if score > best:
            best = score
            edge = 31
        score = v39 - v47
        if score > best:
            best = score
            edge = 47
        if edge == 38:
            swap(West)
            tmp = v39
            v39 = v38
            v38 = tmp
        elif edge == 31:
            swap(South)
            tmp = v39
            v39 = v31
            v31 = tmp
        elif edge == 47:
            swap(North)
            tmp = v39
            v39 = v47
            v47 = tmp
        else:
            again = False
    pos = 39
    dirty = True
    while dirty:
        dirty = False
        if pos == 39:
            if v38 > v39:
                best = 6 * (v38 - v39) - 5
                edge = 1
                if v31 > v39:
                    score = 6 * (v31 - v39) - 5
                    if score > best:
                        edge = 4
                        best = score
                if v39 > v47:
                    score = 6 * (v39 - v47) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 1:
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
                elif edge == 4:
                    swap(South)
                    tmp = v39
                    v39 = v31
                    v31 = tmp
                    pos = 39
                    dirty = True
                elif edge == 7:
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
            elif v31 > v39:
                best = 6 * (v31 - v39) - 5
                edge = 4
                if v39 > v47:
                    score = 6 * (v39 - v47) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 4:
                    swap(South)
                    tmp = v39
                    v39 = v31
                    v31 = tmp
                    pos = 39
                    dirty = True
                elif edge == 7:
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
            elif v39 > v47:
                swap(North)
                tmp = v39
                v39 = v47
                v47 = tmp
                pos = 39
                dirty = True
            elif v37 > v38:
                best = 6 * (v37 - v38) - 10
                edge = 0
                if v30 > v31:
                    score = 6 * (v30 - v31) - 10
                    if score > best:
                        edge = 2
                        best = score
                if v30 > v38:
                    score = 6 * (v30 - v38) - 10
                    if score > best:
                        edge = 3
                        best = score
                if v23 > v31:
                    score = 6 * (v23 - v31) - 10
                    if score > best:
                        edge = 5
                        best = score
                if v47 > v55:
                    score = 6 * (v47 - v55) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 0:
                    move(West)
                    swap(West)
                    tmp = v38
                    v38 = v37
                    v37 = tmp
                    pos = 38
                    dirty = True
                elif edge == 2:
                    move(South)
                    swap(West)
                    tmp = v31
                    v31 = v30
                    v30 = tmp
                    pos = 31
                    dirty = True
                elif edge == 3:
                    move(West)
                    swap(South)
                    tmp = v38
                    v38 = v30
                    v30 = tmp
                    pos = 38
                    dirty = True
                elif edge == 5:
                    move(South)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
                elif edge == 6:
                    move(North)
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
            elif v30 > v31:
                best = 6 * (v30 - v31) - 10
                edge = 2
                if v30 > v38:
                    score = 6 * (v30 - v38) - 10
                    if score > best:
                        edge = 3
                        best = score
                if v23 > v31:
                    score = 6 * (v23 - v31) - 10
                    if score > best:
                        edge = 5
                        best = score
                if v47 > v55:
                    score = 6 * (v47 - v55) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 2:
                    move(South)
                    swap(West)
                    tmp = v31
                    v31 = v30
                    v30 = tmp
                    pos = 31
                    dirty = True
                elif edge == 3:
                    move(West)
                    swap(South)
                    tmp = v38
                    v38 = v30
                    v30 = tmp
                    pos = 38
                    dirty = True
                elif edge == 5:
                    move(South)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
                elif edge == 6:
                    move(North)
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
            elif v30 > v38:
                best = 6 * (v30 - v38) - 10
                edge = 3
                if v23 > v31:
                    score = 6 * (v23 - v31) - 10
                    if score > best:
                        edge = 5
                        best = score
                if v47 > v55:
                    score = 6 * (v47 - v55) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 3:
                    move(West)
                    swap(South)
                    tmp = v38
                    v38 = v30
                    v30 = tmp
                    pos = 38
                    dirty = True
                elif edge == 5:
                    move(South)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
                elif edge == 6:
                    move(North)
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
            elif v23 > v31:
                best = 6 * (v23 - v31) - 10
                edge = 5
                if v47 > v55:
                    score = 6 * (v47 - v55) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 5:
                    move(South)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
                elif edge == 6:
                    move(North)
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
            elif v47 > v55:
                move(North)
                swap(North)
                tmp = v47
                v47 = v55
                v55 = tmp
                pos = 47
                dirty = True
        elif pos == 37:
            if v37 > v38:
                swap(East)
                tmp = v37
                v37 = v38
                v38 = tmp
                pos = 37
                dirty = True
            elif v38 > v39:
                best = 6 * (v38 - v39) - 10
                edge = 1
                if v30 > v38:
                    score = 6 * (v30 - v38) - 10
                    if score > best:
                        edge = 3
                        best = score
                if edge == 1:
                    move(East)
                    swap(East)
                    tmp = v38
                    v38 = v39
                    v39 = tmp
                    pos = 38
                    dirty = True
                elif edge == 3:
                    move(East)
                    swap(South)
                    tmp = v38
                    v38 = v30
                    v30 = tmp
                    pos = 38
                    dirty = True
            elif v30 > v38:
                move(East)
                swap(South)
                tmp = v38
                v38 = v30
                v30 = tmp
                pos = 38
                dirty = True
            elif v30 > v31:
                best = 6 * (v30 - v31) - 15
                edge = 2
                if v31 > v39:
                    score = 6 * (v31 - v39) - 5
                    if score > best:
                        edge = 4
                        best = score
                if v39 > v47:
                    score = 6 * (v39 - v47) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 2:
                    move(East)
                    move(South)
                    swap(East)
                    tmp = v30
                    v30 = v31
                    v31 = tmp
                    pos = 30
                    dirty = True
                elif edge == 4:
                    move(East)
                    move(East)
                    swap(South)
                    tmp = v39
                    v39 = v31
                    v31 = tmp
                    pos = 39
                    dirty = True
                elif edge == 7:
                    move(East)
                    move(East)
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
            elif v31 > v39:
                best = 6 * (v31 - v39) - 5
                edge = 4
                if v39 > v47:
                    score = 6 * (v39 - v47) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 4:
                    move(East)
                    move(East)
                    swap(South)
                    tmp = v39
                    v39 = v31
                    v31 = tmp
                    pos = 39
                    dirty = True
                elif edge == 7:
                    move(East)
                    move(East)
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
            elif v39 > v47:
                move(East)
                move(East)
                swap(North)
                tmp = v39
                v39 = v47
                v47 = tmp
                pos = 39
                dirty = True
            elif v23 > v31:
                best = 6 * (v23 - v31) - 10
                edge = 5
                if v47 > v55:
                    score = 6 * (v47 - v55) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 5:
                    move(East)
                    move(East)
                    move(South)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
                elif edge == 6:
                    move(East)
                    move(East)
                    move(North)
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
            elif v47 > v55:
                move(East)
                move(East)
                move(North)
                swap(North)
                tmp = v47
                v47 = v55
                v55 = tmp
                pos = 47
                dirty = True
        elif pos == 38:
            if v37 > v38:
                best = 6 * (v37 - v38) - 10
                edge = 0
                if v38 > v39:
                    score = 6 * (v38 - v39) - 10
                    if score > best:
                        edge = 1
                        best = score
                if v30 > v38:
                    score = 6 * (v30 - v38) - 10
                    if score > best:
                        edge = 3
                        best = score
                if edge == 0:
                    swap(West)
                    tmp = v38
                    v38 = v37
                    v37 = tmp
                    pos = 38
                    dirty = True
                elif edge == 1:
                    swap(East)
                    tmp = v38
                    v38 = v39
                    v39 = tmp
                    pos = 38
                    dirty = True
                elif edge == 3:
                    swap(South)
                    tmp = v38
                    v38 = v30
                    v30 = tmp
                    pos = 38
                    dirty = True
            elif v38 > v39:
                best = 6 * (v38 - v39) - 10
                edge = 1
                if v30 > v38:
                    score = 6 * (v30 - v38) - 10
                    if score > best:
                        edge = 3
                        best = score
                if edge == 1:
                    swap(East)
                    tmp = v38
                    v38 = v39
                    v39 = tmp
                    pos = 38
                    dirty = True
                elif edge == 3:
                    swap(South)
                    tmp = v38
                    v38 = v30
                    v30 = tmp
                    pos = 38
                    dirty = True
            elif v30 > v38:
                swap(South)
                tmp = v38
                v38 = v30
                v30 = tmp
                pos = 38
                dirty = True
            elif v30 > v31:
                best = 6 * (v30 - v31) - 15
                edge = 2
                if v31 > v39:
                    score = 6 * (v31 - v39) - 5
                    if score > best:
                        edge = 4
                        best = score
                if v39 > v47:
                    score = 6 * (v39 - v47) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 2:
                    move(South)
                    swap(East)
                    tmp = v30
                    v30 = v31
                    v31 = tmp
                    pos = 30
                    dirty = True
                elif edge == 4:
                    move(East)
                    swap(South)
                    tmp = v39
                    v39 = v31
                    v31 = tmp
                    pos = 39
                    dirty = True
                elif edge == 7:
                    move(East)
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
            elif v31 > v39:
                best = 6 * (v31 - v39) - 5
                edge = 4
                if v39 > v47:
                    score = 6 * (v39 - v47) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 4:
                    move(East)
                    swap(South)
                    tmp = v39
                    v39 = v31
                    v31 = tmp
                    pos = 39
                    dirty = True
                elif edge == 7:
                    move(East)
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
            elif v39 > v47:
                move(East)
                swap(North)
                tmp = v39
                v39 = v47
                v47 = tmp
                pos = 39
                dirty = True
            elif v23 > v31:
                best = 6 * (v23 - v31) - 10
                edge = 5
                if v47 > v55:
                    score = 6 * (v47 - v55) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 5:
                    move(East)
                    move(South)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
                elif edge == 6:
                    move(East)
                    move(North)
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
            elif v47 > v55:
                move(East)
                move(North)
                swap(North)
                tmp = v47
                v47 = v55
                v55 = tmp
                pos = 47
                dirty = True
        elif pos == 30:
            if v30 > v31:
                best = 6 * (v30 - v31) - 15
                edge = 2
                if v30 > v38:
                    score = 6 * (v30 - v38) - 15
                    if score > best:
                        edge = 3
                        best = score
                if edge == 2:
                    swap(East)
                    tmp = v30
                    v30 = v31
                    v31 = tmp
                    pos = 30
                    dirty = True
                elif edge == 3:
                    swap(North)
                    tmp = v30
                    v30 = v38
                    v38 = tmp
                    pos = 30
                    dirty = True
            elif v30 > v38:
                swap(North)
                tmp = v30
                v30 = v38
                v38 = tmp
                pos = 30
                dirty = True
            elif v37 > v38:
                best = 6 * (v37 - v38) - 10
                edge = 0
                if v38 > v39:
                    score = 6 * (v38 - v39) - 10
                    if score > best:
                        edge = 1
                        best = score
                if v31 > v39:
                    score = 6 * (v31 - v39) - 10
                    if score > best:
                        edge = 4
                        best = score
                if v23 > v31:
                    score = 6 * (v23 - v31) - 10
                    if score > best:
                        edge = 5
                        best = score
                if edge == 0:
                    move(North)
                    swap(West)
                    tmp = v38
                    v38 = v37
                    v37 = tmp
                    pos = 38
                    dirty = True
                elif edge == 1:
                    move(North)
                    swap(East)
                    tmp = v38
                    v38 = v39
                    v39 = tmp
                    pos = 38
                    dirty = True
                elif edge == 4:
                    move(East)
                    swap(North)
                    tmp = v31
                    v31 = v39
                    v39 = tmp
                    pos = 31
                    dirty = True
                elif edge == 5:
                    move(East)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
            elif v38 > v39:
                best = 6 * (v38 - v39) - 10
                edge = 1
                if v31 > v39:
                    score = 6 * (v31 - v39) - 10
                    if score > best:
                        edge = 4
                        best = score
                if v23 > v31:
                    score = 6 * (v23 - v31) - 10
                    if score > best:
                        edge = 5
                        best = score
                if edge == 1:
                    move(North)
                    swap(East)
                    tmp = v38
                    v38 = v39
                    v39 = tmp
                    pos = 38
                    dirty = True
                elif edge == 4:
                    move(East)
                    swap(North)
                    tmp = v31
                    v31 = v39
                    v39 = tmp
                    pos = 31
                    dirty = True
                elif edge == 5:
                    move(East)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
            elif v31 > v39:
                best = 6 * (v31 - v39) - 10
                edge = 4
                if v23 > v31:
                    score = 6 * (v23 - v31) - 10
                    if score > best:
                        edge = 5
                        best = score
                if edge == 4:
                    move(East)
                    swap(North)
                    tmp = v31
                    v31 = v39
                    v39 = tmp
                    pos = 31
                    dirty = True
                elif edge == 5:
                    move(East)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
            elif v23 > v31:
                move(East)
                swap(South)
                tmp = v31
                v31 = v23
                v23 = tmp
                pos = 31
                dirty = True
            elif v39 > v47:
                move(East)
                move(North)
                swap(North)
                tmp = v39
                v39 = v47
                v47 = tmp
                pos = 39
                dirty = True
            elif v47 > v55:
                move(East)
                move(North)
                move(North)
                swap(North)
                tmp = v47
                v47 = v55
                v55 = tmp
                pos = 47
                dirty = True
        elif pos == 31:
            if v30 > v31:
                best = 6 * (v30 - v31) - 10
                edge = 2
                if v31 > v39:
                    score = 6 * (v31 - v39) - 10
                    if score > best:
                        edge = 4
                        best = score
                if v23 > v31:
                    score = 6 * (v23 - v31) - 10
                    if score > best:
                        edge = 5
                        best = score
                if edge == 2:
                    swap(West)
                    tmp = v31
                    v31 = v30
                    v30 = tmp
                    pos = 31
                    dirty = True
                elif edge == 4:
                    swap(North)
                    tmp = v31
                    v31 = v39
                    v39 = tmp
                    pos = 31
                    dirty = True
                elif edge == 5:
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
            elif v31 > v39:
                best = 6 * (v31 - v39) - 10
                edge = 4
                if v23 > v31:
                    score = 6 * (v23 - v31) - 10
                    if score > best:
                        edge = 5
                        best = score
                if edge == 4:
                    swap(North)
                    tmp = v31
                    v31 = v39
                    v39 = tmp
                    pos = 31
                    dirty = True
                elif edge == 5:
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
            elif v23 > v31:
                swap(South)
                tmp = v31
                v31 = v23
                v23 = tmp
                pos = 31
                dirty = True
            elif v38 > v39:
                best = 6 * (v38 - v39) - 5
                edge = 1
                if v30 > v38:
                    score = 6 * (v30 - v38) - 15
                    if score > best:
                        edge = 3
                        best = score
                if v39 > v47:
                    score = 6 * (v39 - v47) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 1:
                    move(North)
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
                elif edge == 3:
                    move(West)
                    swap(North)
                    tmp = v30
                    v30 = v38
                    v38 = tmp
                    pos = 30
                    dirty = True
                elif edge == 7:
                    move(North)
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
            elif v30 > v38:
                best = 6 * (v30 - v38) - 15
                edge = 3
                if v39 > v47:
                    score = 6 * (v39 - v47) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 3:
                    move(West)
                    swap(North)
                    tmp = v30
                    v30 = v38
                    v38 = tmp
                    pos = 30
                    dirty = True
                elif edge == 7:
                    move(North)
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
            elif v39 > v47:
                move(North)
                swap(North)
                tmp = v39
                v39 = v47
                v47 = tmp
                pos = 39
                dirty = True
            elif v37 > v38:
                best = 6 * (v37 - v38) - 10
                edge = 0
                if v47 > v55:
                    score = 6 * (v47 - v55) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 0:
                    move(West)
                    move(North)
                    swap(West)
                    tmp = v38
                    v38 = v37
                    v37 = tmp
                    pos = 38
                    dirty = True
                elif edge == 6:
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
            elif v47 > v55:
                move(North)
                move(North)
                swap(North)
                tmp = v47
                v47 = v55
                v55 = tmp
                pos = 47
                dirty = True
        elif pos == 23:
            if v23 > v31:
                swap(North)
                tmp = v23
                v23 = v31
                v31 = tmp
                pos = 23
                dirty = True
            elif v30 > v31:
                best = 6 * (v30 - v31) - 10
                edge = 2
                if v31 > v39:
                    score = 6 * (v31 - v39) - 10
                    if score > best:
                        edge = 4
                        best = score
                if edge == 2:
                    move(North)
                    swap(West)
                    tmp = v31
                    v31 = v30
                    v30 = tmp
                    pos = 31
                    dirty = True
                elif edge == 4:
                    move(North)
                    swap(North)
                    tmp = v31
                    v31 = v39
                    v39 = tmp
                    pos = 31
                    dirty = True
            elif v31 > v39:
                move(North)
                swap(North)
                tmp = v31
                v31 = v39
                v39 = tmp
                pos = 31
                dirty = True
            elif v38 > v39:
                best = 6 * (v38 - v39) - 5
                edge = 1
                if v30 > v38:
                    score = 6 * (v30 - v38) - 15
                    if score > best:
                        edge = 3
                        best = score
                if v39 > v47:
                    score = 6 * (v39 - v47) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 1:
                    move(North)
                    move(North)
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
                elif edge == 3:
                    move(West)
                    move(North)
                    swap(North)
                    tmp = v30
                    v30 = v38
                    v38 = tmp
                    pos = 30
                    dirty = True
                elif edge == 7:
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
            elif v30 > v38:
                best = 6 * (v30 - v38) - 15
                edge = 3
                if v39 > v47:
                    score = 6 * (v39 - v47) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 3:
                    move(West)
                    move(North)
                    swap(North)
                    tmp = v30
                    v30 = v38
                    v38 = tmp
                    pos = 30
                    dirty = True
                elif edge == 7:
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
            elif v39 > v47:
                move(North)
                move(North)
                swap(North)
                tmp = v39
                v39 = v47
                v47 = tmp
                pos = 39
                dirty = True
            elif v37 > v38:
                best = 6 * (v37 - v38) - 10
                edge = 0
                if v47 > v55:
                    score = 6 * (v47 - v55) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 0:
                    move(West)
                    move(North)
                    move(North)
                    swap(West)
                    tmp = v38
                    v38 = v37
                    v37 = tmp
                    pos = 38
                    dirty = True
                elif edge == 6:
                    move(North)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
            elif v47 > v55:
                move(North)
                move(North)
                move(North)
                swap(North)
                tmp = v47
                v47 = v55
                v55 = tmp
                pos = 47
                dirty = True
        elif pos == 47:
            if v47 > v55:
                best = 6 * (v47 - v55) - 10
                edge = 6
                if v39 > v47:
                    score = 6 * (v39 - v47) - 10
                    if score > best:
                        edge = 7
                        best = score
                if edge == 6:
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
                elif edge == 7:
                    swap(South)
                    tmp = v47
                    v47 = v39
                    v39 = tmp
                    pos = 47
                    dirty = True
            elif v39 > v47:
                swap(South)
                tmp = v47
                v47 = v39
                v39 = tmp
                pos = 47
                dirty = True
            elif v38 > v39:
                best = 6 * (v38 - v39) - 5
                edge = 1
                if v31 > v39:
                    score = 6 * (v31 - v39) - 5
                    if score > best:
                        edge = 4
                        best = score
                if edge == 1:
                    move(South)
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
                elif edge == 4:
                    move(South)
                    swap(South)
                    tmp = v39
                    v39 = v31
                    v31 = tmp
                    pos = 39
                    dirty = True
            elif v31 > v39:
                move(South)
                swap(South)
                tmp = v39
                v39 = v31
                v31 = tmp
                pos = 39
                dirty = True
            elif v37 > v38:
                best = 6 * (v37 - v38) - 10
                edge = 0
                if v30 > v31:
                    score = 6 * (v30 - v31) - 10
                    if score > best:
                        edge = 2
                        best = score
                if v30 > v38:
                    score = 6 * (v30 - v38) - 10
                    if score > best:
                        edge = 3
                        best = score
                if v23 > v31:
                    score = 6 * (v23 - v31) - 10
                    if score > best:
                        edge = 5
                        best = score
                if edge == 0:
                    move(West)
                    move(South)
                    swap(West)
                    tmp = v38
                    v38 = v37
                    v37 = tmp
                    pos = 38
                    dirty = True
                elif edge == 2:
                    move(South)
                    move(South)
                    swap(West)
                    tmp = v31
                    v31 = v30
                    v30 = tmp
                    pos = 31
                    dirty = True
                elif edge == 3:
                    move(West)
                    move(South)
                    swap(South)
                    tmp = v38
                    v38 = v30
                    v30 = tmp
                    pos = 38
                    dirty = True
                elif edge == 5:
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
            elif v30 > v31:
                best = 6 * (v30 - v31) - 10
                edge = 2
                if v30 > v38:
                    score = 6 * (v30 - v38) - 10
                    if score > best:
                        edge = 3
                        best = score
                if v23 > v31:
                    score = 6 * (v23 - v31) - 10
                    if score > best:
                        edge = 5
                        best = score
                if edge == 2:
                    move(South)
                    move(South)
                    swap(West)
                    tmp = v31
                    v31 = v30
                    v30 = tmp
                    pos = 31
                    dirty = True
                elif edge == 3:
                    move(West)
                    move(South)
                    swap(South)
                    tmp = v38
                    v38 = v30
                    v30 = tmp
                    pos = 38
                    dirty = True
                elif edge == 5:
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
            elif v30 > v38:
                best = 6 * (v30 - v38) - 10
                edge = 3
                if v23 > v31:
                    score = 6 * (v23 - v31) - 10
                    if score > best:
                        edge = 5
                        best = score
                if edge == 3:
                    move(West)
                    move(South)
                    swap(South)
                    tmp = v38
                    v38 = v30
                    v30 = tmp
                    pos = 38
                    dirty = True
                elif edge == 5:
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
            elif v23 > v31:
                move(South)
                move(South)
                swap(South)
                tmp = v31
                v31 = v23
                v23 = tmp
                pos = 31
                dirty = True
        elif pos == 55:
            if v47 > v55:
                swap(South)
                tmp = v55
                v55 = v47
                v47 = tmp
                pos = 55
                dirty = True
            elif v39 > v47:
                move(South)
                swap(South)
                tmp = v47
                v47 = v39
                v39 = tmp
                pos = 47
                dirty = True
            elif v38 > v39:
                best = 6 * (v38 - v39) - 5
                edge = 1
                if v31 > v39:
                    score = 6 * (v31 - v39) - 5
                    if score > best:
                        edge = 4
                        best = score
                if edge == 1:
                    move(South)
                    move(South)
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
                elif edge == 4:
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v39
                    v39 = v31
                    v31 = tmp
                    pos = 39
                    dirty = True
            elif v31 > v39:
                move(South)
                move(South)
                swap(South)
                tmp = v39
                v39 = v31
                v31 = tmp
                pos = 39
                dirty = True
            elif v37 > v38:
                best = 6 * (v37 - v38) - 10
                edge = 0
                if v30 > v31:
                    score = 6 * (v30 - v31) - 10
                    if score > best:
                        edge = 2
                        best = score
                if v30 > v38:
                    score = 6 * (v30 - v38) - 10
                    if score > best:
                        edge = 3
                        best = score
                if v23 > v31:
                    score = 6 * (v23 - v31) - 10
                    if score > best:
                        edge = 5
                        best = score
                if edge == 0:
                    move(West)
                    move(South)
                    move(South)
                    swap(West)
                    tmp = v38
                    v38 = v37
                    v37 = tmp
                    pos = 38
                    dirty = True
                elif edge == 2:
                    move(South)
                    move(South)
                    move(South)
                    swap(West)
                    tmp = v31
                    v31 = v30
                    v30 = tmp
                    pos = 31
                    dirty = True
                elif edge == 3:
                    move(West)
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v38
                    v38 = v30
                    v30 = tmp
                    pos = 38
                    dirty = True
                elif edge == 5:
                    move(South)
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
            elif v30 > v31:
                best = 6 * (v30 - v31) - 10
                edge = 2
                if v30 > v38:
                    score = 6 * (v30 - v38) - 10
                    if score > best:
                        edge = 3
                        best = score
                if v23 > v31:
                    score = 6 * (v23 - v31) - 10
                    if score > best:
                        edge = 5
                        best = score
                if edge == 2:
                    move(South)
                    move(South)
                    move(South)
                    swap(West)
                    tmp = v31
                    v31 = v30
                    v30 = tmp
                    pos = 31
                    dirty = True
                elif edge == 3:
                    move(West)
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v38
                    v38 = v30
                    v30 = tmp
                    pos = 38
                    dirty = True
                elif edge == 5:
                    move(South)
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
            elif v30 > v38:
                best = 6 * (v30 - v38) - 10
                edge = 3
                if v23 > v31:
                    score = 6 * (v23 - v31) - 10
                    if score > best:
                        edge = 5
                        best = score
                if edge == 3:
                    move(West)
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v38
                    v38 = v30
                    v30 = tmp
                    pos = 38
                    dirty = True
                elif edge == 5:
                    move(South)
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
            elif v23 > v31:
                move(South)
                move(South)
                move(South)
                swap(South)
                tmp = v31
                v31 = v23
                v23 = tmp
                pos = 31
                dirty = True
    if pos == 39:
        move(East)
    elif pos == 37:
        move(East)
        move(East)
        move(East)
    elif pos == 38:
        move(East)
        move(East)
    elif pos == 30:
        move(East)
        move(East)
        move(North)
    elif pos == 31:
        move(East)
        move(North)
    elif pos == 23:
        move(East)
        move(North)
        move(North)
    elif pos == 47:
        move(East)
        move(South)
    elif pos == 55:
        move(East)
        move(South)
        move(South)
    till()
    use_item(Items.Water, 4)
    born32 = get_time()
    active32 = True
    due = born32 + 0.210334
    if due > deadline:
        deadline = due
    plant(Entities.Cactus)
    v32 = measure()
    move(South)
    till()
    plant(Entities.Cactus)
    use_item(Items.Fertilizer, 1)
    v24 = measure()
    again = True
    while again:
        best = 0
        edge = -1
        score = v16 - v24
        if score > best:
            best = score
            edge = 16
        score = v24 - v32
        if score > best:
            best = score
            edge = 32
        if edge == 16:
            swap(South)
            tmp = v24
            v24 = v16
            v16 = tmp
        elif edge == 32:
            swap(North)
            tmp = v24
            v24 = v32
            v32 = tmp
            if active32:
                active32 = False
                elapsed = get_time() - born32 - 0.035
                if elapsed < 0.208334:
                    due = born32 + 1.002 - 3.8 * elapsed
                    if deadline < due:
                        deadline = due
        else:
            again = False
    pos = 24
    dirty = True
    while dirty:
        dirty = False
        if pos == 24:
            if v16 > v24:
                swap(South)
                tmp = v24
                v24 = v16
                v16 = tmp
                pos = 24
                dirty = True
            elif v16 > v17:
                best = 6 * (v16 - v17) - 10
                edge = 1
                if v8 > v16:
                    score = 6 * (v8 - v16) - 10
                    if score > best:
                        edge = 3
                        best = score
                if edge == 1:
                    move(South)
                    swap(East)
                    tmp = v16
                    v16 = v17
                    v17 = tmp
                    pos = 16
                    dirty = True
                elif edge == 3:
                    move(South)
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
            elif v8 > v16:
                move(South)
                swap(South)
                tmp = v16
                v16 = v8
                v8 = tmp
                pos = 16
                dirty = True
            elif v0 > v8:
                move(South)
                move(South)
                swap(South)
                tmp = v8
                v8 = v0
                v0 = tmp
                pos = 8
                dirty = True
        elif pos == 0:
            if v0 > v8:
                swap(North)
                tmp = v0
                v0 = v8
                v8 = tmp
                pos = 0
                dirty = True
            elif v8 > v16:
                move(North)
                swap(North)
                tmp = v8
                v8 = v16
                v16 = tmp
                pos = 8
                dirty = True
            elif v16 > v17:
                best = 6 * (v16 - v17) - 10
                edge = 1
                if v16 > v24:
                    score = 6 * (v16 - v24) - 10
                    if score > best:
                        edge = 2
                        best = score
                if edge == 1:
                    move(North)
                    move(North)
                    swap(East)
                    tmp = v16
                    v16 = v17
                    v17 = tmp
                    pos = 16
                    dirty = True
                elif edge == 2:
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v16
                    v16 = v24
                    v24 = tmp
                    pos = 16
                    dirty = True
            elif v16 > v24:
                move(North)
                move(North)
                swap(North)
                tmp = v16
                v16 = v24
                v24 = tmp
                pos = 16
                dirty = True
        elif pos == 8:
            if v0 > v8:
                best = 6 * (v0 - v8) - 15
                edge = 0
                if v8 > v16:
                    score = 6 * (v8 - v16) - 15
                    if score > best:
                        edge = 3
                        best = score
                if edge == 0:
                    swap(South)
                    tmp = v8
                    v8 = v0
                    v0 = tmp
                    pos = 8
                    dirty = True
                elif edge == 3:
                    swap(North)
                    tmp = v8
                    v8 = v16
                    v16 = tmp
                    pos = 8
                    dirty = True
            elif v8 > v16:
                swap(North)
                tmp = v8
                v8 = v16
                v16 = tmp
                pos = 8
                dirty = True
            elif v16 > v17:
                best = 6 * (v16 - v17) - 10
                edge = 1
                if v16 > v24:
                    score = 6 * (v16 - v24) - 10
                    if score > best:
                        edge = 2
                        best = score
                if edge == 1:
                    move(North)
                    swap(East)
                    tmp = v16
                    v16 = v17
                    v17 = tmp
                    pos = 16
                    dirty = True
                elif edge == 2:
                    move(North)
                    swap(North)
                    tmp = v16
                    v16 = v24
                    v24 = tmp
                    pos = 16
                    dirty = True
            elif v16 > v24:
                move(North)
                swap(North)
                tmp = v16
                v16 = v24
                v24 = tmp
                pos = 16
                dirty = True
        elif pos == 16:
            if v16 > v17:
                best = 6 * (v16 - v17) - 10
                edge = 1
                if v16 > v24:
                    score = 6 * (v16 - v24) - 10
                    if score > best:
                        edge = 2
                        best = score
                if v8 > v16:
                    score = 6 * (v8 - v16) - 10
                    if score > best:
                        edge = 3
                        best = score
                if edge == 1:
                    swap(East)
                    tmp = v16
                    v16 = v17
                    v17 = tmp
                    pos = 16
                    dirty = True
                elif edge == 2:
                    swap(North)
                    tmp = v16
                    v16 = v24
                    v24 = tmp
                    pos = 16
                    dirty = True
                elif edge == 3:
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
            elif v16 > v24:
                best = 6 * (v16 - v24) - 10
                edge = 2
                if v8 > v16:
                    score = 6 * (v8 - v16) - 10
                    if score > best:
                        edge = 3
                        best = score
                if edge == 2:
                    swap(North)
                    tmp = v16
                    v16 = v24
                    v24 = tmp
                    pos = 16
                    dirty = True
                elif edge == 3:
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
            elif v8 > v16:
                swap(South)
                tmp = v16
                v16 = v8
                v8 = tmp
                pos = 16
                dirty = True
            elif v0 > v8:
                move(South)
                swap(South)
                tmp = v8
                v8 = v0
                v0 = tmp
                pos = 8
                dirty = True
        elif pos == 17:
            if v16 > v17:
                swap(West)
                tmp = v17
                v17 = v16
                v16 = tmp
                pos = 17
                dirty = True
            elif v16 > v24:
                best = 6 * (v16 - v24) - 10
                edge = 2
                if v8 > v16:
                    score = 6 * (v8 - v16) - 10
                    if score > best:
                        edge = 3
                        best = score
                if edge == 2:
                    move(West)
                    swap(North)
                    tmp = v16
                    v16 = v24
                    v24 = tmp
                    pos = 16
                    dirty = True
                elif edge == 3:
                    move(West)
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
            elif v8 > v16:
                move(West)
                swap(South)
                tmp = v16
                v16 = v8
                v8 = tmp
                pos = 16
                dirty = True
            elif v0 > v8:
                move(West)
                move(South)
                swap(South)
                tmp = v8
                v8 = v0
                v0 = tmp
                pos = 8
                dirty = True
    if pos == 24:
        move(East)
    elif pos == 0:
        move(East)
        move(North)
        move(North)
        move(North)
    elif pos == 8:
        move(East)
        move(North)
        move(North)
    elif pos == 16:
        move(East)
        move(North)
    elif pos == 17:
        move(North)
    till()
    plant(Entities.Cactus)
    use_item(Items.Fertilizer, 1)
    v25 = measure()
    if v24 >= v17:
        if v24 > v25:
            swap(West)
            tmp = v25
            v25 = v24
            v24 = tmp
    else:
        if v17 > v25:
            swap(South)
            tmp = v25
            v25 = v17
            v17 = tmp
    pos = 25
    dirty = True
    while dirty:
        dirty = False
        if pos == 25:
            if v17 > v25:
                best = 6 * (v17 - v25) - 0
                edge = 5
                if v24 > v25:
                    score = 6 * (v24 - v25) - 0
                    if score > best:
                        edge = 6
                        best = score
                if edge == 5:
                    swap(South)
                    tmp = v25
                    v25 = v17
                    v17 = tmp
                    pos = 25
                    dirty = True
                elif edge == 6:
                    swap(West)
                    tmp = v25
                    v25 = v24
                    v24 = tmp
                    pos = 25
                    dirty = True
            elif v24 > v25:
                swap(West)
                tmp = v25
                v25 = v24
                v24 = tmp
                pos = 25
                dirty = True
            elif v16 > v17:
                best = 6 * (v16 - v17) - 5
                edge = 1
                if v16 > v24:
                    score = 6 * (v16 - v24) - 5
                    if score > best:
                        edge = 2
                        best = score
                if v17 > v18:
                    score = 6 * (v17 - v18) - 5
                    if score > best:
                        edge = 4
                        best = score
                if v24 > v32:
                    score = 6 * (v24 - v32) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 1:
                    move(South)
                    swap(West)
                    tmp = v17
                    v17 = v16
                    v16 = tmp
                    pos = 17
                    dirty = True
                elif edge == 2:
                    move(West)
                    swap(South)
                    tmp = v24
                    v24 = v16
                    v16 = tmp
                    pos = 24
                    dirty = True
                elif edge == 4:
                    move(South)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 7:
                    move(West)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    if active32:
                        active32 = False
                        elapsed = get_time() - born32 - 0.035
                        if elapsed < 0.208334:
                            due = born32 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 24
                    dirty = True
            elif v16 > v24:
                best = 6 * (v16 - v24) - 5
                edge = 2
                if v17 > v18:
                    score = 6 * (v17 - v18) - 5
                    if score > best:
                        edge = 4
                        best = score
                if v24 > v32:
                    score = 6 * (v24 - v32) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 2:
                    move(West)
                    swap(South)
                    tmp = v24
                    v24 = v16
                    v16 = tmp
                    pos = 24
                    dirty = True
                elif edge == 4:
                    move(South)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 7:
                    move(West)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    if active32:
                        active32 = False
                        elapsed = get_time() - born32 - 0.035
                        if elapsed < 0.208334:
                            due = born32 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 24
                    dirty = True
            elif v17 > v18:
                best = 6 * (v17 - v18) - 5
                edge = 4
                if v24 > v32:
                    score = 6 * (v24 - v32) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 4:
                    move(South)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 7:
                    move(West)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    if active32:
                        active32 = False
                        elapsed = get_time() - born32 - 0.035
                        if elapsed < 0.208334:
                            due = born32 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 24
                    dirty = True
            elif v24 > v32:
                move(West)
                swap(North)
                tmp = v24
                v24 = v32
                v32 = tmp
                if active32:
                    active32 = False
                    elapsed = get_time() - born32 - 0.035
                    if elapsed < 0.208334:
                        due = born32 + 1.002 - 3.8 * elapsed
                        if deadline < due:
                            deadline = due
                pos = 24
                dirty = True
            elif v8 > v16:
                move(West)
                move(South)
                swap(South)
                tmp = v16
                v16 = v8
                v8 = tmp
                pos = 16
                dirty = True
            elif v0 > v8:
                move(West)
                move(South)
                move(South)
                swap(South)
                tmp = v8
                v8 = v0
                v0 = tmp
                pos = 8
                dirty = True
        elif pos == 0:
            if v0 > v8:
                swap(North)
                tmp = v0
                v0 = v8
                v8 = tmp
                pos = 0
                dirty = True
            elif v8 > v16:
                move(North)
                swap(North)
                tmp = v8
                v8 = v16
                v16 = tmp
                pos = 8
                dirty = True
            elif v16 > v17:
                best = 6 * (v16 - v17) - 10
                edge = 1
                if v16 > v24:
                    score = 6 * (v16 - v24) - 10
                    if score > best:
                        edge = 2
                        best = score
                if edge == 1:
                    move(North)
                    move(North)
                    swap(East)
                    tmp = v16
                    v16 = v17
                    v17 = tmp
                    pos = 16
                    dirty = True
                elif edge == 2:
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v16
                    v16 = v24
                    v24 = tmp
                    pos = 16
                    dirty = True
            elif v16 > v24:
                move(North)
                move(North)
                swap(North)
                tmp = v16
                v16 = v24
                v24 = tmp
                pos = 16
                dirty = True
            elif v17 > v18:
                best = 6 * (v17 - v18) - 5
                edge = 4
                if v17 > v25:
                    score = 6 * (v17 - v25) - 5
                    if score > best:
                        edge = 5
                        best = score
                if v24 > v25:
                    score = 6 * (v24 - v25) - 5
                    if score > best:
                        edge = 6
                        best = score
                if v24 > v32:
                    score = 6 * (v24 - v32) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 4:
                    move(East)
                    move(North)
                    move(North)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 5:
                    move(East)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
                elif edge == 6:
                    move(North)
                    move(North)
                    move(North)
                    swap(East)
                    tmp = v24
                    v24 = v25
                    v25 = tmp
                    pos = 24
                    dirty = True
                elif edge == 7:
                    move(North)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    if active32:
                        active32 = False
                        elapsed = get_time() - born32 - 0.035
                        if elapsed < 0.208334:
                            due = born32 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 24
                    dirty = True
            elif v17 > v25:
                best = 6 * (v17 - v25) - 5
                edge = 5
                if v24 > v25:
                    score = 6 * (v24 - v25) - 5
                    if score > best:
                        edge = 6
                        best = score
                if v24 > v32:
                    score = 6 * (v24 - v32) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 5:
                    move(East)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
                elif edge == 6:
                    move(North)
                    move(North)
                    move(North)
                    swap(East)
                    tmp = v24
                    v24 = v25
                    v25 = tmp
                    pos = 24
                    dirty = True
                elif edge == 7:
                    move(North)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    if active32:
                        active32 = False
                        elapsed = get_time() - born32 - 0.035
                        if elapsed < 0.208334:
                            due = born32 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 24
                    dirty = True
            elif v24 > v25:
                best = 6 * (v24 - v25) - 5
                edge = 6
                if v24 > v32:
                    score = 6 * (v24 - v32) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 6:
                    move(North)
                    move(North)
                    move(North)
                    swap(East)
                    tmp = v24
                    v24 = v25
                    v25 = tmp
                    pos = 24
                    dirty = True
                elif edge == 7:
                    move(North)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    if active32:
                        active32 = False
                        elapsed = get_time() - born32 - 0.035
                        if elapsed < 0.208334:
                            due = born32 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 24
                    dirty = True
            elif v24 > v32:
                move(North)
                move(North)
                move(North)
                swap(North)
                tmp = v24
                v24 = v32
                v32 = tmp
                if active32:
                    active32 = False
                    elapsed = get_time() - born32 - 0.035
                    if elapsed < 0.208334:
                        due = born32 + 1.002 - 3.8 * elapsed
                        if deadline < due:
                            deadline = due
                pos = 24
                dirty = True
        elif pos == 8:
            if v0 > v8:
                best = 6 * (v0 - v8) - 15
                edge = 0
                if v8 > v16:
                    score = 6 * (v8 - v16) - 15
                    if score > best:
                        edge = 3
                        best = score
                if edge == 0:
                    swap(South)
                    tmp = v8
                    v8 = v0
                    v0 = tmp
                    pos = 8
                    dirty = True
                elif edge == 3:
                    swap(North)
                    tmp = v8
                    v8 = v16
                    v16 = tmp
                    pos = 8
                    dirty = True
            elif v8 > v16:
                swap(North)
                tmp = v8
                v8 = v16
                v16 = tmp
                pos = 8
                dirty = True
            elif v16 > v17:
                best = 6 * (v16 - v17) - 10
                edge = 1
                if v16 > v24:
                    score = 6 * (v16 - v24) - 10
                    if score > best:
                        edge = 2
                        best = score
                if edge == 1:
                    move(North)
                    swap(East)
                    tmp = v16
                    v16 = v17
                    v17 = tmp
                    pos = 16
                    dirty = True
                elif edge == 2:
                    move(North)
                    swap(North)
                    tmp = v16
                    v16 = v24
                    v24 = tmp
                    pos = 16
                    dirty = True
            elif v16 > v24:
                move(North)
                swap(North)
                tmp = v16
                v16 = v24
                v24 = tmp
                pos = 16
                dirty = True
            elif v17 > v18:
                best = 6 * (v17 - v18) - 5
                edge = 4
                if v17 > v25:
                    score = 6 * (v17 - v25) - 5
                    if score > best:
                        edge = 5
                        best = score
                if v24 > v25:
                    score = 6 * (v24 - v25) - 5
                    if score > best:
                        edge = 6
                        best = score
                if v24 > v32:
                    score = 6 * (v24 - v32) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 4:
                    move(East)
                    move(North)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 5:
                    move(East)
                    move(North)
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
                elif edge == 6:
                    move(North)
                    move(North)
                    swap(East)
                    tmp = v24
                    v24 = v25
                    v25 = tmp
                    pos = 24
                    dirty = True
                elif edge == 7:
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    if active32:
                        active32 = False
                        elapsed = get_time() - born32 - 0.035
                        if elapsed < 0.208334:
                            due = born32 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 24
                    dirty = True
            elif v17 > v25:
                best = 6 * (v17 - v25) - 5
                edge = 5
                if v24 > v25:
                    score = 6 * (v24 - v25) - 5
                    if score > best:
                        edge = 6
                        best = score
                if v24 > v32:
                    score = 6 * (v24 - v32) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 5:
                    move(East)
                    move(North)
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
                elif edge == 6:
                    move(North)
                    move(North)
                    swap(East)
                    tmp = v24
                    v24 = v25
                    v25 = tmp
                    pos = 24
                    dirty = True
                elif edge == 7:
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    if active32:
                        active32 = False
                        elapsed = get_time() - born32 - 0.035
                        if elapsed < 0.208334:
                            due = born32 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 24
                    dirty = True
            elif v24 > v25:
                best = 6 * (v24 - v25) - 5
                edge = 6
                if v24 > v32:
                    score = 6 * (v24 - v32) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 6:
                    move(North)
                    move(North)
                    swap(East)
                    tmp = v24
                    v24 = v25
                    v25 = tmp
                    pos = 24
                    dirty = True
                elif edge == 7:
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    if active32:
                        active32 = False
                        elapsed = get_time() - born32 - 0.035
                        if elapsed < 0.208334:
                            due = born32 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 24
                    dirty = True
            elif v24 > v32:
                move(North)
                move(North)
                swap(North)
                tmp = v24
                v24 = v32
                v32 = tmp
                if active32:
                    active32 = False
                    elapsed = get_time() - born32 - 0.035
                    if elapsed < 0.208334:
                        due = born32 + 1.002 - 3.8 * elapsed
                        if deadline < due:
                            deadline = due
                pos = 24
                dirty = True
        elif pos == 16:
            if v16 > v17:
                best = 6 * (v16 - v17) - 10
                edge = 1
                if v16 > v24:
                    score = 6 * (v16 - v24) - 10
                    if score > best:
                        edge = 2
                        best = score
                if v8 > v16:
                    score = 6 * (v8 - v16) - 10
                    if score > best:
                        edge = 3
                        best = score
                if edge == 1:
                    swap(East)
                    tmp = v16
                    v16 = v17
                    v17 = tmp
                    pos = 16
                    dirty = True
                elif edge == 2:
                    swap(North)
                    tmp = v16
                    v16 = v24
                    v24 = tmp
                    pos = 16
                    dirty = True
                elif edge == 3:
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
            elif v16 > v24:
                best = 6 * (v16 - v24) - 10
                edge = 2
                if v8 > v16:
                    score = 6 * (v8 - v16) - 10
                    if score > best:
                        edge = 3
                        best = score
                if edge == 2:
                    swap(North)
                    tmp = v16
                    v16 = v24
                    v24 = tmp
                    pos = 16
                    dirty = True
                elif edge == 3:
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
            elif v8 > v16:
                swap(South)
                tmp = v16
                v16 = v8
                v8 = tmp
                pos = 16
                dirty = True
            elif v0 > v8:
                best = 6 * (v0 - v8) - 15
                edge = 0
                if v17 > v18:
                    score = 6 * (v17 - v18) - 5
                    if score > best:
                        edge = 4
                        best = score
                if v17 > v25:
                    score = 6 * (v17 - v25) - 5
                    if score > best:
                        edge = 5
                        best = score
                if v24 > v25:
                    score = 6 * (v24 - v25) - 5
                    if score > best:
                        edge = 6
                        best = score
                if v24 > v32:
                    score = 6 * (v24 - v32) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 0:
                    move(South)
                    swap(South)
                    tmp = v8
                    v8 = v0
                    v0 = tmp
                    pos = 8
                    dirty = True
                elif edge == 4:
                    move(East)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 5:
                    move(East)
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
                elif edge == 6:
                    move(North)
                    swap(East)
                    tmp = v24
                    v24 = v25
                    v25 = tmp
                    pos = 24
                    dirty = True
                elif edge == 7:
                    move(North)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    if active32:
                        active32 = False
                        elapsed = get_time() - born32 - 0.035
                        if elapsed < 0.208334:
                            due = born32 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 24
                    dirty = True
            elif v17 > v18:
                best = 6 * (v17 - v18) - 5
                edge = 4
                if v17 > v25:
                    score = 6 * (v17 - v25) - 5
                    if score > best:
                        edge = 5
                        best = score
                if v24 > v25:
                    score = 6 * (v24 - v25) - 5
                    if score > best:
                        edge = 6
                        best = score
                if v24 > v32:
                    score = 6 * (v24 - v32) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 4:
                    move(East)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 5:
                    move(East)
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
                elif edge == 6:
                    move(North)
                    swap(East)
                    tmp = v24
                    v24 = v25
                    v25 = tmp
                    pos = 24
                    dirty = True
                elif edge == 7:
                    move(North)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    if active32:
                        active32 = False
                        elapsed = get_time() - born32 - 0.035
                        if elapsed < 0.208334:
                            due = born32 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 24
                    dirty = True
            elif v17 > v25:
                best = 6 * (v17 - v25) - 5
                edge = 5
                if v24 > v25:
                    score = 6 * (v24 - v25) - 5
                    if score > best:
                        edge = 6
                        best = score
                if v24 > v32:
                    score = 6 * (v24 - v32) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 5:
                    move(East)
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
                elif edge == 6:
                    move(North)
                    swap(East)
                    tmp = v24
                    v24 = v25
                    v25 = tmp
                    pos = 24
                    dirty = True
                elif edge == 7:
                    move(North)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    if active32:
                        active32 = False
                        elapsed = get_time() - born32 - 0.035
                        if elapsed < 0.208334:
                            due = born32 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 24
                    dirty = True
            elif v24 > v25:
                best = 6 * (v24 - v25) - 5
                edge = 6
                if v24 > v32:
                    score = 6 * (v24 - v32) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 6:
                    move(North)
                    swap(East)
                    tmp = v24
                    v24 = v25
                    v25 = tmp
                    pos = 24
                    dirty = True
                elif edge == 7:
                    move(North)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    if active32:
                        active32 = False
                        elapsed = get_time() - born32 - 0.035
                        if elapsed < 0.208334:
                            due = born32 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 24
                    dirty = True
            elif v24 > v32:
                move(North)
                swap(North)
                tmp = v24
                v24 = v32
                v32 = tmp
                if active32:
                    active32 = False
                    elapsed = get_time() - born32 - 0.035
                    if elapsed < 0.208334:
                        due = born32 + 1.002 - 3.8 * elapsed
                        if deadline < due:
                            deadline = due
                pos = 24
                dirty = True
        elif pos == 17:
            if v16 > v17:
                best = 6 * (v16 - v17) - 5
                edge = 1
                if v17 > v18:
                    score = 6 * (v17 - v18) - 5
                    if score > best:
                        edge = 4
                        best = score
                if v17 > v25:
                    score = 6 * (v17 - v25) - 5
                    if score > best:
                        edge = 5
                        best = score
                if edge == 1:
                    swap(West)
                    tmp = v17
                    v17 = v16
                    v16 = tmp
                    pos = 17
                    dirty = True
                elif edge == 4:
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 5:
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
            elif v17 > v18:
                best = 6 * (v17 - v18) - 5
                edge = 4
                if v17 > v25:
                    score = 6 * (v17 - v25) - 5
                    if score > best:
                        edge = 5
                        best = score
                if edge == 4:
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 5:
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
            elif v17 > v25:
                swap(North)
                tmp = v17
                v17 = v25
                v25 = tmp
                pos = 17
                dirty = True
            elif v16 > v24:
                best = 6 * (v16 - v24) - 10
                edge = 2
                if v8 > v16:
                    score = 6 * (v8 - v16) - 10
                    if score > best:
                        edge = 3
                        best = score
                if v24 > v25:
                    score = 6 * (v24 - v25) - 0
                    if score > best:
                        edge = 6
                        best = score
                if edge == 2:
                    move(West)
                    swap(North)
                    tmp = v16
                    v16 = v24
                    v24 = tmp
                    pos = 16
                    dirty = True
                elif edge == 3:
                    move(West)
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
                elif edge == 6:
                    move(North)
                    swap(West)
                    tmp = v25
                    v25 = v24
                    v24 = tmp
                    pos = 25
                    dirty = True
            elif v8 > v16:
                best = 6 * (v8 - v16) - 10
                edge = 3
                if v24 > v25:
                    score = 6 * (v24 - v25) - 0
                    if score > best:
                        edge = 6
                        best = score
                if edge == 3:
                    move(West)
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
                elif edge == 6:
                    move(North)
                    swap(West)
                    tmp = v25
                    v25 = v24
                    v24 = tmp
                    pos = 25
                    dirty = True
            elif v24 > v25:
                move(North)
                swap(West)
                tmp = v25
                v25 = v24
                v24 = tmp
                pos = 25
                dirty = True
            elif v0 > v8:
                best = 6 * (v0 - v8) - 15
                edge = 0
                if v24 > v32:
                    score = 6 * (v24 - v32) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 0:
                    move(West)
                    move(South)
                    swap(South)
                    tmp = v8
                    v8 = v0
                    v0 = tmp
                    pos = 8
                    dirty = True
                elif edge == 7:
                    move(West)
                    move(North)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    if active32:
                        active32 = False
                        elapsed = get_time() - born32 - 0.035
                        if elapsed < 0.208334:
                            due = born32 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 24
                    dirty = True
            elif v24 > v32:
                move(West)
                move(North)
                swap(North)
                tmp = v24
                v24 = v32
                v32 = tmp
                if active32:
                    active32 = False
                    elapsed = get_time() - born32 - 0.035
                    if elapsed < 0.208334:
                        due = born32 + 1.002 - 3.8 * elapsed
                        if deadline < due:
                            deadline = due
                pos = 24
                dirty = True
        elif pos == 24:
            if v16 > v24:
                best = 6 * (v16 - v24) - 5
                edge = 2
                if v24 > v25:
                    score = 6 * (v24 - v25) - 5
                    if score > best:
                        edge = 6
                        best = score
                if v24 > v32:
                    score = 6 * (v24 - v32) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 2:
                    swap(South)
                    tmp = v24
                    v24 = v16
                    v16 = tmp
                    pos = 24
                    dirty = True
                elif edge == 6:
                    swap(East)
                    tmp = v24
                    v24 = v25
                    v25 = tmp
                    pos = 24
                    dirty = True
                elif edge == 7:
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    if active32:
                        active32 = False
                        elapsed = get_time() - born32 - 0.035
                        if elapsed < 0.208334:
                            due = born32 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 24
                    dirty = True
            elif v24 > v25:
                best = 6 * (v24 - v25) - 5
                edge = 6
                if v24 > v32:
                    score = 6 * (v24 - v32) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 6:
                    swap(East)
                    tmp = v24
                    v24 = v25
                    v25 = tmp
                    pos = 24
                    dirty = True
                elif edge == 7:
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    if active32:
                        active32 = False
                        elapsed = get_time() - born32 - 0.035
                        if elapsed < 0.208334:
                            due = born32 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 24
                    dirty = True
            elif v24 > v32:
                swap(North)
                tmp = v24
                v24 = v32
                v32 = tmp
                if active32:
                    active32 = False
                    elapsed = get_time() - born32 - 0.035
                    if elapsed < 0.208334:
                        due = born32 + 1.002 - 3.8 * elapsed
                        if deadline < due:
                            deadline = due
                pos = 24
                dirty = True
            elif v16 > v17:
                best = 6 * (v16 - v17) - 10
                edge = 1
                if v8 > v16:
                    score = 6 * (v8 - v16) - 10
                    if score > best:
                        edge = 3
                        best = score
                if v17 > v25:
                    score = 6 * (v17 - v25) - 0
                    if score > best:
                        edge = 5
                        best = score
                if edge == 1:
                    move(South)
                    swap(East)
                    tmp = v16
                    v16 = v17
                    v17 = tmp
                    pos = 16
                    dirty = True
                elif edge == 3:
                    move(South)
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
                elif edge == 5:
                    move(East)
                    swap(South)
                    tmp = v25
                    v25 = v17
                    v17 = tmp
                    pos = 25
                    dirty = True
            elif v8 > v16:
                best = 6 * (v8 - v16) - 10
                edge = 3
                if v17 > v25:
                    score = 6 * (v17 - v25) - 0
                    if score > best:
                        edge = 5
                        best = score
                if edge == 3:
                    move(South)
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
                elif edge == 5:
                    move(East)
                    swap(South)
                    tmp = v25
                    v25 = v17
                    v17 = tmp
                    pos = 25
                    dirty = True
            elif v17 > v25:
                move(East)
                swap(South)
                tmp = v25
                v25 = v17
                v17 = tmp
                pos = 25
                dirty = True
            elif v0 > v8:
                best = 6 * (v0 - v8) - 15
                edge = 0
                if v17 > v18:
                    score = 6 * (v17 - v18) - 5
                    if score > best:
                        edge = 4
                        best = score
                if edge == 0:
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v8
                    v8 = v0
                    v0 = tmp
                    pos = 8
                    dirty = True
                elif edge == 4:
                    move(East)
                    move(South)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
            elif v17 > v18:
                move(East)
                move(South)
                swap(East)
                tmp = v17
                v17 = v18
                v18 = tmp
                pos = 17
                dirty = True
        elif pos == 18:
            if v17 > v18:
                swap(West)
                tmp = v18
                v18 = v17
                v17 = tmp
                pos = 18
                dirty = True
            elif v16 > v17:
                best = 6 * (v16 - v17) - 5
                edge = 1
                if v17 > v25:
                    score = 6 * (v17 - v25) - 5
                    if score > best:
                        edge = 5
                        best = score
                if edge == 1:
                    move(West)
                    swap(West)
                    tmp = v17
                    v17 = v16
                    v16 = tmp
                    pos = 17
                    dirty = True
                elif edge == 5:
                    move(West)
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
            elif v17 > v25:
                move(West)
                swap(North)
                tmp = v17
                v17 = v25
                v25 = tmp
                pos = 17
                dirty = True
            elif v16 > v24:
                best = 6 * (v16 - v24) - 10
                edge = 2
                if v8 > v16:
                    score = 6 * (v8 - v16) - 10
                    if score > best:
                        edge = 3
                        best = score
                if v24 > v25:
                    score = 6 * (v24 - v25) - 0
                    if score > best:
                        edge = 6
                        best = score
                if edge == 2:
                    move(West)
                    move(West)
                    swap(North)
                    tmp = v16
                    v16 = v24
                    v24 = tmp
                    pos = 16
                    dirty = True
                elif edge == 3:
                    move(West)
                    move(West)
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
                elif edge == 6:
                    move(West)
                    move(North)
                    swap(West)
                    tmp = v25
                    v25 = v24
                    v24 = tmp
                    pos = 25
                    dirty = True
            elif v8 > v16:
                best = 6 * (v8 - v16) - 10
                edge = 3
                if v24 > v25:
                    score = 6 * (v24 - v25) - 0
                    if score > best:
                        edge = 6
                        best = score
                if edge == 3:
                    move(West)
                    move(West)
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
                elif edge == 6:
                    move(West)
                    move(North)
                    swap(West)
                    tmp = v25
                    v25 = v24
                    v24 = tmp
                    pos = 25
                    dirty = True
            elif v24 > v25:
                move(West)
                move(North)
                swap(West)
                tmp = v25
                v25 = v24
                v24 = tmp
                pos = 25
                dirty = True
            elif v0 > v8:
                best = 6 * (v0 - v8) - 15
                edge = 0
                if v24 > v32:
                    score = 6 * (v24 - v32) - 5
                    if score > best:
                        edge = 7
                        best = score
                if edge == 0:
                    move(West)
                    move(West)
                    move(South)
                    swap(South)
                    tmp = v8
                    v8 = v0
                    v0 = tmp
                    pos = 8
                    dirty = True
                elif edge == 7:
                    move(West)
                    move(West)
                    move(North)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    if active32:
                        active32 = False
                        elapsed = get_time() - born32 - 0.035
                        if elapsed < 0.208334:
                            due = born32 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 24
                    dirty = True
            elif v24 > v32:
                move(West)
                move(West)
                move(North)
                swap(North)
                tmp = v24
                v24 = v32
                v32 = tmp
                if active32:
                    active32 = False
                    elapsed = get_time() - born32 - 0.035
                    if elapsed < 0.208334:
                        due = born32 + 1.002 - 3.8 * elapsed
                        if deadline < due:
                            deadline = due
                pos = 24
                dirty = True
        elif pos == 32:
            if v24 > v32:
                swap(South)
                tmp = v32
                v32 = v24
                v24 = tmp
                if active32:
                    active32 = False
                    elapsed = get_time() - born32 - 0.035
                    if elapsed < 0.208334:
                        due = born32 + 1.002 - 3.8 * elapsed
                        if deadline < due:
                            deadline = due
                pos = 32
                dirty = True
            elif v16 > v24:
                best = 6 * (v16 - v24) - 5
                edge = 2
                if v24 > v25:
                    score = 6 * (v24 - v25) - 5
                    if score > best:
                        edge = 6
                        best = score
                if edge == 2:
                    move(South)
                    swap(South)
                    tmp = v24
                    v24 = v16
                    v16 = tmp
                    pos = 24
                    dirty = True
                elif edge == 6:
                    move(South)
                    swap(East)
                    tmp = v24
                    v24 = v25
                    v25 = tmp
                    pos = 24
                    dirty = True
            elif v24 > v25:
                move(South)
                swap(East)
                tmp = v24
                v24 = v25
                v25 = tmp
                pos = 24
                dirty = True
            elif v16 > v17:
                best = 6 * (v16 - v17) - 10
                edge = 1
                if v8 > v16:
                    score = 6 * (v8 - v16) - 10
                    if score > best:
                        edge = 3
                        best = score
                if v17 > v25:
                    score = 6 * (v17 - v25) - 0
                    if score > best:
                        edge = 5
                        best = score
                if edge == 1:
                    move(South)
                    move(South)
                    swap(East)
                    tmp = v16
                    v16 = v17
                    v17 = tmp
                    pos = 16
                    dirty = True
                elif edge == 3:
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
                elif edge == 5:
                    move(East)
                    move(South)
                    swap(South)
                    tmp = v25
                    v25 = v17
                    v17 = tmp
                    pos = 25
                    dirty = True
            elif v8 > v16:
                best = 6 * (v8 - v16) - 10
                edge = 3
                if v17 > v25:
                    score = 6 * (v17 - v25) - 0
                    if score > best:
                        edge = 5
                        best = score
                if edge == 3:
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
                elif edge == 5:
                    move(East)
                    move(South)
                    swap(South)
                    tmp = v25
                    v25 = v17
                    v17 = tmp
                    pos = 25
                    dirty = True
            elif v17 > v25:
                move(East)
                move(South)
                swap(South)
                tmp = v25
                v25 = v17
                v17 = tmp
                pos = 25
                dirty = True
            elif v0 > v8:
                best = 6 * (v0 - v8) - 15
                edge = 0
                if v17 > v18:
                    score = 6 * (v17 - v18) - 5
                    if score > best:
                        edge = 4
                        best = score
                if edge == 0:
                    move(South)
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v8
                    v8 = v0
                    v0 = tmp
                    pos = 8
                    dirty = True
                elif edge == 4:
                    move(East)
                    move(South)
                    move(South)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
            elif v17 > v18:
                move(East)
                move(South)
                move(South)
                swap(East)
                tmp = v17
                v17 = v18
                v18 = tmp
                pos = 17
                dirty = True
    while get_time() < deadline:
        q = 0
    harvest()
    if pos == 25:
        if pos == 0:
            move(East)
            move(North)
            move(North)
            move(North)
        elif pos == 8:
            move(East)
            move(North)
            move(North)
        elif pos == 16:
            move(East)
            move(North)
        elif pos == 17:
            move(North)
        elif pos == 24:
            move(East)
        elif pos == 18:
            move(West)
            move(North)
        elif pos == 32:
            move(East)
            move(South)
        plant(Entities.Cactus)
        v25 = measure()
        move(West)
        plant(Entities.Cactus)
        v24 = measure()
        if v24 > v25:
            swap(East)
            tmp = v24
            v24 = v25
            v25 = tmp
        move(North)
        plant(Entities.Cactus)
        v32 = measure()
        if v24 > v32:
            swap(South)
            tmp = v32
            v32 = v24
            v24 = tmp
        move(West)
        plant(Entities.Cactus)
        v39 = measure()
        move(South)
        plant(Entities.Cactus)
        v31 = measure()
        if v31 > v39:
            swap(North)
            tmp = v31
            v31 = v39
            v39 = tmp
        move(South)
        plant(Entities.Cactus)
        v23 = measure()
        if v23 > v31:
            swap(North)
            tmp = v23
            v23 = v31
            v31 = tmp
        move(East)
        plant(Entities.Cactus)
        v16 = measure()
        if v16 > v24:
            swap(North)
            tmp = v16
            v16 = v24
            v24 = tmp
        move(East)
    else:
        if pos == 25:
            move(West)
            move(South)
        elif pos == 0:
            move(North)
            move(North)
        elif pos == 8:
            move(North)
        elif pos == 17:
            move(West)
        elif pos == 24:
            move(South)
        elif pos == 18:
            move(West)
            move(West)
        elif pos == 32:
            move(South)
            move(South)
        plant(Entities.Cactus)
        v16 = measure()
        move(West)
        plant(Entities.Cactus)
        v23 = measure()
        move(North)
        plant(Entities.Cactus)
        v31 = measure()
        if v23 > v31:
            swap(South)
            tmp = v31
            v31 = v23
            v23 = tmp
        move(North)
        plant(Entities.Cactus)
        v39 = measure()
        if v31 > v39:
            swap(South)
            tmp = v39
            v39 = v31
            v31 = tmp
        move(East)
        plant(Entities.Cactus)
        v32 = measure()
        move(South)
        plant(Entities.Cactus)
        v24 = measure()
        again = True
        while again:
            best = 0
            edge = -1
            score = v16 - v24
            if score > best:
                best = score
                edge = 16
            score = v24 - v32
            if score > best:
                best = score
                edge = 32
            if edge == 16:
                swap(South)
                tmp = v24
                v24 = v16
                v16 = tmp
            elif edge == 32:
                swap(North)
                tmp = v24
                v24 = v32
                v32 = tmp
            else:
                again = False
        move(East)
        plant(Entities.Cactus)
        v25 = measure()
        if v24 > v25:
            swap(West)
            tmp = v25
            v25 = v24
            v24 = tmp
        move(South)
    plant(Entities.Cactus)
    v17 = measure()
    again = True
    while again:
        best = 0
        edge = -1
        score = v16 - v17
        if score > best:
            best = score
            edge = 16
        score = v17 - v25
        if score > best:
            best = score
            edge = 25
        if edge == 16:
            swap(West)
            tmp = v17
            v17 = v16
            v16 = tmp
        elif edge == 25:
            swap(North)
            tmp = v17
            v17 = v25
            v25 = tmp
        else:
            again = False
    move(East)
    plant(Entities.Cactus)
    v18 = measure()
    if v17 > v18:
        swap(West)
        tmp = v18
        v18 = v17
        v17 = tmp
    move(South)
    plant(Entities.Cactus)
    v10 = measure()
    if v10 > v18:
        swap(North)
        tmp = v10
        v10 = v18
        v18 = tmp
    move(East)
    plant(Entities.Cactus)
    v11 = measure()
    if v10 > v11:
        swap(West)
        tmp = v11
        v11 = v10
        v10 = tmp
    move(South)
    plant(Entities.Cactus)
    v3 = measure()
    if v3 > v11:
        swap(North)
        tmp = v3
        v3 = v11
        v11 = tmp
    move(South)
    plant(Entities.Cactus)
    v59 = measure()
    move(South)
    plant(Entities.Cactus)
    v51 = measure()
    if v51 > v59:
        swap(North)
        tmp = v51
        v51 = v59
        v59 = tmp
    move(East)
    plant(Entities.Cactus)
    v52 = measure()
    if v51 > v52:
        swap(West)
        tmp = v52
        v52 = v51
        v51 = tmp
    move(South)
    plant(Entities.Cactus)
    v44 = measure()
    if v44 > v52:
        swap(North)
        tmp = v44
        v44 = v52
        v52 = tmp
    move(East)
    plant(Entities.Cactus)
    v45 = measure()
    if v44 > v45:
        swap(West)
        tmp = v45
        v45 = v44
        v44 = tmp
    move(South)
    plant(Entities.Cactus)
    v37 = measure()
    if v37 > v45:
        swap(North)
        tmp = v37
        v37 = v45
        v45 = tmp
    move(East)
    plant(Entities.Cactus)
    v38 = measure()
    again = True
    while again:
        best = 0
        edge = -1
        score = v37 - v38
        if score > best:
            best = score
            edge = 37
        score = v38 - v39
        if score > best:
            best = score
            edge = 39
        if edge == 37:
            swap(West)
            tmp = v38
            v38 = v37
            v37 = tmp
        elif edge == 39:
            swap(East)
            tmp = v38
            v38 = v39
            v39 = tmp
        else:
            again = False
    pos = 38
    dirty = True
    while dirty:
        dirty = False
        if pos == 38:
            if v38 > v39:
                swap(East)
                tmp = v38
                v38 = v39
                v39 = tmp
                pos = 38
                dirty = True
            elif v31 > v39:
                move(East)
                swap(South)
                tmp = v39
                v39 = v31
                v31 = tmp
                pos = 39
                dirty = True
        elif pos == 31:
            if v31 > v39:
                swap(North)
                tmp = v31
                v31 = v39
                v39 = tmp
                pos = 31
                dirty = True
            elif v38 > v39:
                move(North)
                swap(West)
                tmp = v39
                v39 = v38
                v38 = tmp
                pos = 39
                dirty = True
        elif pos == 39:
            if v31 > v39:
                best = 6 * (v31 - v39) - 5
                edge = 0
                if v38 > v39:
                    score = 6 * (v38 - v39) - 5
                    if score > best:
                        edge = 1
                        best = score
                if edge == 0:
                    swap(South)
                    tmp = v39
                    v39 = v31
                    v31 = tmp
                    pos = 39
                    dirty = True
                elif edge == 1:
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
            elif v38 > v39:
                swap(West)
                tmp = v39
                v39 = v38
                v38 = tmp
                pos = 39
                dirty = True
    if pos == 38:
        move(East)
        move(North)
    elif pos == 31:
        move(North)
        move(North)
    elif pos == 39:
        move(North)
    plant(Entities.Cactus)
    v47 = measure()
    if v39 > v47:
        swap(South)
        tmp = v47
        v47 = v39
        v39 = tmp
    move(North)
    plant(Entities.Cactus)
    v55 = measure()
    if v47 > v55:
        swap(South)
        tmp = v55
        v55 = v47
        v47 = tmp
    move(West)
    plant(Entities.Cactus)
    v54 = measure()
    if v54 > v55:
        swap(East)
        tmp = v54
        v54 = v55
        v55 = tmp
    move(North)
    plant(Entities.Cactus)
    v62 = measure()
    if v54 > v62:
        swap(South)
        tmp = v62
        v62 = v54
        v54 = tmp
    move(West)
    plant(Entities.Cactus)
    v61 = measure()
    if v61 > v62:
        swap(East)
        tmp = v61
        v61 = v62
        v62 = tmp
    move(North)
    plant(Entities.Cactus)
    v5 = measure()
    move(East)
    plant(Entities.Cactus)
    v6 = measure()
    if v5 > v6:
        swap(West)
        tmp = v6
        v6 = v5
        v5 = tmp
    move(North)
    plant(Entities.Cactus)
    v14 = measure()
    if v6 > v14:
        swap(South)
        tmp = v14
        v14 = v6
        v6 = tmp
    move(West)
    plant(Entities.Cactus)
    v13 = measure()
    again = True
    while again:
        best = 0
        edge = -1
        score = v13 - v14
        if score > best:
            best = score
            edge = 14
        score = v5 - v13
        if score > best:
            best = score
            edge = 5
        if edge == 14:
            swap(East)
            tmp = v13
            v13 = v14
            v14 = tmp
        elif edge == 5:
            swap(South)
            tmp = v13
            v13 = v5
            v5 = tmp
        else:
            again = False
    move(North)
    plant(Entities.Cactus)
    v21 = measure()
    if v13 > v21:
        swap(South)
        tmp = v21
        v21 = v13
        v13 = tmp
    move(West)
    plant(Entities.Cactus)
    v20 = measure()
    if v20 > v21:
        swap(East)
        tmp = v20
        v20 = v21
        v21 = tmp
    move(North)
    plant(Entities.Cactus)
    v28 = measure()
    if v20 > v28:
        swap(South)
        tmp = v28
        v28 = v20
        v20 = tmp
    move(West)
    plant(Entities.Cactus)
    v27 = measure()
    if v27 > v28:
        swap(East)
        tmp = v27
        v27 = v28
        v28 = tmp
    move(North)
    plant(Entities.Cactus)
    v35 = measure()
    if v27 > v35:
        swap(South)
        tmp = v35
        v35 = v27
        v27 = tmp
    move(West)
    plant(Entities.Cactus)
    v34 = measure()
    if v34 > v35:
        swap(East)
        tmp = v34
        v34 = v35
        v35 = tmp
    move(North)
    plant(Entities.Cactus)
    v42 = measure()
    if v34 > v42:
        swap(South)
        tmp = v42
        v42 = v34
        v34 = tmp
    move(West)
    plant(Entities.Cactus)
    v41 = measure()
    if v41 > v42:
        swap(East)
        tmp = v41
        v41 = v42
        v42 = tmp
    move(North)
    plant(Entities.Cactus)
    v49 = measure()
    if v41 > v49:
        swap(South)
        tmp = v49
        v49 = v41
        v41 = tmp
    move(West)
    plant(Entities.Cactus)
    v48 = measure()
    if v48 > v49:
        swap(East)
        tmp = v48
        v48 = v49
        v49 = tmp
    move(North)
    plant(Entities.Cactus)
    v56 = measure()
    if v48 > v56:
        swap(South)
        tmp = v56
        v56 = v48
        v48 = tmp
    move(East)
    plant(Entities.Cactus)
    v57 = measure()
    if v56 >= v49:
        if v56 > v57:
            swap(West)
            tmp = v57
            v57 = v56
            v56 = tmp
    else:
        if v49 > v57:
            swap(South)
            tmp = v57
            v57 = v49
            v49 = tmp
    move(East)
    plant(Entities.Cactus)
    v58 = measure()
    again = True
    while again:
        best = 0
        edge = -1
        score = v57 - v58
        if score > best:
            best = score
            edge = 57
        score = v58 - v59
        if score > best:
            best = score
            edge = 59
        if edge == 57:
            swap(West)
            tmp = v58
            v58 = v57
            v57 = tmp
        elif edge == 59:
            swap(East)
            tmp = v58
            v58 = v59
            v59 = tmp
        else:
            again = False
    pos = 58
    dirty = True
    while dirty:
        dirty = False
        if pos == 58:
            if v57 > v58:
                best = 6 * (v57 - v58) - 10
                edge = 5
                if v58 > v59:
                    score = 6 * (v58 - v59) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 5:
                    swap(West)
                    tmp = v58
                    v58 = v57
                    v57 = tmp
                    pos = 58
                    dirty = True
                elif edge == 6:
                    swap(East)
                    tmp = v58
                    v58 = v59
                    v59 = tmp
                    pos = 58
                    dirty = True
            elif v58 > v59:
                swap(East)
                tmp = v58
                v58 = v59
                v59 = tmp
                pos = 58
                dirty = True
            elif v49 > v57:
                best = 6 * (v49 - v57) - 5
                edge = 1
                if v56 > v57:
                    score = 6 * (v56 - v57) - 5
                    if score > best:
                        edge = 4
                        best = score
                if edge == 1:
                    move(West)
                    swap(South)
                    tmp = v57
                    v57 = v49
                    v49 = tmp
                    pos = 57
                    dirty = True
                elif edge == 4:
                    move(West)
                    swap(West)
                    tmp = v57
                    v57 = v56
                    v56 = tmp
                    pos = 57
                    dirty = True
            elif v56 > v57:
                move(West)
                swap(West)
                tmp = v57
                v57 = v56
                v56 = tmp
                pos = 57
                dirty = True
            elif v41 > v49:
                best = 6 * (v41 - v49) - 10
                edge = 0
                if v48 > v49:
                    score = 6 * (v48 - v49) - 10
                    if score > best:
                        edge = 2
                        best = score
                if v48 > v56:
                    score = 6 * (v48 - v56) - 10
                    if score > best:
                        edge = 3
                        best = score
                if edge == 0:
                    move(West)
                    move(South)
                    swap(South)
                    tmp = v49
                    v49 = v41
                    v41 = tmp
                    pos = 49
                    dirty = True
                elif edge == 2:
                    move(West)
                    move(South)
                    swap(West)
                    tmp = v49
                    v49 = v48
                    v48 = tmp
                    pos = 49
                    dirty = True
                elif edge == 3:
                    move(West)
                    move(West)
                    swap(South)
                    tmp = v56
                    v56 = v48
                    v48 = tmp
                    pos = 56
                    dirty = True
            elif v48 > v49:
                best = 6 * (v48 - v49) - 10
                edge = 2
                if v48 > v56:
                    score = 6 * (v48 - v56) - 10
                    if score > best:
                        edge = 3
                        best = score
                if edge == 2:
                    move(West)
                    move(South)
                    swap(West)
                    tmp = v49
                    v49 = v48
                    v48 = tmp
                    pos = 49
                    dirty = True
                elif edge == 3:
                    move(West)
                    move(West)
                    swap(South)
                    tmp = v56
                    v56 = v48
                    v48 = tmp
                    pos = 56
                    dirty = True
            elif v48 > v56:
                move(West)
                move(West)
                swap(South)
                tmp = v56
                v56 = v48
                v48 = tmp
                pos = 56
                dirty = True
        elif pos == 41:
            if v41 > v49:
                swap(North)
                tmp = v41
                v41 = v49
                v49 = tmp
                pos = 41
                dirty = True
            elif v49 > v57:
                best = 6 * (v49 - v57) - 10
                edge = 1
                if v48 > v49:
                    score = 6 * (v48 - v49) - 10
                    if score > best:
                        edge = 2
                        best = score
                if edge == 1:
                    move(North)
                    swap(North)
                    tmp = v49
                    v49 = v57
                    v57 = tmp
                    pos = 49
                    dirty = True
                elif edge == 2:
                    move(North)
                    swap(West)
                    tmp = v49
                    v49 = v48
                    v48 = tmp
                    pos = 49
                    dirty = True
            elif v48 > v49:
                move(North)
                swap(West)
                tmp = v49
                v49 = v48
                v48 = tmp
                pos = 49
                dirty = True
            elif v48 > v56:
                best = 6 * (v48 - v56) - 15
                edge = 3
                if v56 > v57:
                    score = 6 * (v56 - v57) - 5
                    if score > best:
                        edge = 4
                        best = score
                if v57 > v58:
                    score = 6 * (v57 - v58) - 5
                    if score > best:
                        edge = 5
                        best = score
                if edge == 3:
                    move(West)
                    move(North)
                    swap(North)
                    tmp = v48
                    v48 = v56
                    v56 = tmp
                    pos = 48
                    dirty = True
                elif edge == 4:
                    move(North)
                    move(North)
                    swap(West)
                    tmp = v57
                    v57 = v56
                    v56 = tmp
                    pos = 57
                    dirty = True
                elif edge == 5:
                    move(North)
                    move(North)
                    swap(East)
                    tmp = v57
                    v57 = v58
                    v58 = tmp
                    pos = 57
                    dirty = True
            elif v56 > v57:
                best = 6 * (v56 - v57) - 5
                edge = 4
                if v57 > v58:
                    score = 6 * (v57 - v58) - 5
                    if score > best:
                        edge = 5
                        best = score
                if edge == 4:
                    move(North)
                    move(North)
                    swap(West)
                    tmp = v57
                    v57 = v56
                    v56 = tmp
                    pos = 57
                    dirty = True
                elif edge == 5:
                    move(North)
                    move(North)
                    swap(East)
                    tmp = v57
                    v57 = v58
                    v58 = tmp
                    pos = 57
                    dirty = True
            elif v57 > v58:
                move(North)
                move(North)
                swap(East)
                tmp = v57
                v57 = v58
                v58 = tmp
                pos = 57
                dirty = True
            elif v58 > v59:
                move(East)
                move(North)
                move(North)
                swap(East)
                tmp = v58
                v58 = v59
                v59 = tmp
                pos = 58
                dirty = True
        elif pos == 49:
            if v41 > v49:
                best = 6 * (v41 - v49) - 10
                edge = 0
                if v49 > v57:
                    score = 6 * (v49 - v57) - 10
                    if score > best:
                        edge = 1
                        best = score
                if v48 > v49:
                    score = 6 * (v48 - v49) - 10
                    if score > best:
                        edge = 2
                        best = score
                if edge == 0:
                    swap(South)
                    tmp = v49
                    v49 = v41
                    v41 = tmp
                    pos = 49
                    dirty = True
                elif edge == 1:
                    swap(North)
                    tmp = v49
                    v49 = v57
                    v57 = tmp
                    pos = 49
                    dirty = True
                elif edge == 2:
                    swap(West)
                    tmp = v49
                    v49 = v48
                    v48 = tmp
                    pos = 49
                    dirty = True
            elif v49 > v57:
                best = 6 * (v49 - v57) - 10
                edge = 1
                if v48 > v49:
                    score = 6 * (v48 - v49) - 10
                    if score > best:
                        edge = 2
                        best = score
                if edge == 1:
                    swap(North)
                    tmp = v49
                    v49 = v57
                    v57 = tmp
                    pos = 49
                    dirty = True
                elif edge == 2:
                    swap(West)
                    tmp = v49
                    v49 = v48
                    v48 = tmp
                    pos = 49
                    dirty = True
            elif v48 > v49:
                swap(West)
                tmp = v49
                v49 = v48
                v48 = tmp
                pos = 49
                dirty = True
            elif v48 > v56:
                best = 6 * (v48 - v56) - 15
                edge = 3
                if v56 > v57:
                    score = 6 * (v56 - v57) - 5
                    if score > best:
                        edge = 4
                        best = score
                if v57 > v58:
                    score = 6 * (v57 - v58) - 5
                    if score > best:
                        edge = 5
                        best = score
                if edge == 3:
                    move(West)
                    swap(North)
                    tmp = v48
                    v48 = v56
                    v56 = tmp
                    pos = 48
                    dirty = True
                elif edge == 4:
                    move(North)
                    swap(West)
                    tmp = v57
                    v57 = v56
                    v56 = tmp
                    pos = 57
                    dirty = True
                elif edge == 5:
                    move(North)
                    swap(East)
                    tmp = v57
                    v57 = v58
                    v58 = tmp
                    pos = 57
                    dirty = True
            elif v56 > v57:
                best = 6 * (v56 - v57) - 5
                edge = 4
                if v57 > v58:
                    score = 6 * (v57 - v58) - 5
                    if score > best:
                        edge = 5
                        best = score
                if edge == 4:
                    move(North)
                    swap(West)
                    tmp = v57
                    v57 = v56
                    v56 = tmp
                    pos = 57
                    dirty = True
                elif edge == 5:
                    move(North)
                    swap(East)
                    tmp = v57
                    v57 = v58
                    v58 = tmp
                    pos = 57
                    dirty = True
            elif v57 > v58:
                move(North)
                swap(East)
                tmp = v57
                v57 = v58
                v58 = tmp
                pos = 57
                dirty = True
            elif v58 > v59:
                move(East)
                move(North)
                swap(East)
                tmp = v58
                v58 = v59
                v59 = tmp
                pos = 58
                dirty = True
        elif pos == 57:
            if v49 > v57:
                best = 6 * (v49 - v57) - 5
                edge = 1
                if v56 > v57:
                    score = 6 * (v56 - v57) - 5
                    if score > best:
                        edge = 4
                        best = score
                if v57 > v58:
                    score = 6 * (v57 - v58) - 5
                    if score > best:
                        edge = 5
                        best = score
                if edge == 1:
                    swap(South)
                    tmp = v57
                    v57 = v49
                    v49 = tmp
                    pos = 57
                    dirty = True
                elif edge == 4:
                    swap(West)
                    tmp = v57
                    v57 = v56
                    v56 = tmp
                    pos = 57
                    dirty = True
                elif edge == 5:
                    swap(East)
                    tmp = v57
                    v57 = v58
                    v58 = tmp
                    pos = 57
                    dirty = True
            elif v56 > v57:
                best = 6 * (v56 - v57) - 5
                edge = 4
                if v57 > v58:
                    score = 6 * (v57 - v58) - 5
                    if score > best:
                        edge = 5
                        best = score
                if edge == 4:
                    swap(West)
                    tmp = v57
                    v57 = v56
                    v56 = tmp
                    pos = 57
                    dirty = True
                elif edge == 5:
                    swap(East)
                    tmp = v57
                    v57 = v58
                    v58 = tmp
                    pos = 57
                    dirty = True
            elif v57 > v58:
                swap(East)
                tmp = v57
                v57 = v58
                v58 = tmp
                pos = 57
                dirty = True
            elif v41 > v49:
                best = 6 * (v41 - v49) - 10
                edge = 0
                if v48 > v49:
                    score = 6 * (v48 - v49) - 10
                    if score > best:
                        edge = 2
                        best = score
                if v48 > v56:
                    score = 6 * (v48 - v56) - 10
                    if score > best:
                        edge = 3
                        best = score
                if v58 > v59:
                    score = 6 * (v58 - v59) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 0:
                    move(South)
                    swap(South)
                    tmp = v49
                    v49 = v41
                    v41 = tmp
                    pos = 49
                    dirty = True
                elif edge == 2:
                    move(South)
                    swap(West)
                    tmp = v49
                    v49 = v48
                    v48 = tmp
                    pos = 49
                    dirty = True
                elif edge == 3:
                    move(West)
                    swap(South)
                    tmp = v56
                    v56 = v48
                    v48 = tmp
                    pos = 56
                    dirty = True
                elif edge == 6:
                    move(East)
                    swap(East)
                    tmp = v58
                    v58 = v59
                    v59 = tmp
                    pos = 58
                    dirty = True
            elif v48 > v49:
                best = 6 * (v48 - v49) - 10
                edge = 2
                if v48 > v56:
                    score = 6 * (v48 - v56) - 10
                    if score > best:
                        edge = 3
                        best = score
                if v58 > v59:
                    score = 6 * (v58 - v59) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 2:
                    move(South)
                    swap(West)
                    tmp = v49
                    v49 = v48
                    v48 = tmp
                    pos = 49
                    dirty = True
                elif edge == 3:
                    move(West)
                    swap(South)
                    tmp = v56
                    v56 = v48
                    v48 = tmp
                    pos = 56
                    dirty = True
                elif edge == 6:
                    move(East)
                    swap(East)
                    tmp = v58
                    v58 = v59
                    v59 = tmp
                    pos = 58
                    dirty = True
            elif v48 > v56:
                best = 6 * (v48 - v56) - 10
                edge = 3
                if v58 > v59:
                    score = 6 * (v58 - v59) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 3:
                    move(West)
                    swap(South)
                    tmp = v56
                    v56 = v48
                    v48 = tmp
                    pos = 56
                    dirty = True
                elif edge == 6:
                    move(East)
                    swap(East)
                    tmp = v58
                    v58 = v59
                    v59 = tmp
                    pos = 58
                    dirty = True
            elif v58 > v59:
                move(East)
                swap(East)
                tmp = v58
                v58 = v59
                v59 = tmp
                pos = 58
                dirty = True
        elif pos == 48:
            if v48 > v49:
                best = 6 * (v48 - v49) - 15
                edge = 2
                if v48 > v56:
                    score = 6 * (v48 - v56) - 15
                    if score > best:
                        edge = 3
                        best = score
                if edge == 2:
                    swap(East)
                    tmp = v48
                    v48 = v49
                    v49 = tmp
                    pos = 48
                    dirty = True
                elif edge == 3:
                    swap(North)
                    tmp = v48
                    v48 = v56
                    v56 = tmp
                    pos = 48
                    dirty = True
            elif v48 > v56:
                swap(North)
                tmp = v48
                v48 = v56
                v56 = tmp
                pos = 48
                dirty = True
            elif v41 > v49:
                best = 6 * (v41 - v49) - 10
                edge = 0
                if v49 > v57:
                    score = 6 * (v49 - v57) - 10
                    if score > best:
                        edge = 1
                        best = score
                if v56 > v57:
                    score = 6 * (v56 - v57) - 10
                    if score > best:
                        edge = 4
                        best = score
                if edge == 0:
                    move(East)
                    swap(South)
                    tmp = v49
                    v49 = v41
                    v41 = tmp
                    pos = 49
                    dirty = True
                elif edge == 1:
                    move(East)
                    swap(North)
                    tmp = v49
                    v49 = v57
                    v57 = tmp
                    pos = 49
                    dirty = True
                elif edge == 4:
                    move(North)
                    swap(East)
                    tmp = v56
                    v56 = v57
                    v57 = tmp
                    pos = 56
                    dirty = True
            elif v49 > v57:
                best = 6 * (v49 - v57) - 10
                edge = 1
                if v56 > v57:
                    score = 6 * (v56 - v57) - 10
                    if score > best:
                        edge = 4
                        best = score
                if edge == 1:
                    move(East)
                    swap(North)
                    tmp = v49
                    v49 = v57
                    v57 = tmp
                    pos = 49
                    dirty = True
                elif edge == 4:
                    move(North)
                    swap(East)
                    tmp = v56
                    v56 = v57
                    v57 = tmp
                    pos = 56
                    dirty = True
            elif v56 > v57:
                move(North)
                swap(East)
                tmp = v56
                v56 = v57
                v57 = tmp
                pos = 56
                dirty = True
            elif v57 > v58:
                move(East)
                move(North)
                swap(East)
                tmp = v57
                v57 = v58
                v58 = tmp
                pos = 57
                dirty = True
            elif v58 > v59:
                move(East)
                move(East)
                move(North)
                swap(East)
                tmp = v58
                v58 = v59
                v59 = tmp
                pos = 58
                dirty = True
        elif pos == 56:
            if v48 > v56:
                best = 6 * (v48 - v56) - 10
                edge = 3
                if v56 > v57:
                    score = 6 * (v56 - v57) - 10
                    if score > best:
                        edge = 4
                        best = score
                if edge == 3:
                    swap(South)
                    tmp = v56
                    v56 = v48
                    v48 = tmp
                    pos = 56
                    dirty = True
                elif edge == 4:
                    swap(East)
                    tmp = v56
                    v56 = v57
                    v57 = tmp
                    pos = 56
                    dirty = True
            elif v56 > v57:
                swap(East)
                tmp = v56
                v56 = v57
                v57 = tmp
                pos = 56
                dirty = True
            elif v49 > v57:
                best = 6 * (v49 - v57) - 5
                edge = 1
                if v48 > v49:
                    score = 6 * (v48 - v49) - 15
                    if score > best:
                        edge = 2
                        best = score
                if v57 > v58:
                    score = 6 * (v57 - v58) - 5
                    if score > best:
                        edge = 5
                        best = score
                if edge == 1:
                    move(East)
                    swap(South)
                    tmp = v57
                    v57 = v49
                    v49 = tmp
                    pos = 57
                    dirty = True
                elif edge == 2:
                    move(South)
                    swap(East)
                    tmp = v48
                    v48 = v49
                    v49 = tmp
                    pos = 48
                    dirty = True
                elif edge == 5:
                    move(East)
                    swap(East)
                    tmp = v57
                    v57 = v58
                    v58 = tmp
                    pos = 57
                    dirty = True
            elif v48 > v49:
                best = 6 * (v48 - v49) - 15
                edge = 2
                if v57 > v58:
                    score = 6 * (v57 - v58) - 5
                    if score > best:
                        edge = 5
                        best = score
                if edge == 2:
                    move(South)
                    swap(East)
                    tmp = v48
                    v48 = v49
                    v49 = tmp
                    pos = 48
                    dirty = True
                elif edge == 5:
                    move(East)
                    swap(East)
                    tmp = v57
                    v57 = v58
                    v58 = tmp
                    pos = 57
                    dirty = True
            elif v57 > v58:
                move(East)
                swap(East)
                tmp = v57
                v57 = v58
                v58 = tmp
                pos = 57
                dirty = True
            elif v41 > v49:
                best = 6 * (v41 - v49) - 10
                edge = 0
                if v58 > v59:
                    score = 6 * (v58 - v59) - 10
                    if score > best:
                        edge = 6
                        best = score
                if edge == 0:
                    move(East)
                    move(South)
                    swap(South)
                    tmp = v49
                    v49 = v41
                    v41 = tmp
                    pos = 49
                    dirty = True
                elif edge == 6:
                    move(East)
                    move(East)
                    swap(East)
                    tmp = v58
                    v58 = v59
                    v59 = tmp
                    pos = 58
                    dirty = True
            elif v58 > v59:
                move(East)
                move(East)
                swap(East)
                tmp = v58
                v58 = v59
                v59 = tmp
                pos = 58
                dirty = True
        elif pos == 59:
            if v58 > v59:
                swap(West)
                tmp = v59
                v59 = v58
                v58 = tmp
                pos = 59
                dirty = True
            elif v57 > v58:
                move(West)
                swap(West)
                tmp = v58
                v58 = v57
                v57 = tmp
                pos = 58
                dirty = True
            elif v49 > v57:
                best = 6 * (v49 - v57) - 5
                edge = 1
                if v56 > v57:
                    score = 6 * (v56 - v57) - 5
                    if score > best:
                        edge = 4
                        best = score
                if edge == 1:
                    move(West)
                    move(West)
                    swap(South)
                    tmp = v57
                    v57 = v49
                    v49 = tmp
                    pos = 57
                    dirty = True
                elif edge == 4:
                    move(West)
                    move(West)
                    swap(West)
                    tmp = v57
                    v57 = v56
                    v56 = tmp
                    pos = 57
                    dirty = True
            elif v56 > v57:
                move(West)
                move(West)
                swap(West)
                tmp = v57
                v57 = v56
                v56 = tmp
                pos = 57
                dirty = True
            elif v41 > v49:
                best = 6 * (v41 - v49) - 10
                edge = 0
                if v48 > v49:
                    score = 6 * (v48 - v49) - 10
                    if score > best:
                        edge = 2
                        best = score
                if v48 > v56:
                    score = 6 * (v48 - v56) - 10
                    if score > best:
                        edge = 3
                        best = score
                if edge == 0:
                    move(West)
                    move(West)
                    move(South)
                    swap(South)
                    tmp = v49
                    v49 = v41
                    v41 = tmp
                    pos = 49
                    dirty = True
                elif edge == 2:
                    move(West)
                    move(West)
                    move(South)
                    swap(West)
                    tmp = v49
                    v49 = v48
                    v48 = tmp
                    pos = 49
                    dirty = True
                elif edge == 3:
                    move(West)
                    move(West)
                    move(West)
                    swap(South)
                    tmp = v56
                    v56 = v48
                    v48 = tmp
                    pos = 56
                    dirty = True
            elif v48 > v49:
                best = 6 * (v48 - v49) - 10
                edge = 2
                if v48 > v56:
                    score = 6 * (v48 - v56) - 10
                    if score > best:
                        edge = 3
                        best = score
                if edge == 2:
                    move(West)
                    move(West)
                    move(South)
                    swap(West)
                    tmp = v49
                    v49 = v48
                    v48 = tmp
                    pos = 49
                    dirty = True
                elif edge == 3:
                    move(West)
                    move(West)
                    move(West)
                    swap(South)
                    tmp = v56
                    v56 = v48
                    v48 = tmp
                    pos = 56
                    dirty = True
            elif v48 > v56:
                move(West)
                move(West)
                move(West)
                swap(South)
                tmp = v56
                v56 = v48
                v48 = tmp
                pos = 56
                dirty = True
    if pos == 58:
        move(West)
        move(North)
    elif pos == 41:
        move(North)
        move(North)
        move(North)
    elif pos == 49:
        move(North)
        move(North)
    elif pos == 57:
        move(North)
    elif pos == 48:
        move(East)
        move(North)
        move(North)
    elif pos == 56:
        move(East)
        move(North)
    elif pos == 59:
        move(West)
        move(West)
        move(North)
    deadline = get_time() + 1.002
    plant(Entities.Cactus)
    v1 = measure()
    move(West)
    use_item(Items.Water, 4)
    born0 = get_time()
    active0 = True
    due = born0 + 0.210334
    if due > deadline:
        deadline = due
    plant(Entities.Cactus)
    v0 = measure()
    if v0 > v1:
        swap(East)
        tmp = v0
        v0 = v1
        v1 = tmp
        if active0:
            active0 = False
            elapsed = get_time() - born0 - 0.035
            if elapsed < 0.208334:
                due = born0 + 1.002 - 3.8 * elapsed
                if deadline < due:
                    deadline = due
    move(North)
    plant(Entities.Cactus)
    use_item(Items.Fertilizer, 1)
    v8 = measure()
    again = True
    while again:
        best = 0
        edge = -1
        score = v0 - v8
        if score > best:
            best = score
            edge = 0
        score = v8 - v16
        if score > best:
            best = score
            edge = 16
        if edge == 0:
            swap(South)
            tmp = v8
            v8 = v0
            v0 = tmp
            if active0:
                active0 = False
                elapsed = get_time() - born0 - 0.035
                if elapsed < 0.208334:
                    due = born0 + 1.002 - 3.8 * elapsed
                    if deadline < due:
                        deadline = due
        elif edge == 16:
            swap(North)
            tmp = v8
            v8 = v16
            v16 = tmp
        else:
            again = False
    pos = 8
    dirty = True
    while dirty:
        dirty = False
        if pos == 8:
            if v0 > v8:
                best = 6 * (v0 - v8) - 25
                edge = 6
                if v8 > v16:
                    score = 6 * (v8 - v16) - 25
                    if score > best:
                        edge = 7
                        best = score
                if edge == 6:
                    swap(South)
                    tmp = v8
                    v8 = v0
                    v0 = tmp
                    if active0:
                        active0 = False
                        elapsed = get_time() - born0 - 0.035
                        if elapsed < 0.208334:
                            due = born0 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 8
                    dirty = True
                elif edge == 7:
                    swap(North)
                    tmp = v8
                    v8 = v16
                    v16 = tmp
                    pos = 8
                    dirty = True
            elif v8 > v16:
                swap(North)
                tmp = v8
                v8 = v16
                v16 = tmp
                pos = 8
                dirty = True
            elif v16 > v17:
                best = 6 * (v16 - v17) - 30
                edge = 2
                if v16 > v24:
                    score = 6 * (v16 - v24) - 30
                    if score > best:
                        edge = 3
                        best = score
                if edge == 2:
                    move(North)
                    swap(East)
                    tmp = v16
                    v16 = v17
                    v17 = tmp
                    pos = 16
                    dirty = True
                elif edge == 3:
                    move(North)
                    swap(North)
                    tmp = v16
                    v16 = v24
                    v24 = tmp
                    pos = 16
                    dirty = True
            elif v16 > v24:
                move(North)
                swap(North)
                tmp = v16
                v16 = v24
                v24 = tmp
                pos = 16
                dirty = True
            elif v24 > v25:
                best = 6 * (v24 - v25) - 35
                edge = 0
                if v24 > v32:
                    score = 6 * (v24 - v32) - 35
                    if score > best:
                        edge = 1
                        best = score
                if v17 > v18:
                    score = 6 * (v17 - v18) - 25
                    if score > best:
                        edge = 4
                        best = score
                if v17 > v25:
                    score = 6 * (v17 - v25) - 25
                    if score > best:
                        edge = 5
                        best = score
                if edge == 0:
                    move(North)
                    move(North)
                    swap(East)
                    tmp = v24
                    v24 = v25
                    v25 = tmp
                    pos = 24
                    dirty = True
                elif edge == 1:
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    pos = 24
                    dirty = True
                elif edge == 4:
                    move(East)
                    move(North)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 5:
                    move(East)
                    move(North)
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
            elif v24 > v32:
                best = 6 * (v24 - v32) - 35
                edge = 1
                if v17 > v18:
                    score = 6 * (v17 - v18) - 25
                    if score > best:
                        edge = 4
                        best = score
                if v17 > v25:
                    score = 6 * (v17 - v25) - 25
                    if score > best:
                        edge = 5
                        best = score
                if edge == 1:
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    pos = 24
                    dirty = True
                elif edge == 4:
                    move(East)
                    move(North)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 5:
                    move(East)
                    move(North)
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
            elif v17 > v18:
                best = 6 * (v17 - v18) - 25
                edge = 4
                if v17 > v25:
                    score = 6 * (v17 - v25) - 25
                    if score > best:
                        edge = 5
                        best = score
                if edge == 4:
                    move(East)
                    move(North)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 5:
                    move(East)
                    move(North)
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
            elif v17 > v25:
                move(East)
                move(North)
                swap(North)
                tmp = v17
                v17 = v25
                v25 = tmp
                pos = 17
                dirty = True
        elif pos == 24:
            if v24 > v25:
                best = 6 * (v24 - v25) - 35
                edge = 0
                if v24 > v32:
                    score = 6 * (v24 - v32) - 35
                    if score > best:
                        edge = 1
                        best = score
                if v16 > v24:
                    score = 6 * (v16 - v24) - 35
                    if score > best:
                        edge = 3
                        best = score
                if edge == 0:
                    swap(East)
                    tmp = v24
                    v24 = v25
                    v25 = tmp
                    pos = 24
                    dirty = True
                elif edge == 1:
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    pos = 24
                    dirty = True
                elif edge == 3:
                    swap(South)
                    tmp = v24
                    v24 = v16
                    v16 = tmp
                    pos = 24
                    dirty = True
            elif v24 > v32:
                best = 6 * (v24 - v32) - 35
                edge = 1
                if v16 > v24:
                    score = 6 * (v16 - v24) - 35
                    if score > best:
                        edge = 3
                        best = score
                if edge == 1:
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    pos = 24
                    dirty = True
                elif edge == 3:
                    swap(South)
                    tmp = v24
                    v24 = v16
                    v16 = tmp
                    pos = 24
                    dirty = True
            elif v16 > v24:
                swap(South)
                tmp = v24
                v24 = v16
                v16 = tmp
                pos = 24
                dirty = True
            elif v16 > v17:
                best = 6 * (v16 - v17) - 30
                edge = 2
                if v17 > v25:
                    score = 6 * (v17 - v25) - 30
                    if score > best:
                        edge = 5
                        best = score
                if v8 > v16:
                    score = 6 * (v8 - v16) - 30
                    if score > best:
                        edge = 7
                        best = score
                if edge == 2:
                    move(South)
                    swap(East)
                    tmp = v16
                    v16 = v17
                    v17 = tmp
                    pos = 16
                    dirty = True
                elif edge == 5:
                    move(East)
                    swap(South)
                    tmp = v25
                    v25 = v17
                    v17 = tmp
                    pos = 25
                    dirty = True
                elif edge == 7:
                    move(South)
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
            elif v17 > v25:
                best = 6 * (v17 - v25) - 30
                edge = 5
                if v8 > v16:
                    score = 6 * (v8 - v16) - 30
                    if score > best:
                        edge = 7
                        best = score
                if edge == 5:
                    move(East)
                    swap(South)
                    tmp = v25
                    v25 = v17
                    v17 = tmp
                    pos = 25
                    dirty = True
                elif edge == 7:
                    move(South)
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
            elif v8 > v16:
                move(South)
                swap(South)
                tmp = v16
                v16 = v8
                v8 = tmp
                pos = 16
                dirty = True
            elif v17 > v18:
                best = 6 * (v17 - v18) - 25
                edge = 4
                if v0 > v8:
                    score = 6 * (v0 - v8) - 25
                    if score > best:
                        edge = 6
                        best = score
                if edge == 4:
                    move(East)
                    move(South)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 6:
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v8
                    v8 = v0
                    v0 = tmp
                    if active0:
                        active0 = False
                        elapsed = get_time() - born0 - 0.035
                        if elapsed < 0.208334:
                            due = born0 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 8
                    dirty = True
            elif v0 > v8:
                move(South)
                move(South)
                swap(South)
                tmp = v8
                v8 = v0
                v0 = tmp
                if active0:
                    active0 = False
                    elapsed = get_time() - born0 - 0.035
                    if elapsed < 0.208334:
                        due = born0 + 1.002 - 3.8 * elapsed
                        if deadline < due:
                            deadline = due
                pos = 8
                dirty = True
        elif pos == 25:
            if v24 > v25:
                best = 6 * (v24 - v25) - 30
                edge = 0
                if v17 > v25:
                    score = 6 * (v17 - v25) - 30
                    if score > best:
                        edge = 5
                        best = score
                if edge == 0:
                    swap(West)
                    tmp = v25
                    v25 = v24
                    v24 = tmp
                    pos = 25
                    dirty = True
                elif edge == 5:
                    swap(South)
                    tmp = v25
                    v25 = v17
                    v17 = tmp
                    pos = 25
                    dirty = True
            elif v17 > v25:
                swap(South)
                tmp = v25
                v25 = v17
                v17 = tmp
                pos = 25
                dirty = True
            elif v24 > v32:
                best = 6 * (v24 - v32) - 35
                edge = 1
                if v16 > v17:
                    score = 6 * (v16 - v17) - 25
                    if score > best:
                        edge = 2
                        best = score
                if v16 > v24:
                    score = 6 * (v16 - v24) - 35
                    if score > best:
                        edge = 3
                        best = score
                if v17 > v18:
                    score = 6 * (v17 - v18) - 25
                    if score > best:
                        edge = 4
                        best = score
                if edge == 1:
                    move(West)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    pos = 24
                    dirty = True
                elif edge == 2:
                    move(South)
                    swap(West)
                    tmp = v17
                    v17 = v16
                    v16 = tmp
                    pos = 17
                    dirty = True
                elif edge == 3:
                    move(West)
                    swap(South)
                    tmp = v24
                    v24 = v16
                    v16 = tmp
                    pos = 24
                    dirty = True
                elif edge == 4:
                    move(South)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
            elif v16 > v17:
                best = 6 * (v16 - v17) - 25
                edge = 2
                if v16 > v24:
                    score = 6 * (v16 - v24) - 35
                    if score > best:
                        edge = 3
                        best = score
                if v17 > v18:
                    score = 6 * (v17 - v18) - 25
                    if score > best:
                        edge = 4
                        best = score
                if edge == 2:
                    move(South)
                    swap(West)
                    tmp = v17
                    v17 = v16
                    v16 = tmp
                    pos = 17
                    dirty = True
                elif edge == 3:
                    move(West)
                    swap(South)
                    tmp = v24
                    v24 = v16
                    v16 = tmp
                    pos = 24
                    dirty = True
                elif edge == 4:
                    move(South)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
            elif v16 > v24:
                best = 6 * (v16 - v24) - 35
                edge = 3
                if v17 > v18:
                    score = 6 * (v17 - v18) - 25
                    if score > best:
                        edge = 4
                        best = score
                if edge == 3:
                    move(West)
                    swap(South)
                    tmp = v24
                    v24 = v16
                    v16 = tmp
                    pos = 24
                    dirty = True
                elif edge == 4:
                    move(South)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
            elif v17 > v18:
                move(South)
                swap(East)
                tmp = v17
                v17 = v18
                v18 = tmp
                pos = 17
                dirty = True
            elif v8 > v16:
                move(West)
                move(South)
                swap(South)
                tmp = v16
                v16 = v8
                v8 = tmp
                pos = 16
                dirty = True
            elif v0 > v8:
                move(West)
                move(South)
                move(South)
                swap(South)
                tmp = v8
                v8 = v0
                v0 = tmp
                if active0:
                    active0 = False
                    elapsed = get_time() - born0 - 0.035
                    if elapsed < 0.208334:
                        due = born0 + 1.002 - 3.8 * elapsed
                        if deadline < due:
                            deadline = due
                pos = 8
                dirty = True
        elif pos == 32:
            if v24 > v32:
                swap(South)
                tmp = v32
                v32 = v24
                v24 = tmp
                pos = 32
                dirty = True
            elif v24 > v25:
                best = 6 * (v24 - v25) - 35
                edge = 0
                if v16 > v24:
                    score = 6 * (v16 - v24) - 35
                    if score > best:
                        edge = 3
                        best = score
                if edge == 0:
                    move(South)
                    swap(East)
                    tmp = v24
                    v24 = v25
                    v25 = tmp
                    pos = 24
                    dirty = True
                elif edge == 3:
                    move(South)
                    swap(South)
                    tmp = v24
                    v24 = v16
                    v16 = tmp
                    pos = 24
                    dirty = True
            elif v16 > v24:
                move(South)
                swap(South)
                tmp = v24
                v24 = v16
                v16 = tmp
                pos = 24
                dirty = True
            elif v16 > v17:
                best = 6 * (v16 - v17) - 30
                edge = 2
                if v17 > v25:
                    score = 6 * (v17 - v25) - 30
                    if score > best:
                        edge = 5
                        best = score
                if v8 > v16:
                    score = 6 * (v8 - v16) - 30
                    if score > best:
                        edge = 7
                        best = score
                if edge == 2:
                    move(South)
                    move(South)
                    swap(East)
                    tmp = v16
                    v16 = v17
                    v17 = tmp
                    pos = 16
                    dirty = True
                elif edge == 5:
                    move(East)
                    move(South)
                    swap(South)
                    tmp = v25
                    v25 = v17
                    v17 = tmp
                    pos = 25
                    dirty = True
                elif edge == 7:
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
            elif v17 > v25:
                best = 6 * (v17 - v25) - 30
                edge = 5
                if v8 > v16:
                    score = 6 * (v8 - v16) - 30
                    if score > best:
                        edge = 7
                        best = score
                if edge == 5:
                    move(East)
                    move(South)
                    swap(South)
                    tmp = v25
                    v25 = v17
                    v17 = tmp
                    pos = 25
                    dirty = True
                elif edge == 7:
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
            elif v8 > v16:
                move(South)
                move(South)
                swap(South)
                tmp = v16
                v16 = v8
                v8 = tmp
                pos = 16
                dirty = True
            elif v17 > v18:
                best = 6 * (v17 - v18) - 25
                edge = 4
                if v0 > v8:
                    score = 6 * (v0 - v8) - 25
                    if score > best:
                        edge = 6
                        best = score
                if edge == 4:
                    move(East)
                    move(South)
                    move(South)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 6:
                    move(South)
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v8
                    v8 = v0
                    v0 = tmp
                    if active0:
                        active0 = False
                        elapsed = get_time() - born0 - 0.035
                        if elapsed < 0.208334:
                            due = born0 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 8
                    dirty = True
            elif v0 > v8:
                move(South)
                move(South)
                move(South)
                swap(South)
                tmp = v8
                v8 = v0
                v0 = tmp
                if active0:
                    active0 = False
                    elapsed = get_time() - born0 - 0.035
                    if elapsed < 0.208334:
                        due = born0 + 1.002 - 3.8 * elapsed
                        if deadline < due:
                            deadline = due
                pos = 8
                dirty = True
        elif pos == 16:
            if v16 > v17:
                best = 6 * (v16 - v17) - 30
                edge = 2
                if v16 > v24:
                    score = 6 * (v16 - v24) - 30
                    if score > best:
                        edge = 3
                        best = score
                if v8 > v16:
                    score = 6 * (v8 - v16) - 30
                    if score > best:
                        edge = 7
                        best = score
                if edge == 2:
                    swap(East)
                    tmp = v16
                    v16 = v17
                    v17 = tmp
                    pos = 16
                    dirty = True
                elif edge == 3:
                    swap(North)
                    tmp = v16
                    v16 = v24
                    v24 = tmp
                    pos = 16
                    dirty = True
                elif edge == 7:
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
            elif v16 > v24:
                best = 6 * (v16 - v24) - 30
                edge = 3
                if v8 > v16:
                    score = 6 * (v8 - v16) - 30
                    if score > best:
                        edge = 7
                        best = score
                if edge == 3:
                    swap(North)
                    tmp = v16
                    v16 = v24
                    v24 = tmp
                    pos = 16
                    dirty = True
                elif edge == 7:
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
            elif v8 > v16:
                swap(South)
                tmp = v16
                v16 = v8
                v8 = tmp
                pos = 16
                dirty = True
            elif v24 > v25:
                best = 6 * (v24 - v25) - 35
                edge = 0
                if v24 > v32:
                    score = 6 * (v24 - v32) - 35
                    if score > best:
                        edge = 1
                        best = score
                if v17 > v18:
                    score = 6 * (v17 - v18) - 25
                    if score > best:
                        edge = 4
                        best = score
                if v17 > v25:
                    score = 6 * (v17 - v25) - 25
                    if score > best:
                        edge = 5
                        best = score
                if v0 > v8:
                    score = 6 * (v0 - v8) - 25
                    if score > best:
                        edge = 6
                        best = score
                if edge == 0:
                    move(North)
                    swap(East)
                    tmp = v24
                    v24 = v25
                    v25 = tmp
                    pos = 24
                    dirty = True
                elif edge == 1:
                    move(North)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    pos = 24
                    dirty = True
                elif edge == 4:
                    move(East)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 5:
                    move(East)
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
                elif edge == 6:
                    move(South)
                    swap(South)
                    tmp = v8
                    v8 = v0
                    v0 = tmp
                    if active0:
                        active0 = False
                        elapsed = get_time() - born0 - 0.035
                        if elapsed < 0.208334:
                            due = born0 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 8
                    dirty = True
            elif v24 > v32:
                best = 6 * (v24 - v32) - 35
                edge = 1
                if v17 > v18:
                    score = 6 * (v17 - v18) - 25
                    if score > best:
                        edge = 4
                        best = score
                if v17 > v25:
                    score = 6 * (v17 - v25) - 25
                    if score > best:
                        edge = 5
                        best = score
                if v0 > v8:
                    score = 6 * (v0 - v8) - 25
                    if score > best:
                        edge = 6
                        best = score
                if edge == 1:
                    move(North)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    pos = 24
                    dirty = True
                elif edge == 4:
                    move(East)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 5:
                    move(East)
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
                elif edge == 6:
                    move(South)
                    swap(South)
                    tmp = v8
                    v8 = v0
                    v0 = tmp
                    if active0:
                        active0 = False
                        elapsed = get_time() - born0 - 0.035
                        if elapsed < 0.208334:
                            due = born0 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 8
                    dirty = True
            elif v17 > v18:
                best = 6 * (v17 - v18) - 25
                edge = 4
                if v17 > v25:
                    score = 6 * (v17 - v25) - 25
                    if score > best:
                        edge = 5
                        best = score
                if v0 > v8:
                    score = 6 * (v0 - v8) - 25
                    if score > best:
                        edge = 6
                        best = score
                if edge == 4:
                    move(East)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 5:
                    move(East)
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
                elif edge == 6:
                    move(South)
                    swap(South)
                    tmp = v8
                    v8 = v0
                    v0 = tmp
                    if active0:
                        active0 = False
                        elapsed = get_time() - born0 - 0.035
                        if elapsed < 0.208334:
                            due = born0 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 8
                    dirty = True
            elif v17 > v25:
                best = 6 * (v17 - v25) - 25
                edge = 5
                if v0 > v8:
                    score = 6 * (v0 - v8) - 25
                    if score > best:
                        edge = 6
                        best = score
                if edge == 5:
                    move(East)
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
                elif edge == 6:
                    move(South)
                    swap(South)
                    tmp = v8
                    v8 = v0
                    v0 = tmp
                    if active0:
                        active0 = False
                        elapsed = get_time() - born0 - 0.035
                        if elapsed < 0.208334:
                            due = born0 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 8
                    dirty = True
            elif v0 > v8:
                move(South)
                swap(South)
                tmp = v8
                v8 = v0
                v0 = tmp
                if active0:
                    active0 = False
                    elapsed = get_time() - born0 - 0.035
                    if elapsed < 0.208334:
                        due = born0 + 1.002 - 3.8 * elapsed
                        if deadline < due:
                            deadline = due
                pos = 8
                dirty = True
        elif pos == 17:
            if v16 > v17:
                best = 6 * (v16 - v17) - 25
                edge = 2
                if v17 > v18:
                    score = 6 * (v17 - v18) - 25
                    if score > best:
                        edge = 4
                        best = score
                if v17 > v25:
                    score = 6 * (v17 - v25) - 25
                    if score > best:
                        edge = 5
                        best = score
                if edge == 2:
                    swap(West)
                    tmp = v17
                    v17 = v16
                    v16 = tmp
                    pos = 17
                    dirty = True
                elif edge == 4:
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 5:
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
            elif v17 > v18:
                best = 6 * (v17 - v18) - 25
                edge = 4
                if v17 > v25:
                    score = 6 * (v17 - v25) - 25
                    if score > best:
                        edge = 5
                        best = score
                if edge == 4:
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 5:
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
            elif v17 > v25:
                swap(North)
                tmp = v17
                v17 = v25
                v25 = tmp
                pos = 17
                dirty = True
            elif v24 > v25:
                best = 6 * (v24 - v25) - 30
                edge = 0
                if v16 > v24:
                    score = 6 * (v16 - v24) - 30
                    if score > best:
                        edge = 3
                        best = score
                if v8 > v16:
                    score = 6 * (v8 - v16) - 30
                    if score > best:
                        edge = 7
                        best = score
                if edge == 0:
                    move(North)
                    swap(West)
                    tmp = v25
                    v25 = v24
                    v24 = tmp
                    pos = 25
                    dirty = True
                elif edge == 3:
                    move(West)
                    swap(North)
                    tmp = v16
                    v16 = v24
                    v24 = tmp
                    pos = 16
                    dirty = True
                elif edge == 7:
                    move(West)
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
            elif v16 > v24:
                best = 6 * (v16 - v24) - 30
                edge = 3
                if v8 > v16:
                    score = 6 * (v8 - v16) - 30
                    if score > best:
                        edge = 7
                        best = score
                if edge == 3:
                    move(West)
                    swap(North)
                    tmp = v16
                    v16 = v24
                    v24 = tmp
                    pos = 16
                    dirty = True
                elif edge == 7:
                    move(West)
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
            elif v8 > v16:
                move(West)
                swap(South)
                tmp = v16
                v16 = v8
                v8 = tmp
                pos = 16
                dirty = True
            elif v24 > v32:
                best = 6 * (v24 - v32) - 35
                edge = 1
                if v0 > v8:
                    score = 6 * (v0 - v8) - 25
                    if score > best:
                        edge = 6
                        best = score
                if edge == 1:
                    move(West)
                    move(North)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    pos = 24
                    dirty = True
                elif edge == 6:
                    move(West)
                    move(South)
                    swap(South)
                    tmp = v8
                    v8 = v0
                    v0 = tmp
                    if active0:
                        active0 = False
                        elapsed = get_time() - born0 - 0.035
                        if elapsed < 0.208334:
                            due = born0 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 8
                    dirty = True
            elif v0 > v8:
                move(West)
                move(South)
                swap(South)
                tmp = v8
                v8 = v0
                v0 = tmp
                if active0:
                    active0 = False
                    elapsed = get_time() - born0 - 0.035
                    if elapsed < 0.208334:
                        due = born0 + 1.002 - 3.8 * elapsed
                        if deadline < due:
                            deadline = due
                pos = 8
                dirty = True
        elif pos == 18:
            if v17 > v18:
                swap(West)
                tmp = v18
                v18 = v17
                v17 = tmp
                pos = 18
                dirty = True
            elif v16 > v17:
                best = 6 * (v16 - v17) - 25
                edge = 2
                if v17 > v25:
                    score = 6 * (v17 - v25) - 25
                    if score > best:
                        edge = 5
                        best = score
                if edge == 2:
                    move(West)
                    swap(West)
                    tmp = v17
                    v17 = v16
                    v16 = tmp
                    pos = 17
                    dirty = True
                elif edge == 5:
                    move(West)
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
            elif v17 > v25:
                move(West)
                swap(North)
                tmp = v17
                v17 = v25
                v25 = tmp
                pos = 17
                dirty = True
            elif v24 > v25:
                best = 6 * (v24 - v25) - 30
                edge = 0
                if v16 > v24:
                    score = 6 * (v16 - v24) - 30
                    if score > best:
                        edge = 3
                        best = score
                if v8 > v16:
                    score = 6 * (v8 - v16) - 30
                    if score > best:
                        edge = 7
                        best = score
                if edge == 0:
                    move(West)
                    move(North)
                    swap(West)
                    tmp = v25
                    v25 = v24
                    v24 = tmp
                    pos = 25
                    dirty = True
                elif edge == 3:
                    move(West)
                    move(West)
                    swap(North)
                    tmp = v16
                    v16 = v24
                    v24 = tmp
                    pos = 16
                    dirty = True
                elif edge == 7:
                    move(West)
                    move(West)
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
            elif v16 > v24:
                best = 6 * (v16 - v24) - 30
                edge = 3
                if v8 > v16:
                    score = 6 * (v8 - v16) - 30
                    if score > best:
                        edge = 7
                        best = score
                if edge == 3:
                    move(West)
                    move(West)
                    swap(North)
                    tmp = v16
                    v16 = v24
                    v24 = tmp
                    pos = 16
                    dirty = True
                elif edge == 7:
                    move(West)
                    move(West)
                    swap(South)
                    tmp = v16
                    v16 = v8
                    v8 = tmp
                    pos = 16
                    dirty = True
            elif v8 > v16:
                move(West)
                move(West)
                swap(South)
                tmp = v16
                v16 = v8
                v8 = tmp
                pos = 16
                dirty = True
            elif v24 > v32:
                best = 6 * (v24 - v32) - 35
                edge = 1
                if v0 > v8:
                    score = 6 * (v0 - v8) - 25
                    if score > best:
                        edge = 6
                        best = score
                if edge == 1:
                    move(West)
                    move(West)
                    move(North)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    pos = 24
                    dirty = True
                elif edge == 6:
                    move(West)
                    move(West)
                    move(South)
                    swap(South)
                    tmp = v8
                    v8 = v0
                    v0 = tmp
                    if active0:
                        active0 = False
                        elapsed = get_time() - born0 - 0.035
                        if elapsed < 0.208334:
                            due = born0 + 1.002 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
                    pos = 8
                    dirty = True
            elif v0 > v8:
                move(West)
                move(West)
                move(South)
                swap(South)
                tmp = v8
                v8 = v0
                v0 = tmp
                if active0:
                    active0 = False
                    elapsed = get_time() - born0 - 0.035
                    if elapsed < 0.208334:
                        due = born0 + 1.002 - 3.8 * elapsed
                        if deadline < due:
                            deadline = due
                pos = 8
                dirty = True
        elif pos == 0:
            if v0 > v8:
                swap(North)
                tmp = v0
                v0 = v8
                v8 = tmp
                if active0:
                    active0 = False
                    elapsed = get_time() - born0 - 0.035
                    if elapsed < 0.208334:
                        due = born0 + 1.002 - 3.8 * elapsed
                        if deadline < due:
                            deadline = due
                pos = 0
                dirty = True
            elif v8 > v16:
                move(North)
                swap(North)
                tmp = v8
                v8 = v16
                v16 = tmp
                pos = 8
                dirty = True
            elif v16 > v17:
                best = 6 * (v16 - v17) - 30
                edge = 2
                if v16 > v24:
                    score = 6 * (v16 - v24) - 30
                    if score > best:
                        edge = 3
                        best = score
                if edge == 2:
                    move(North)
                    move(North)
                    swap(East)
                    tmp = v16
                    v16 = v17
                    v17 = tmp
                    pos = 16
                    dirty = True
                elif edge == 3:
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v16
                    v16 = v24
                    v24 = tmp
                    pos = 16
                    dirty = True
            elif v16 > v24:
                move(North)
                move(North)
                swap(North)
                tmp = v16
                v16 = v24
                v24 = tmp
                pos = 16
                dirty = True
            elif v24 > v25:
                best = 6 * (v24 - v25) - 35
                edge = 0
                if v24 > v32:
                    score = 6 * (v24 - v32) - 35
                    if score > best:
                        edge = 1
                        best = score
                if v17 > v18:
                    score = 6 * (v17 - v18) - 25
                    if score > best:
                        edge = 4
                        best = score
                if v17 > v25:
                    score = 6 * (v17 - v25) - 25
                    if score > best:
                        edge = 5
                        best = score
                if edge == 0:
                    move(North)
                    move(North)
                    move(North)
                    swap(East)
                    tmp = v24
                    v24 = v25
                    v25 = tmp
                    pos = 24
                    dirty = True
                elif edge == 1:
                    move(North)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    pos = 24
                    dirty = True
                elif edge == 4:
                    move(East)
                    move(North)
                    move(North)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 5:
                    move(East)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
            elif v24 > v32:
                best = 6 * (v24 - v32) - 35
                edge = 1
                if v17 > v18:
                    score = 6 * (v17 - v18) - 25
                    if score > best:
                        edge = 4
                        best = score
                if v17 > v25:
                    score = 6 * (v17 - v25) - 25
                    if score > best:
                        edge = 5
                        best = score
                if edge == 1:
                    move(North)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    pos = 24
                    dirty = True
                elif edge == 4:
                    move(East)
                    move(North)
                    move(North)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 5:
                    move(East)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
            elif v17 > v18:
                best = 6 * (v17 - v18) - 25
                edge = 4
                if v17 > v25:
                    score = 6 * (v17 - v25) - 25
                    if score > best:
                        edge = 5
                        best = score
                if edge == 4:
                    move(East)
                    move(North)
                    move(North)
                    swap(East)
                    tmp = v17
                    v17 = v18
                    v18 = tmp
                    pos = 17
                    dirty = True
                elif edge == 5:
                    move(East)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
                    pos = 17
                    dirty = True
            elif v17 > v25:
                move(East)
                move(North)
                move(North)
                swap(North)
                tmp = v17
                v17 = v25
                v25 = tmp
                pos = 17
                dirty = True
    dirty = True
    while dirty:
        dirty = False
        if pos == 8:
            if v23 > v31:
                move(West)
                move(North)
                swap(North)
                tmp = v23
                v23 = v31
                v31 = tmp
                pos = 23
                dirty = True
            elif v31 > v39:
                move(West)
                move(North)
                move(North)
                swap(North)
                tmp = v31
                v31 = v39
                v39 = tmp
                pos = 31
                dirty = True
            elif v39 > v47:
                best = 6 * (v39 - v47) - 35
                edge = 0
                if v38 > v39:
                    score = 6 * (v38 - v39) - 35
                    if score > best:
                        edge = 4
                        best = score
                if v47 > v55:
                    score = 6 * (v47 - v55) - 25
                    if score > best:
                        edge = 5
                        best = score
                if edge == 0:
                    move(West)
                    move(North)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
                elif edge == 4:
                    move(West)
                    move(North)
                    move(North)
                    move(North)
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
                elif edge == 5:
                    move(West)
                    move(South)
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v55
                    v55 = v47
                    v47 = tmp
                    pos = 55
                    dirty = True
            elif v38 > v39:
                best = 6 * (v38 - v39) - 35
                edge = 4
                if v47 > v55:
                    score = 6 * (v47 - v55) - 25
                    if score > best:
                        edge = 5
                        best = score
                if edge == 4:
                    move(West)
                    move(North)
                    move(North)
                    move(North)
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
                elif edge == 5:
                    move(West)
                    move(South)
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v55
                    v55 = v47
                    v47 = tmp
                    pos = 55
                    dirty = True
            elif v47 > v55:
                move(West)
                move(South)
                move(South)
                move(South)
                swap(South)
                tmp = v55
                v55 = v47
                v47 = tmp
                pos = 55
                dirty = True
            elif v37 > v38:
                move(West)
                move(West)
                move(North)
                move(North)
                move(North)
                swap(West)
                tmp = v38
                v38 = v37
                v37 = tmp
                pos = 38
                dirty = True
        elif pos == 24:
            if v31 > v39:
                best = 6 * (v31 - v39) - 30
                edge = 1
                if v23 > v31:
                    score = 6 * (v23 - v31) - 30
                    if score > best:
                        edge = 2
                        best = score
                if edge == 1:
                    move(West)
                    swap(North)
                    tmp = v31
                    v31 = v39
                    v39 = tmp
                    pos = 31
                    dirty = True
                elif edge == 2:
                    move(West)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
            elif v23 > v31:
                move(West)
                swap(South)
                tmp = v31
                v31 = v23
                v23 = tmp
                pos = 31
                dirty = True
            elif v39 > v47:
                best = 6 * (v39 - v47) - 35
                edge = 0
                if v38 > v39:
                    score = 6 * (v38 - v39) - 35
                    if score > best:
                        edge = 4
                        best = score
                if edge == 0:
                    move(West)
                    move(North)
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
                elif edge == 4:
                    move(West)
                    move(North)
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
            elif v38 > v39:
                move(West)
                move(North)
                swap(West)
                tmp = v39
                v39 = v38
                v38 = tmp
                pos = 39
                dirty = True
            elif v37 > v38:
                best = 6 * (v37 - v38) - 30
                edge = 3
                if v47 > v55:
                    score = 6 * (v47 - v55) - 30
                    if score > best:
                        edge = 5
                        best = score
                if edge == 3:
                    move(West)
                    move(West)
                    move(North)
                    swap(West)
                    tmp = v38
                    v38 = v37
                    v37 = tmp
                    pos = 38
                    dirty = True
                elif edge == 5:
                    move(West)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
            elif v47 > v55:
                move(West)
                move(North)
                move(North)
                swap(North)
                tmp = v47
                v47 = v55
                v55 = tmp
                pos = 47
                dirty = True
        elif pos == 25:
            if v31 > v39:
                best = 6 * (v31 - v39) - 30
                edge = 1
                if v23 > v31:
                    score = 6 * (v23 - v31) - 30
                    if score > best:
                        edge = 2
                        best = score
                if edge == 1:
                    move(West)
                    move(West)
                    swap(North)
                    tmp = v31
                    v31 = v39
                    v39 = tmp
                    pos = 31
                    dirty = True
                elif edge == 2:
                    move(West)
                    move(West)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
            elif v23 > v31:
                move(West)
                move(West)
                swap(South)
                tmp = v31
                v31 = v23
                v23 = tmp
                pos = 31
                dirty = True
            elif v39 > v47:
                best = 6 * (v39 - v47) - 35
                edge = 0
                if v38 > v39:
                    score = 6 * (v38 - v39) - 35
                    if score > best:
                        edge = 4
                        best = score
                if edge == 0:
                    move(West)
                    move(West)
                    move(North)
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
                elif edge == 4:
                    move(West)
                    move(West)
                    move(North)
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
            elif v38 > v39:
                move(West)
                move(West)
                move(North)
                swap(West)
                tmp = v39
                v39 = v38
                v38 = tmp
                pos = 39
                dirty = True
            elif v37 > v38:
                best = 6 * (v37 - v38) - 30
                edge = 3
                if v47 > v55:
                    score = 6 * (v47 - v55) - 30
                    if score > best:
                        edge = 5
                        best = score
                if edge == 3:
                    move(West)
                    move(West)
                    move(West)
                    move(North)
                    swap(West)
                    tmp = v38
                    v38 = v37
                    v37 = tmp
                    pos = 38
                    dirty = True
                elif edge == 5:
                    move(West)
                    move(West)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
            elif v47 > v55:
                move(West)
                move(West)
                move(North)
                move(North)
                swap(North)
                tmp = v47
                v47 = v55
                v55 = tmp
                pos = 47
                dirty = True
        elif pos == 32:
            if v39 > v47:
                best = 6 * (v39 - v47) - 35
                edge = 0
                if v31 > v39:
                    score = 6 * (v31 - v39) - 35
                    if score > best:
                        edge = 1
                        best = score
                if v38 > v39:
                    score = 6 * (v38 - v39) - 35
                    if score > best:
                        edge = 4
                        best = score
                if edge == 0:
                    move(West)
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
                elif edge == 1:
                    move(West)
                    swap(South)
                    tmp = v39
                    v39 = v31
                    v31 = tmp
                    pos = 39
                    dirty = True
                elif edge == 4:
                    move(West)
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
            elif v31 > v39:
                best = 6 * (v31 - v39) - 35
                edge = 1
                if v38 > v39:
                    score = 6 * (v38 - v39) - 35
                    if score > best:
                        edge = 4
                        best = score
                if edge == 1:
                    move(West)
                    swap(South)
                    tmp = v39
                    v39 = v31
                    v31 = tmp
                    pos = 39
                    dirty = True
                elif edge == 4:
                    move(West)
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
            elif v38 > v39:
                move(West)
                swap(West)
                tmp = v39
                v39 = v38
                v38 = tmp
                pos = 39
                dirty = True
            elif v23 > v31:
                best = 6 * (v23 - v31) - 30
                edge = 2
                if v37 > v38:
                    score = 6 * (v37 - v38) - 30
                    if score > best:
                        edge = 3
                        best = score
                if v47 > v55:
                    score = 6 * (v47 - v55) - 30
                    if score > best:
                        edge = 5
                        best = score
                if edge == 2:
                    move(West)
                    move(South)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
                elif edge == 3:
                    move(West)
                    move(West)
                    swap(West)
                    tmp = v38
                    v38 = v37
                    v37 = tmp
                    pos = 38
                    dirty = True
                elif edge == 5:
                    move(West)
                    move(North)
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
            elif v37 > v38:
                best = 6 * (v37 - v38) - 30
                edge = 3
                if v47 > v55:
                    score = 6 * (v47 - v55) - 30
                    if score > best:
                        edge = 5
                        best = score
                if edge == 3:
                    move(West)
                    move(West)
                    swap(West)
                    tmp = v38
                    v38 = v37
                    v37 = tmp
                    pos = 38
                    dirty = True
                elif edge == 5:
                    move(West)
                    move(North)
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
            elif v47 > v55:
                move(West)
                move(North)
                swap(North)
                tmp = v47
                v47 = v55
                v55 = tmp
                pos = 47
                dirty = True
        elif pos == 16:
            if v23 > v31:
                move(West)
                swap(North)
                tmp = v23
                v23 = v31
                v31 = tmp
                pos = 23
                dirty = True
            elif v31 > v39:
                move(West)
                move(North)
                swap(North)
                tmp = v31
                v31 = v39
                v39 = tmp
                pos = 31
                dirty = True
            elif v39 > v47:
                best = 6 * (v39 - v47) - 35
                edge = 0
                if v38 > v39:
                    score = 6 * (v38 - v39) - 35
                    if score > best:
                        edge = 4
                        best = score
                if edge == 0:
                    move(West)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
                elif edge == 4:
                    move(West)
                    move(North)
                    move(North)
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
            elif v38 > v39:
                move(West)
                move(North)
                move(North)
                swap(West)
                tmp = v39
                v39 = v38
                v38 = tmp
                pos = 39
                dirty = True
            elif v37 > v38:
                best = 6 * (v37 - v38) - 30
                edge = 3
                if v47 > v55:
                    score = 6 * (v47 - v55) - 30
                    if score > best:
                        edge = 5
                        best = score
                if edge == 3:
                    move(West)
                    move(West)
                    move(North)
                    move(North)
                    swap(West)
                    tmp = v38
                    v38 = v37
                    v37 = tmp
                    pos = 38
                    dirty = True
                elif edge == 5:
                    move(West)
                    move(North)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
            elif v47 > v55:
                move(West)
                move(North)
                move(North)
                move(North)
                swap(North)
                tmp = v47
                v47 = v55
                v55 = tmp
                pos = 47
                dirty = True
        elif pos == 17:
            if v23 > v31:
                move(West)
                move(West)
                swap(North)
                tmp = v23
                v23 = v31
                v31 = tmp
                pos = 23
                dirty = True
            elif v31 > v39:
                move(West)
                move(West)
                move(North)
                swap(North)
                tmp = v31
                v31 = v39
                v39 = tmp
                pos = 31
                dirty = True
            elif v39 > v47:
                best = 6 * (v39 - v47) - 35
                edge = 0
                if v38 > v39:
                    score = 6 * (v38 - v39) - 35
                    if score > best:
                        edge = 4
                        best = score
                if edge == 0:
                    move(West)
                    move(West)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
                elif edge == 4:
                    move(West)
                    move(West)
                    move(North)
                    move(North)
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
            elif v38 > v39:
                move(West)
                move(West)
                move(North)
                move(North)
                swap(West)
                tmp = v39
                v39 = v38
                v38 = tmp
                pos = 39
                dirty = True
            elif v37 > v38:
                best = 6 * (v37 - v38) - 30
                edge = 3
                if v47 > v55:
                    score = 6 * (v47 - v55) - 30
                    if score > best:
                        edge = 5
                        best = score
                if edge == 3:
                    move(West)
                    move(West)
                    move(West)
                    move(North)
                    move(North)
                    swap(West)
                    tmp = v38
                    v38 = v37
                    v37 = tmp
                    pos = 38
                    dirty = True
                elif edge == 5:
                    move(West)
                    move(West)
                    move(North)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
            elif v47 > v55:
                move(West)
                move(West)
                move(North)
                move(North)
                move(North)
                swap(North)
                tmp = v47
                v47 = v55
                v55 = tmp
                pos = 47
                dirty = True
        elif pos == 18:
            if v23 > v31:
                move(West)
                move(West)
                move(West)
                swap(North)
                tmp = v23
                v23 = v31
                v31 = tmp
                pos = 23
                dirty = True
            elif v31 > v39:
                move(West)
                move(West)
                move(West)
                move(North)
                swap(North)
                tmp = v31
                v31 = v39
                v39 = tmp
                pos = 31
                dirty = True
            elif v39 > v47:
                best = 6 * (v39 - v47) - 35
                edge = 0
                if v37 > v38:
                    score = 6 * (v37 - v38) - 25
                    if score > best:
                        edge = 3
                        best = score
                if v38 > v39:
                    score = 6 * (v38 - v39) - 35
                    if score > best:
                        edge = 4
                        best = score
                if edge == 0:
                    move(West)
                    move(West)
                    move(West)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
                elif edge == 3:
                    move(East)
                    move(East)
                    move(East)
                    move(North)
                    move(North)
                    swap(East)
                    tmp = v37
                    v37 = v38
                    v38 = tmp
                    pos = 37
                    dirty = True
                elif edge == 4:
                    move(West)
                    move(West)
                    move(West)
                    move(North)
                    move(North)
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
            elif v37 > v38:
                best = 6 * (v37 - v38) - 25
                edge = 3
                if v38 > v39:
                    score = 6 * (v38 - v39) - 35
                    if score > best:
                        edge = 4
                        best = score
                if edge == 3:
                    move(East)
                    move(East)
                    move(East)
                    move(North)
                    move(North)
                    swap(East)
                    tmp = v37
                    v37 = v38
                    v38 = tmp
                    pos = 37
                    dirty = True
                elif edge == 4:
                    move(West)
                    move(West)
                    move(West)
                    move(North)
                    move(North)
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
            elif v38 > v39:
                move(West)
                move(West)
                move(West)
                move(North)
                move(North)
                swap(West)
                tmp = v39
                v39 = v38
                v38 = tmp
                pos = 39
                dirty = True
            elif v47 > v55:
                move(West)
                move(West)
                move(West)
                move(North)
                move(North)
                move(North)
                swap(North)
                tmp = v47
                v47 = v55
                v55 = tmp
                pos = 47
                dirty = True
        elif pos == 0:
            if v23 > v31:
                best = 6 * (v23 - v31) - 25
                edge = 2
                if v47 > v55:
                    score = 6 * (v47 - v55) - 25
                    if score > best:
                        edge = 5
                        best = score
                if edge == 2:
                    move(West)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v23
                    v23 = v31
                    v31 = tmp
                    pos = 23
                    dirty = True
                elif edge == 5:
                    move(West)
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v55
                    v55 = v47
                    v47 = tmp
                    pos = 55
                    dirty = True
            elif v47 > v55:
                move(West)
                move(South)
                move(South)
                swap(South)
                tmp = v55
                v55 = v47
                v47 = tmp
                pos = 55
                dirty = True
            elif v39 > v47:
                best = 6 * (v39 - v47) - 30
                edge = 0
                if v31 > v39:
                    score = 6 * (v31 - v39) - 30
                    if score > best:
                        edge = 1
                        best = score
                if edge == 0:
                    move(West)
                    move(South)
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v47
                    v47 = v39
                    v39 = tmp
                    pos = 47
                    dirty = True
                elif edge == 1:
                    move(West)
                    move(North)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v31
                    v31 = v39
                    v39 = tmp
                    pos = 31
                    dirty = True
            elif v31 > v39:
                move(West)
                move(North)
                move(North)
                move(North)
                swap(North)
                tmp = v31
                v31 = v39
                v39 = tmp
                pos = 31
                dirty = True
            elif v38 > v39:
                move(West)
                move(North)
                move(North)
                move(North)
                move(North)
                swap(West)
                tmp = v39
                v39 = v38
                v38 = tmp
                pos = 39
                dirty = True
            elif v37 > v38:
                move(West)
                move(West)
                move(North)
                move(North)
                move(North)
                move(North)
                swap(West)
                tmp = v38
                v38 = v37
                v37 = tmp
                pos = 38
                dirty = True
        elif pos == 39:
            if v39 > v47:
                best = 6 * (v39 - v47) - 35
                edge = 0
                if v31 > v39:
                    score = 6 * (v31 - v39) - 35
                    if score > best:
                        edge = 1
                        best = score
                if v38 > v39:
                    score = 6 * (v38 - v39) - 35
                    if score > best:
                        edge = 4
                        best = score
                if edge == 0:
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
                elif edge == 1:
                    swap(South)
                    tmp = v39
                    v39 = v31
                    v31 = tmp
                    pos = 39
                    dirty = True
                elif edge == 4:
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
            elif v31 > v39:
                best = 6 * (v31 - v39) - 35
                edge = 1
                if v38 > v39:
                    score = 6 * (v38 - v39) - 35
                    if score > best:
                        edge = 4
                        best = score
                if edge == 1:
                    swap(South)
                    tmp = v39
                    v39 = v31
                    v31 = tmp
                    pos = 39
                    dirty = True
                elif edge == 4:
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
            elif v38 > v39:
                swap(West)
                tmp = v39
                v39 = v38
                v38 = tmp
                pos = 39
                dirty = True
            elif v23 > v31:
                best = 6 * (v23 - v31) - 30
                edge = 2
                if v37 > v38:
                    score = 6 * (v37 - v38) - 30
                    if score > best:
                        edge = 3
                        best = score
                if v47 > v55:
                    score = 6 * (v47 - v55) - 30
                    if score > best:
                        edge = 5
                        best = score
                if edge == 2:
                    move(South)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
                elif edge == 3:
                    move(West)
                    swap(West)
                    tmp = v38
                    v38 = v37
                    v37 = tmp
                    pos = 38
                    dirty = True
                elif edge == 5:
                    move(North)
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
            elif v37 > v38:
                best = 6 * (v37 - v38) - 30
                edge = 3
                if v47 > v55:
                    score = 6 * (v47 - v55) - 30
                    if score > best:
                        edge = 5
                        best = score
                if edge == 3:
                    move(West)
                    swap(West)
                    tmp = v38
                    v38 = v37
                    v37 = tmp
                    pos = 38
                    dirty = True
                elif edge == 5:
                    move(North)
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
            elif v47 > v55:
                move(North)
                swap(North)
                tmp = v47
                v47 = v55
                v55 = tmp
                pos = 47
                dirty = True
        elif pos == 47:
            if v39 > v47:
                best = 6 * (v39 - v47) - 30
                edge = 0
                if v47 > v55:
                    score = 6 * (v47 - v55) - 30
                    if score > best:
                        edge = 5
                        best = score
                if edge == 0:
                    swap(South)
                    tmp = v47
                    v47 = v39
                    v39 = tmp
                    pos = 47
                    dirty = True
                elif edge == 5:
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
            elif v47 > v55:
                swap(North)
                tmp = v47
                v47 = v55
                v55 = tmp
                pos = 47
                dirty = True
            elif v31 > v39:
                best = 6 * (v31 - v39) - 35
                edge = 1
                if v38 > v39:
                    score = 6 * (v38 - v39) - 35
                    if score > best:
                        edge = 4
                        best = score
                if edge == 1:
                    move(South)
                    swap(South)
                    tmp = v39
                    v39 = v31
                    v31 = tmp
                    pos = 39
                    dirty = True
                elif edge == 4:
                    move(South)
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
            elif v38 > v39:
                move(South)
                swap(West)
                tmp = v39
                v39 = v38
                v38 = tmp
                pos = 39
                dirty = True
            elif v23 > v31:
                best = 6 * (v23 - v31) - 30
                edge = 2
                if v37 > v38:
                    score = 6 * (v37 - v38) - 30
                    if score > best:
                        edge = 3
                        best = score
                if edge == 2:
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
                elif edge == 3:
                    move(West)
                    move(South)
                    swap(West)
                    tmp = v38
                    v38 = v37
                    v37 = tmp
                    pos = 38
                    dirty = True
            elif v37 > v38:
                move(West)
                move(South)
                swap(West)
                tmp = v38
                v38 = v37
                v37 = tmp
                pos = 38
                dirty = True
        elif pos == 31:
            if v31 > v39:
                best = 6 * (v31 - v39) - 30
                edge = 1
                if v23 > v31:
                    score = 6 * (v23 - v31) - 30
                    if score > best:
                        edge = 2
                        best = score
                if edge == 1:
                    swap(North)
                    tmp = v31
                    v31 = v39
                    v39 = tmp
                    pos = 31
                    dirty = True
                elif edge == 2:
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
            elif v23 > v31:
                swap(South)
                tmp = v31
                v31 = v23
                v23 = tmp
                pos = 31
                dirty = True
            elif v39 > v47:
                best = 6 * (v39 - v47) - 35
                edge = 0
                if v38 > v39:
                    score = 6 * (v38 - v39) - 35
                    if score > best:
                        edge = 4
                        best = score
                if edge == 0:
                    move(North)
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
                elif edge == 4:
                    move(North)
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
            elif v38 > v39:
                move(North)
                swap(West)
                tmp = v39
                v39 = v38
                v38 = tmp
                pos = 39
                dirty = True
            elif v37 > v38:
                best = 6 * (v37 - v38) - 30
                edge = 3
                if v47 > v55:
                    score = 6 * (v47 - v55) - 30
                    if score > best:
                        edge = 5
                        best = score
                if edge == 3:
                    move(West)
                    move(North)
                    swap(West)
                    tmp = v38
                    v38 = v37
                    v37 = tmp
                    pos = 38
                    dirty = True
                elif edge == 5:
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
            elif v47 > v55:
                move(North)
                move(North)
                swap(North)
                tmp = v47
                v47 = v55
                v55 = tmp
                pos = 47
                dirty = True
        elif pos == 23:
            if v23 > v31:
                swap(North)
                tmp = v23
                v23 = v31
                v31 = tmp
                pos = 23
                dirty = True
            elif v31 > v39:
                move(North)
                swap(North)
                tmp = v31
                v31 = v39
                v39 = tmp
                pos = 31
                dirty = True
            elif v39 > v47:
                best = 6 * (v39 - v47) - 35
                edge = 0
                if v38 > v39:
                    score = 6 * (v38 - v39) - 35
                    if score > best:
                        edge = 4
                        best = score
                if edge == 0:
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
                elif edge == 4:
                    move(North)
                    move(North)
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
            elif v38 > v39:
                move(North)
                move(North)
                swap(West)
                tmp = v39
                v39 = v38
                v38 = tmp
                pos = 39
                dirty = True
            elif v37 > v38:
                best = 6 * (v37 - v38) - 30
                edge = 3
                if v47 > v55:
                    score = 6 * (v47 - v55) - 30
                    if score > best:
                        edge = 5
                        best = score
                if edge == 3:
                    move(West)
                    move(North)
                    move(North)
                    swap(West)
                    tmp = v38
                    v38 = v37
                    v37 = tmp
                    pos = 38
                    dirty = True
                elif edge == 5:
                    move(North)
                    move(North)
                    move(North)
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
            elif v47 > v55:
                move(North)
                move(North)
                move(North)
                swap(North)
                tmp = v47
                v47 = v55
                v55 = tmp
                pos = 47
                dirty = True
        elif pos == 37:
            if v37 > v38:
                swap(East)
                tmp = v37
                v37 = v38
                v38 = tmp
                pos = 37
                dirty = True
            elif v38 > v39:
                move(East)
                swap(East)
                tmp = v38
                v38 = v39
                v39 = tmp
                pos = 38
                dirty = True
            elif v39 > v47:
                best = 6 * (v39 - v47) - 35
                edge = 0
                if v31 > v39:
                    score = 6 * (v31 - v39) - 35
                    if score > best:
                        edge = 1
                        best = score
                if edge == 0:
                    move(East)
                    move(East)
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
                elif edge == 1:
                    move(East)
                    move(East)
                    swap(South)
                    tmp = v39
                    v39 = v31
                    v31 = tmp
                    pos = 39
                    dirty = True
            elif v31 > v39:
                move(East)
                move(East)
                swap(South)
                tmp = v39
                v39 = v31
                v31 = tmp
                pos = 39
                dirty = True
            elif v23 > v31:
                best = 6 * (v23 - v31) - 30
                edge = 2
                if v47 > v55:
                    score = 6 * (v47 - v55) - 30
                    if score > best:
                        edge = 5
                        best = score
                if edge == 2:
                    move(East)
                    move(East)
                    move(South)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
                elif edge == 5:
                    move(East)
                    move(East)
                    move(North)
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
            elif v47 > v55:
                move(East)
                move(East)
                move(North)
                swap(North)
                tmp = v47
                v47 = v55
                v55 = tmp
                pos = 47
                dirty = True
        elif pos == 38:
            if v37 > v38:
                best = 6 * (v37 - v38) - 30
                edge = 3
                if v38 > v39:
                    score = 6 * (v38 - v39) - 30
                    if score > best:
                        edge = 4
                        best = score
                if edge == 3:
                    swap(West)
                    tmp = v38
                    v38 = v37
                    v37 = tmp
                    pos = 38
                    dirty = True
                elif edge == 4:
                    swap(East)
                    tmp = v38
                    v38 = v39
                    v39 = tmp
                    pos = 38
                    dirty = True
            elif v38 > v39:
                swap(East)
                tmp = v38
                v38 = v39
                v39 = tmp
                pos = 38
                dirty = True
            elif v39 > v47:
                best = 6 * (v39 - v47) - 35
                edge = 0
                if v31 > v39:
                    score = 6 * (v31 - v39) - 35
                    if score > best:
                        edge = 1
                        best = score
                if edge == 0:
                    move(East)
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    pos = 39
                    dirty = True
                elif edge == 1:
                    move(East)
                    swap(South)
                    tmp = v39
                    v39 = v31
                    v31 = tmp
                    pos = 39
                    dirty = True
            elif v31 > v39:
                move(East)
                swap(South)
                tmp = v39
                v39 = v31
                v31 = tmp
                pos = 39
                dirty = True
            elif v23 > v31:
                best = 6 * (v23 - v31) - 30
                edge = 2
                if v47 > v55:
                    score = 6 * (v47 - v55) - 30
                    if score > best:
                        edge = 5
                        best = score
                if edge == 2:
                    move(East)
                    move(South)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
                elif edge == 5:
                    move(East)
                    move(North)
                    swap(North)
                    tmp = v47
                    v47 = v55
                    v55 = tmp
                    pos = 47
                    dirty = True
            elif v47 > v55:
                move(East)
                move(North)
                swap(North)
                tmp = v47
                v47 = v55
                v55 = tmp
                pos = 47
                dirty = True
        elif pos == 55:
            if v47 > v55:
                swap(South)
                tmp = v55
                v55 = v47
                v47 = tmp
                pos = 55
                dirty = True
            elif v39 > v47:
                move(South)
                swap(South)
                tmp = v47
                v47 = v39
                v39 = tmp
                pos = 47
                dirty = True
            elif v31 > v39:
                best = 6 * (v31 - v39) - 35
                edge = 1
                if v38 > v39:
                    score = 6 * (v38 - v39) - 35
                    if score > best:
                        edge = 4
                        best = score
                if edge == 1:
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v39
                    v39 = v31
                    v31 = tmp
                    pos = 39
                    dirty = True
                elif edge == 4:
                    move(South)
                    move(South)
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                    dirty = True
            elif v38 > v39:
                move(South)
                move(South)
                swap(West)
                tmp = v39
                v39 = v38
                v38 = tmp
                pos = 39
                dirty = True
            elif v23 > v31:
                best = 6 * (v23 - v31) - 30
                edge = 2
                if v37 > v38:
                    score = 6 * (v37 - v38) - 30
                    if score > best:
                        edge = 3
                        best = score
                if edge == 2:
                    move(South)
                    move(South)
                    move(South)
                    swap(South)
                    tmp = v31
                    v31 = v23
                    v23 = tmp
                    pos = 31
                    dirty = True
                elif edge == 3:
                    move(West)
                    move(South)
                    move(South)
                    swap(West)
                    tmp = v38
                    v38 = v37
                    v37 = tmp
                    pos = 38
                    dirty = True
            elif v37 > v38:
                move(West)
                move(South)
                move(South)
                swap(West)
                tmp = v38
                v38 = v37
                v37 = tmp
                pos = 38
                dirty = True
    if pos == 8:
        move(East)
        move(East)
        move(East)
        move(East)
        move(South)
    elif pos == 24:
        move(East)
        move(East)
        move(East)
        move(East)
        move(South)
        move(South)
        move(South)
    elif pos == 25:
        move(East)
        move(East)
        move(East)
        move(South)
        move(South)
        move(South)
    elif pos == 32:
        move(East)
        move(East)
        move(East)
        move(East)
        move(North)
        move(North)
        move(North)
        move(North)
    elif pos == 16:
        move(East)
        move(East)
        move(East)
        move(East)
        move(South)
        move(South)
    elif pos == 17:
        move(East)
        move(East)
        move(East)
        move(South)
        move(South)
    elif pos == 18:
        move(East)
        move(East)
        move(South)
        move(South)
    elif pos == 0:
        move(East)
        move(East)
        move(East)
        move(East)
    elif pos == 39:
        move(West)
        move(West)
        move(West)
        move(North)
        move(North)
        move(North)
        move(North)
    elif pos == 47:
        move(West)
        move(West)
        move(West)
        move(North)
        move(North)
        move(North)
    elif pos == 31:
        move(West)
        move(West)
        move(West)
        move(South)
        move(South)
        move(South)
    elif pos == 23:
        move(West)
        move(West)
        move(West)
        move(South)
        move(South)
    elif pos == 37:
        move(West)
        move(North)
        move(North)
        move(North)
        move(North)
    elif pos == 38:
        move(West)
        move(West)
        move(North)
        move(North)
        move(North)
        move(North)
    elif pos == 55:
        move(West)
        move(West)
        move(West)
        move(North)
        move(North)
    plant(Entities.Cactus)
    use_item(Items.Fertilizer, 1)
    v4 = measure()
    again = True
    while again:
        best = 0
        edge = -1
        score = v3 - v4
        if score > best:
            best = score
            edge = 3
        score = v4 - v5
        if score > best:
            best = score
            edge = 5
        if edge == 3:
            swap(West)
            tmp = v4
            v4 = v3
            v3 = tmp
        elif edge == 5:
            swap(East)
            tmp = v4
            v4 = v5
            v5 = tmp
        else:
            again = False
    pos = 4
    dirty = True
    while dirty:
        dirty = False
        if pos == 4:
            if v3 > v4:
                best = 6 * (v3 - v4) - 0
                edge = 0
                if v4 > v5:
                    score = 6 * (v4 - v5) - 0
                    if score > best:
                        edge = 6
                        best = score
                if edge == 0:
                    swap(West)
                    tmp = v4
                    v4 = v3
                    v3 = tmp
                    pos = 4
                    dirty = True
                elif edge == 6:
                    swap(East)
                    tmp = v4
                    v4 = v5
                    v5 = tmp
                    pos = 4
                    dirty = True
            elif v4 > v5:
                swap(East)
                tmp = v4
                v4 = v5
                v5 = tmp
                pos = 4
                dirty = True
            elif v5 > v6:
                best = 6 * (v5 - v6) - 0
                edge = 1
                if v5 > v13:
                    score = 6 * (v5 - v13) - 0
                    if score > best:
                        edge = 2
                        best = score
                if edge == 1:
                    move(East)
                    swap(East)
                    tmp = v5
                    v5 = v6
                    v6 = tmp
                    pos = 5
                    dirty = True
                elif edge == 2:
                    move(East)
                    swap(North)
                    tmp = v5
                    v5 = v13
                    v13 = tmp
                    pos = 5
                    dirty = True
            elif v5 > v13:
                move(East)
                swap(North)
                tmp = v5
                v5 = v13
                v13 = tmp
                pos = 5
                dirty = True
            elif v6 > v14:
                best = 6 * (v6 - v14) - 0
                edge = 3
                if v13 > v14:
                    score = 6 * (v13 - v14) - 0
                    if score > best:
                        edge = 4
                        best = score
                if v13 > v21:
                    score = 6 * (v13 - v21) - 0
                    if score > best:
                        edge = 5
                        best = score
                if edge == 3:
                    move(East)
                    move(East)
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
                elif edge == 4:
                    move(East)
                    move(North)
                    swap(East)
                    tmp = v13
                    v13 = v14
                    v14 = tmp
                    pos = 13
                    dirty = True
                elif edge == 5:
                    move(East)
                    move(North)
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
            elif v13 > v14:
                best = 6 * (v13 - v14) - 0
                edge = 4
                if v13 > v21:
                    score = 6 * (v13 - v21) - 0
                    if score > best:
                        edge = 5
                        best = score
                if edge == 4:
                    move(East)
                    move(North)
                    swap(East)
                    tmp = v13
                    v13 = v14
                    v14 = tmp
                    pos = 13
                    dirty = True
                elif edge == 5:
                    move(East)
                    move(North)
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
            elif v13 > v21:
                move(East)
                move(North)
                swap(North)
                tmp = v13
                v13 = v21
                v21 = tmp
                pos = 13
                dirty = True
        elif pos == 3:
            if v3 > v4:
                swap(East)
                tmp = v3
                v3 = v4
                v4 = tmp
                pos = 3
                dirty = True
            elif v4 > v5:
                move(East)
                swap(East)
                tmp = v4
                v4 = v5
                v5 = tmp
                pos = 4
                dirty = True
            elif v5 > v6:
                best = 6 * (v5 - v6) - 0
                edge = 1
                if v5 > v13:
                    score = 6 * (v5 - v13) - 0
                    if score > best:
                        edge = 2
                        best = score
                if edge == 1:
                    move(East)
                    move(East)
                    swap(East)
                    tmp = v5
                    v5 = v6
                    v6 = tmp
                    pos = 5
                    dirty = True
                elif edge == 2:
                    move(East)
                    move(East)
                    swap(North)
                    tmp = v5
                    v5 = v13
                    v13 = tmp
                    pos = 5
                    dirty = True
            elif v5 > v13:
                move(East)
                move(East)
                swap(North)
                tmp = v5
                v5 = v13
                v13 = tmp
                pos = 5
                dirty = True
            elif v6 > v14:
                best = 6 * (v6 - v14) - 0
                edge = 3
                if v13 > v14:
                    score = 6 * (v13 - v14) - 0
                    if score > best:
                        edge = 4
                        best = score
                if v13 > v21:
                    score = 6 * (v13 - v21) - 0
                    if score > best:
                        edge = 5
                        best = score
                if edge == 3:
                    move(East)
                    move(East)
                    move(East)
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
                elif edge == 4:
                    move(East)
                    move(East)
                    move(North)
                    swap(East)
                    tmp = v13
                    v13 = v14
                    v14 = tmp
                    pos = 13
                    dirty = True
                elif edge == 5:
                    move(East)
                    move(East)
                    move(North)
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
            elif v13 > v14:
                best = 6 * (v13 - v14) - 0
                edge = 4
                if v13 > v21:
                    score = 6 * (v13 - v21) - 0
                    if score > best:
                        edge = 5
                        best = score
                if edge == 4:
                    move(East)
                    move(East)
                    move(North)
                    swap(East)
                    tmp = v13
                    v13 = v14
                    v14 = tmp
                    pos = 13
                    dirty = True
                elif edge == 5:
                    move(East)
                    move(East)
                    move(North)
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
            elif v13 > v21:
                move(East)
                move(East)
                move(North)
                swap(North)
                tmp = v13
                v13 = v21
                v21 = tmp
                pos = 13
                dirty = True
        elif pos == 5:
            if v5 > v6:
                best = 6 * (v5 - v6) - 0
                edge = 1
                if v5 > v13:
                    score = 6 * (v5 - v13) - 0
                    if score > best:
                        edge = 2
                        best = score
                if v4 > v5:
                    score = 6 * (v4 - v5) - 0
                    if score > best:
                        edge = 6
                        best = score
                if edge == 1:
                    swap(East)
                    tmp = v5
                    v5 = v6
                    v6 = tmp
                    pos = 5
                    dirty = True
                elif edge == 2:
                    swap(North)
                    tmp = v5
                    v5 = v13
                    v13 = tmp
                    pos = 5
                    dirty = True
                elif edge == 6:
                    swap(West)
                    tmp = v5
                    v5 = v4
                    v4 = tmp
                    pos = 5
                    dirty = True
            elif v5 > v13:
                best = 6 * (v5 - v13) - 0
                edge = 2
                if v4 > v5:
                    score = 6 * (v4 - v5) - 0
                    if score > best:
                        edge = 6
                        best = score
                if edge == 2:
                    swap(North)
                    tmp = v5
                    v5 = v13
                    v13 = tmp
                    pos = 5
                    dirty = True
                elif edge == 6:
                    swap(West)
                    tmp = v5
                    v5 = v4
                    v4 = tmp
                    pos = 5
                    dirty = True
            elif v4 > v5:
                swap(West)
                tmp = v5
                v5 = v4
                v4 = tmp
                pos = 5
                dirty = True
            elif v3 > v4:
                best = 6 * (v3 - v4) - 0
                edge = 0
                if v6 > v14:
                    score = 6 * (v6 - v14) - 0
                    if score > best:
                        edge = 3
                        best = score
                if v13 > v14:
                    score = 6 * (v13 - v14) - 0
                    if score > best:
                        edge = 4
                        best = score
                if v13 > v21:
                    score = 6 * (v13 - v21) - 0
                    if score > best:
                        edge = 5
                        best = score
                if edge == 0:
                    move(West)
                    swap(West)
                    tmp = v4
                    v4 = v3
                    v3 = tmp
                    pos = 4
                    dirty = True
                elif edge == 3:
                    move(East)
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
                elif edge == 4:
                    move(North)
                    swap(East)
                    tmp = v13
                    v13 = v14
                    v14 = tmp
                    pos = 13
                    dirty = True
                elif edge == 5:
                    move(North)
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
            elif v6 > v14:
                best = 6 * (v6 - v14) - 0
                edge = 3
                if v13 > v14:
                    score = 6 * (v13 - v14) - 0
                    if score > best:
                        edge = 4
                        best = score
                if v13 > v21:
                    score = 6 * (v13 - v21) - 0
                    if score > best:
                        edge = 5
                        best = score
                if edge == 3:
                    move(East)
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
                elif edge == 4:
                    move(North)
                    swap(East)
                    tmp = v13
                    v13 = v14
                    v14 = tmp
                    pos = 13
                    dirty = True
                elif edge == 5:
                    move(North)
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
            elif v13 > v14:
                best = 6 * (v13 - v14) - 0
                edge = 4
                if v13 > v21:
                    score = 6 * (v13 - v21) - 0
                    if score > best:
                        edge = 5
                        best = score
                if edge == 4:
                    move(North)
                    swap(East)
                    tmp = v13
                    v13 = v14
                    v14 = tmp
                    pos = 13
                    dirty = True
                elif edge == 5:
                    move(North)
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
            elif v13 > v21:
                move(North)
                swap(North)
                tmp = v13
                v13 = v21
                v21 = tmp
                pos = 13
                dirty = True
        elif pos == 6:
            if v5 > v6:
                best = 6 * (v5 - v6) - 0
                edge = 1
                if v6 > v14:
                    score = 6 * (v6 - v14) - 0
                    if score > best:
                        edge = 3
                        best = score
                if edge == 1:
                    swap(West)
                    tmp = v6
                    v6 = v5
                    v5 = tmp
                    pos = 6
                    dirty = True
                elif edge == 3:
                    swap(North)
                    tmp = v6
                    v6 = v14
                    v14 = tmp
                    pos = 6
                    dirty = True
            elif v6 > v14:
                swap(North)
                tmp = v6
                v6 = v14
                v14 = tmp
                pos = 6
                dirty = True
            elif v5 > v13:
                best = 6 * (v5 - v13) - 0
                edge = 2
                if v13 > v14:
                    score = 6 * (v13 - v14) - 0
                    if score > best:
                        edge = 4
                        best = score
                if v4 > v5:
                    score = 6 * (v4 - v5) - 0
                    if score > best:
                        edge = 6
                        best = score
                if edge == 2:
                    move(West)
                    swap(North)
                    tmp = v5
                    v5 = v13
                    v13 = tmp
                    pos = 5
                    dirty = True
                elif edge == 4:
                    move(North)
                    swap(West)
                    tmp = v14
                    v14 = v13
                    v13 = tmp
                    pos = 14
                    dirty = True
                elif edge == 6:
                    move(West)
                    swap(West)
                    tmp = v5
                    v5 = v4
                    v4 = tmp
                    pos = 5
                    dirty = True
            elif v13 > v14:
                best = 6 * (v13 - v14) - 0
                edge = 4
                if v4 > v5:
                    score = 6 * (v4 - v5) - 0
                    if score > best:
                        edge = 6
                        best = score
                if edge == 4:
                    move(North)
                    swap(West)
                    tmp = v14
                    v14 = v13
                    v13 = tmp
                    pos = 14
                    dirty = True
                elif edge == 6:
                    move(West)
                    swap(West)
                    tmp = v5
                    v5 = v4
                    v4 = tmp
                    pos = 5
                    dirty = True
            elif v4 > v5:
                move(West)
                swap(West)
                tmp = v5
                v5 = v4
                v4 = tmp
                pos = 5
                dirty = True
            elif v3 > v4:
                best = 6 * (v3 - v4) - 0
                edge = 0
                if v13 > v21:
                    score = 6 * (v13 - v21) - 0
                    if score > best:
                        edge = 5
                        best = score
                if edge == 0:
                    move(West)
                    move(West)
                    swap(West)
                    tmp = v4
                    v4 = v3
                    v3 = tmp
                    pos = 4
                    dirty = True
                elif edge == 5:
                    move(West)
                    move(North)
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
            elif v13 > v21:
                move(West)
                move(North)
                swap(North)
                tmp = v13
                v13 = v21
                v21 = tmp
                pos = 13
                dirty = True
        elif pos == 13:
            if v5 > v13:
                best = 6 * (v5 - v13) - 0
                edge = 2
                if v13 > v14:
                    score = 6 * (v13 - v14) - 0
                    if score > best:
                        edge = 4
                        best = score
                if v13 > v21:
                    score = 6 * (v13 - v21) - 0
                    if score > best:
                        edge = 5
                        best = score
                if edge == 2:
                    swap(South)
                    tmp = v13
                    v13 = v5
                    v5 = tmp
                    pos = 13
                    dirty = True
                elif edge == 4:
                    swap(East)
                    tmp = v13
                    v13 = v14
                    v14 = tmp
                    pos = 13
                    dirty = True
                elif edge == 5:
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
            elif v13 > v14:
                best = 6 * (v13 - v14) - 0
                edge = 4
                if v13 > v21:
                    score = 6 * (v13 - v21) - 0
                    if score > best:
                        edge = 5
                        best = score
                if edge == 4:
                    swap(East)
                    tmp = v13
                    v13 = v14
                    v14 = tmp
                    pos = 13
                    dirty = True
                elif edge == 5:
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
            elif v13 > v21:
                swap(North)
                tmp = v13
                v13 = v21
                v21 = tmp
                pos = 13
                dirty = True
            elif v5 > v6:
                best = 6 * (v5 - v6) - 0
                edge = 1
                if v6 > v14:
                    score = 6 * (v6 - v14) - 0
                    if score > best:
                        edge = 3
                        best = score
                if v4 > v5:
                    score = 6 * (v4 - v5) - 0
                    if score > best:
                        edge = 6
                        best = score
                if edge == 1:
                    move(South)
                    swap(East)
                    tmp = v5
                    v5 = v6
                    v6 = tmp
                    pos = 5
                    dirty = True
                elif edge == 3:
                    move(East)
                    swap(South)
                    tmp = v14
                    v14 = v6
                    v6 = tmp
                    pos = 14
                    dirty = True
                elif edge == 6:
                    move(South)
                    swap(West)
                    tmp = v5
                    v5 = v4
                    v4 = tmp
                    pos = 5
                    dirty = True
            elif v6 > v14:
                best = 6 * (v6 - v14) - 0
                edge = 3
                if v4 > v5:
                    score = 6 * (v4 - v5) - 0
                    if score > best:
                        edge = 6
                        best = score
                if edge == 3:
                    move(East)
                    swap(South)
                    tmp = v14
                    v14 = v6
                    v6 = tmp
                    pos = 14
                    dirty = True
                elif edge == 6:
                    move(South)
                    swap(West)
                    tmp = v5
                    v5 = v4
                    v4 = tmp
                    pos = 5
                    dirty = True
            elif v4 > v5:
                move(South)
                swap(West)
                tmp = v5
                v5 = v4
                v4 = tmp
                pos = 5
                dirty = True
            elif v3 > v4:
                move(West)
                move(South)
                swap(West)
                tmp = v4
                v4 = v3
                v3 = tmp
                pos = 4
                dirty = True
        elif pos == 14:
            if v6 > v14:
                best = 6 * (v6 - v14) - 0
                edge = 3
                if v13 > v14:
                    score = 6 * (v13 - v14) - 0
                    if score > best:
                        edge = 4
                        best = score
                if edge == 3:
                    swap(South)
                    tmp = v14
                    v14 = v6
                    v6 = tmp
                    pos = 14
                    dirty = True
                elif edge == 4:
                    swap(West)
                    tmp = v14
                    v14 = v13
                    v13 = tmp
                    pos = 14
                    dirty = True
            elif v13 > v14:
                swap(West)
                tmp = v14
                v14 = v13
                v13 = tmp
                pos = 14
                dirty = True
            elif v5 > v6:
                best = 6 * (v5 - v6) - 0
                edge = 1
                if v5 > v13:
                    score = 6 * (v5 - v13) - 0
                    if score > best:
                        edge = 2
                        best = score
                if v13 > v21:
                    score = 6 * (v13 - v21) - 0
                    if score > best:
                        edge = 5
                        best = score
                if edge == 1:
                    move(South)
                    swap(West)
                    tmp = v6
                    v6 = v5
                    v5 = tmp
                    pos = 6
                    dirty = True
                elif edge == 2:
                    move(West)
                    swap(South)
                    tmp = v13
                    v13 = v5
                    v5 = tmp
                    pos = 13
                    dirty = True
                elif edge == 5:
                    move(West)
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
            elif v5 > v13:
                best = 6 * (v5 - v13) - 0
                edge = 2
                if v13 > v21:
                    score = 6 * (v13 - v21) - 0
                    if score > best:
                        edge = 5
                        best = score
                if edge == 2:
                    move(West)
                    swap(South)
                    tmp = v13
                    v13 = v5
                    v5 = tmp
                    pos = 13
                    dirty = True
                elif edge == 5:
                    move(West)
                    swap(North)
                    tmp = v13
                    v13 = v21
                    v21 = tmp
                    pos = 13
                    dirty = True
            elif v13 > v21:
                move(West)
                swap(North)
                tmp = v13
                v13 = v21
                v21 = tmp
                pos = 13
                dirty = True
            elif v4 > v5:
                move(West)
                move(South)
                swap(West)
                tmp = v5
                v5 = v4
                v4 = tmp
                pos = 5
                dirty = True
            elif v3 > v4:
                move(West)
                move(West)
                move(South)
                swap(West)
                tmp = v4
                v4 = v3
                v3 = tmp
                pos = 4
                dirty = True
        elif pos == 21:
            if v13 > v21:
                swap(South)
                tmp = v21
                v21 = v13
                v13 = tmp
                pos = 21
                dirty = True
            elif v5 > v13:
                best = 6 * (v5 - v13) - 0
                edge = 2
                if v13 > v14:
                    score = 6 * (v13 - v14) - 0
                    if score > best:
                        edge = 4
                        best = score
                if edge == 2:
                    move(South)
                    swap(South)
                    tmp = v13
                    v13 = v5
                    v5 = tmp
                    pos = 13
                    dirty = True
                elif edge == 4:
                    move(South)
                    swap(East)
                    tmp = v13
                    v13 = v14
                    v14 = tmp
                    pos = 13
                    dirty = True
            elif v13 > v14:
                move(South)
                swap(East)
                tmp = v13
                v13 = v14
                v14 = tmp
                pos = 13
                dirty = True
            elif v5 > v6:
                best = 6 * (v5 - v6) - 0
                edge = 1
                if v6 > v14:
                    score = 6 * (v6 - v14) - 0
                    if score > best:
                        edge = 3
                        best = score
                if v4 > v5:
                    score = 6 * (v4 - v5) - 0
                    if score > best:
                        edge = 6
                        best = score
                if edge == 1:
                    move(South)
                    move(South)
                    swap(East)
                    tmp = v5
                    v5 = v6
                    v6 = tmp
                    pos = 5
                    dirty = True
                elif edge == 3:
                    move(East)
                    move(South)
                    swap(South)
                    tmp = v14
                    v14 = v6
                    v6 = tmp
                    pos = 14
                    dirty = True
                elif edge == 6:
                    move(South)
                    move(South)
                    swap(West)
                    tmp = v5
                    v5 = v4
                    v4 = tmp
                    pos = 5
                    dirty = True
            elif v6 > v14:
                best = 6 * (v6 - v14) - 0
                edge = 3
                if v4 > v5:
                    score = 6 * (v4 - v5) - 0
                    if score > best:
                        edge = 6
                        best = score
                if edge == 3:
                    move(East)
                    move(South)
                    swap(South)
                    tmp = v14
                    v14 = v6
                    v6 = tmp
                    pos = 14
                    dirty = True
                elif edge == 6:
                    move(South)
                    move(South)
                    swap(West)
                    tmp = v5
                    v5 = v4
                    v4 = tmp
                    pos = 5
                    dirty = True
            elif v4 > v5:
                move(South)
                move(South)
                swap(West)
                tmp = v5
                v5 = v4
                v4 = tmp
                pos = 5
                dirty = True
            elif v3 > v4:
                move(West)
                move(South)
                move(South)
                swap(West)
                tmp = v4
                v4 = v3
                v3 = tmp
                pos = 4
                dirty = True
    while get_time() < deadline:
        q = 0
    harvest()


if __name__ == "__main__":
    lb_cactus_single()
