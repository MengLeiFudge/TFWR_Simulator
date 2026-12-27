from __builtins__ import *
# 完整轮时间：0:11.095（2026-12-27 v12 二叉分发/无乘评分/确定性成熟窗收紧，Rust 500 种子 500/500 全胜 -0.0458s 均值 11.095s，C# 4 种子 4/4 -0.0448s，每轮 131792 Cactus）。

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
    if v48 > v49:
        edge = 0
        if v49 > v57:
            if v49 - v57 > v48 - v49:
                edge = 1
        if edge:
            swap(North)
            tmp = v49
            v49 = v57
            v57 = tmp
            if v48 > v49:
                swap(West)
                tmp = v49
                v49 = v48
                v48 = tmp
                if v49 > v57:
                    swap(North)
                    tmp = v49
                    v49 = v57
                    v57 = tmp
        else:
            swap(West)
            tmp = v49
            v49 = v48
            v48 = tmp
            if v49 > v57:
                swap(North)
                tmp = v49
                v49 = v57
                v57 = tmp
                if v48 > v49:
                    swap(West)
                    tmp = v49
                    v49 = v48
                    v48 = tmp
    elif v49 > v57:
        swap(North)
        tmp = v49
        v49 = v57
        v57 = tmp
        if v48 > v49:
            swap(West)
            tmp = v49
            v49 = v48
            v48 = tmp
            if v49 > v57:
                swap(North)
                tmp = v49
                v49 = v57
                v57 = tmp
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
    if v0 > v8:
        edge = 0
        if v8 > v16:
            if v8 - v16 > v0 - v8:
                edge = 1
        if edge:
            swap(North)
            tmp = v8
            v8 = v16
            v16 = tmp
            if v0 > v8:
                swap(South)
                tmp = v8
                v8 = v0
                v0 = tmp
                if v8 > v16:
                    swap(North)
                    tmp = v8
                    v8 = v16
                    v16 = tmp
        else:
            swap(South)
            tmp = v8
            v8 = v0
            v0 = tmp
            if v8 > v16:
                swap(North)
                tmp = v8
                v8 = v16
                v16 = tmp
                if v0 > v8:
                    swap(South)
                    tmp = v8
                    v8 = v0
                    v0 = tmp
    elif v8 > v16:
        swap(North)
        tmp = v8
        v8 = v16
        v16 = tmp
        if v0 > v8:
            swap(South)
            tmp = v8
            v8 = v0
            v0 = tmp
            if v8 > v16:
                swap(North)
                tmp = v8
                v8 = v16
                v16 = tmp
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
    if v57 > v58:
        edge = 0
        if v58 > v59:
            if v58 - v59 > v57 - v58:
                edge = 1
        if edge:
            swap(East)
            tmp = v58
            v58 = v59
            v59 = tmp
            if v57 > v58:
                swap(West)
                tmp = v58
                v58 = v57
                v57 = tmp
                if v58 > v59:
                    swap(East)
                    tmp = v58
                    v58 = v59
                    v59 = tmp
        else:
            swap(West)
            tmp = v58
            v58 = v57
            v57 = tmp
            if v58 > v59:
                swap(East)
                tmp = v58
                v58 = v59
                v59 = tmp
                if v57 > v58:
                    swap(West)
                    tmp = v58
                    v58 = v57
                    v57 = tmp
    elif v58 > v59:
        swap(East)
        tmp = v58
        v58 = v59
        v59 = tmp
        if v57 > v58:
            swap(West)
            tmp = v58
            v58 = v57
            v57 = tmp
            if v58 > v59:
                swap(East)
                tmp = v58
                v58 = v59
                v59 = tmp
    if v57 > v58:
        edge = 0
        if v58 > v59:
            if v58 - v59 > v57 - v58:
                edge = 1
        if edge:
            swap(East)
            tmp = v58
            v58 = v59
            v59 = tmp
            pos = 58
            more = True
        else:
            swap(West)
            tmp = v58
            v58 = v57
            v57 = tmp
            pos = 58
            more = True
    elif v58 > v59:
        swap(East)
        tmp = v58
        v58 = v59
        v59 = tmp
        pos = 58
        more = True
    elif v56 > v57:
        edge = 0
        if v49 > v57:
            if v49 - v57 > v56 - v57:
                edge = 1
        if edge:
            move(West)
            swap(South)
            tmp = v57
            v57 = v49
            v49 = tmp
            pos = 57
            more = True
        else:
            move(West)
            swap(West)
            tmp = v57
            v57 = v56
            v56 = tmp
            pos = 57
            more = True
    elif v49 > v57:
        move(West)
        swap(South)
        tmp = v57
        v57 = v49
        v49 = tmp
        pos = 57
        more = True
    elif v48 > v49:
        best = v48 - v49
        edge = 2
        if v48 > v56:
            score = v48 - v56 + 1.67
            if score > best:
                best = score
                edge = 3
        if v41 > v49:
            if v41 - v49 > best:
                edge = 5
        if edge == 2:
            move(West)
            move(South)
            swap(West)
            tmp = v49
            v49 = v48
            v48 = tmp
            pos = 49
            more = True
        elif edge == 3:
            move(West)
            move(West)
            swap(South)
            tmp = v56
            v56 = v48
            v48 = tmp
            pos = 56
            more = True
        else:
            move(West)
            move(South)
            swap(South)
            tmp = v49
            v49 = v41
            v41 = tmp
            pos = 49
            more = True
    elif v48 > v56:
        edge = 0
        if v41 > v49:
            if v41 - v49 - 1.67 > v48 - v56:
                edge = 1
        if edge:
            move(West)
            move(South)
            swap(South)
            tmp = v49
            v49 = v41
            v41 = tmp
            pos = 49
            more = True
        else:
            move(West)
            move(West)
            swap(South)
            tmp = v56
            v56 = v48
            v48 = tmp
            pos = 56
            more = True
    elif v41 > v49:
        move(West)
        move(South)
        swap(South)
        tmp = v49
        v49 = v41
        v41 = tmp
        pos = 49
        more = True
    else:
        pos = 58
        more = False
    if more:
        while True:
            if pos < 56:
                if pos == 41:
                    if v41 > v49:
                        swap(North)
                        tmp = v41
                        v41 = v49
                        v49 = tmp
                    elif v48 > v49:
                        if v49 > v57:
                            if v49 - v57 > v48 - v49:
                                move(North)
                                swap(North)
                                tmp = v49
                                v49 = v57
                                v57 = tmp
                                pos = 49
                                continue
                        move(North)
                        swap(West)
                        tmp = v49
                        v49 = v48
                        v48 = tmp
                        pos = 49
                    elif v49 > v57:
                        move(North)
                        swap(North)
                        tmp = v49
                        v49 = v57
                        v57 = tmp
                        pos = 49
                    elif v57 > v58:
                        if v56 > v57:
                            best = v57 - v58
                            edge = 0
                            score = v56 - v57
                            if score > best:
                                best = score
                                edge = 1
                            if v48 > v56:
                                if v48 - v56 > best:
                                    edge = 3
                            if edge == 1:
                                move(North)
                                move(North)
                                swap(West)
                                tmp = v57
                                v57 = v56
                                v56 = tmp
                                pos = 57
                                continue
                            elif edge == 3:
                                move(West)
                                move(North)
                                swap(North)
                                tmp = v48
                                v48 = v56
                                v56 = tmp
                                pos = 48
                                continue
                        elif v48 > v56:
                            if v48 - v56 > v57 - v58:
                                move(West)
                                move(North)
                                swap(North)
                                tmp = v48
                                v48 = v56
                                v56 = tmp
                                pos = 48
                                continue
                        move(North)
                        move(North)
                        swap(East)
                        tmp = v57
                        v57 = v58
                        v58 = tmp
                        pos = 57
                    elif v56 > v57:
                        if v48 > v56:
                            if v48 - v56 > v56 - v57:
                                move(West)
                                move(North)
                                swap(North)
                                tmp = v48
                                v48 = v56
                                v56 = tmp
                                pos = 48
                                continue
                        move(North)
                        move(North)
                        swap(West)
                        tmp = v57
                        v57 = v56
                        v56 = tmp
                        pos = 57
                    elif v48 > v56:
                        move(West)
                        move(North)
                        swap(North)
                        tmp = v48
                        v48 = v56
                        v56 = tmp
                        pos = 48
                    elif v58 > v59:
                        move(East)
                        move(North)
                        move(North)
                        swap(East)
                        tmp = v58
                        v58 = v59
                        v59 = tmp
                        pos = 58
                    else:
                        break
                elif pos == 48:
                    if v48 > v49:
                        if v48 > v56:
                            if v48 - v56 > v48 - v49:
                                swap(North)
                                tmp = v48
                                v48 = v56
                                v56 = tmp
                                continue
                        swap(East)
                        tmp = v48
                        v48 = v49
                        v49 = tmp
                    elif v48 > v56:
                        swap(North)
                        tmp = v48
                        v48 = v56
                        v56 = tmp
                    elif v56 > v57:
                        if v49 > v57:
                            best = v56 - v57
                            edge = 1
                            score = v49 - v57 - 1.67
                            if score > best:
                                best = score
                                edge = 4
                            if v41 > v49:
                                if v41 - v49 - 1.67 > best:
                                    edge = 5
                            if edge == 4:
                                move(East)
                                swap(North)
                                tmp = v49
                                v49 = v57
                                v57 = tmp
                                pos = 49
                                continue
                            elif edge == 5:
                                move(East)
                                swap(South)
                                tmp = v49
                                v49 = v41
                                v41 = tmp
                                pos = 49
                                continue
                        elif v41 > v49:
                            if v41 - v49 - 1.67 > v56 - v57:
                                move(East)
                                swap(South)
                                tmp = v49
                                v49 = v41
                                v41 = tmp
                                pos = 49
                                continue
                        move(North)
                        swap(East)
                        tmp = v56
                        v56 = v57
                        v57 = tmp
                        pos = 56
                    elif v49 > v57:
                        if v41 > v49:
                            if v41 - v49 > v49 - v57:
                                move(East)
                                swap(South)
                                tmp = v49
                                v49 = v41
                                v41 = tmp
                                pos = 49
                                continue
                        move(East)
                        swap(North)
                        tmp = v49
                        v49 = v57
                        v57 = tmp
                        pos = 49
                    elif v41 > v49:
                        move(East)
                        swap(South)
                        tmp = v49
                        v49 = v41
                        v41 = tmp
                        pos = 49
                    elif v57 > v58:
                        move(East)
                        move(North)
                        swap(East)
                        tmp = v57
                        v57 = v58
                        v58 = tmp
                        pos = 57
                    elif v58 > v59:
                        move(East)
                        move(East)
                        move(North)
                        swap(East)
                        tmp = v58
                        v58 = v59
                        v59 = tmp
                        pos = 58
                    else:
                        break
                else:
                    if v48 > v49:
                        if v49 > v57:
                            best = v48 - v49
                            edge = 2
                            score = v49 - v57
                            if score > best:
                                best = score
                                edge = 4
                            if v41 > v49:
                                if v41 - v49 > best:
                                    edge = 5
                            if edge == 4:
                                swap(North)
                                tmp = v49
                                v49 = v57
                                v57 = tmp
                                continue
                            elif edge == 5:
                                swap(South)
                                tmp = v49
                                v49 = v41
                                v41 = tmp
                                continue
                        elif v41 > v49:
                            if v41 - v49 > v48 - v49:
                                swap(South)
                                tmp = v49
                                v49 = v41
                                v41 = tmp
                                continue
                        swap(West)
                        tmp = v49
                        v49 = v48
                        v48 = tmp
                    elif v49 > v57:
                        if v41 > v49:
                            if v41 - v49 > v49 - v57:
                                swap(South)
                                tmp = v49
                                v49 = v41
                                v41 = tmp
                                continue
                        swap(North)
                        tmp = v49
                        v49 = v57
                        v57 = tmp
                    elif v41 > v49:
                        swap(South)
                        tmp = v49
                        v49 = v41
                        v41 = tmp
                    elif v57 > v58:
                        if v56 > v57:
                            best = v57 - v58
                            edge = 0
                            score = v56 - v57
                            if score > best:
                                best = score
                                edge = 1
                            if v48 > v56:
                                if v48 - v56 > best:
                                    edge = 3
                            if edge == 1:
                                move(North)
                                swap(West)
                                tmp = v57
                                v57 = v56
                                v56 = tmp
                                pos = 57
                                continue
                            elif edge == 3:
                                move(West)
                                swap(North)
                                tmp = v48
                                v48 = v56
                                v56 = tmp
                                pos = 48
                                continue
                        elif v48 > v56:
                            if v48 - v56 > v57 - v58:
                                move(West)
                                swap(North)
                                tmp = v48
                                v48 = v56
                                v56 = tmp
                                pos = 48
                                continue
                        move(North)
                        swap(East)
                        tmp = v57
                        v57 = v58
                        v58 = tmp
                        pos = 57
                    elif v56 > v57:
                        if v48 > v56:
                            if v48 - v56 > v56 - v57:
                                move(West)
                                swap(North)
                                tmp = v48
                                v48 = v56
                                v56 = tmp
                                pos = 48
                                continue
                        move(North)
                        swap(West)
                        tmp = v57
                        v57 = v56
                        v56 = tmp
                        pos = 57
                    elif v48 > v56:
                        move(West)
                        swap(North)
                        tmp = v48
                        v48 = v56
                        v56 = tmp
                        pos = 48
                    elif v58 > v59:
                        move(East)
                        move(North)
                        swap(East)
                        tmp = v58
                        v58 = v59
                        v59 = tmp
                        pos = 58
                    else:
                        break
            else:
                if pos < 58:
                    if pos == 56:
                        if v56 > v57:
                            if v48 > v56:
                                if v48 - v56 > v56 - v57:
                                    swap(South)
                                    tmp = v56
                                    v56 = v48
                                    v48 = tmp
                                    continue
                            swap(East)
                            tmp = v56
                            v56 = v57
                            v57 = tmp
                        elif v48 > v56:
                            swap(South)
                            tmp = v56
                            v56 = v48
                            v48 = tmp
                        elif v57 > v58:
                            if v48 > v49:
                                best = v57 - v58
                                edge = 0
                                score = v48 - v49
                                if score > best:
                                    best = score
                                    edge = 2
                                if v49 > v57:
                                    if v49 - v57 > best:
                                        edge = 4
                                if edge == 2:
                                    move(South)
                                    swap(East)
                                    tmp = v48
                                    v48 = v49
                                    v49 = tmp
                                    pos = 48
                                    continue
                                elif edge == 4:
                                    move(East)
                                    swap(South)
                                    tmp = v57
                                    v57 = v49
                                    v49 = tmp
                                    pos = 57
                                    continue
                            elif v49 > v57:
                                if v49 - v57 > v57 - v58:
                                    move(East)
                                    swap(South)
                                    tmp = v57
                                    v57 = v49
                                    v49 = tmp
                                    pos = 57
                                    continue
                            move(East)
                            swap(East)
                            tmp = v57
                            v57 = v58
                            v58 = tmp
                            pos = 57
                        elif v48 > v49:
                            if v49 > v57:
                                if v49 - v57 > v48 - v49:
                                    move(East)
                                    swap(South)
                                    tmp = v57
                                    v57 = v49
                                    v49 = tmp
                                    pos = 57
                                    continue
                            move(South)
                            swap(East)
                            tmp = v48
                            v48 = v49
                            v49 = tmp
                            pos = 48
                        elif v49 > v57:
                            move(East)
                            swap(South)
                            tmp = v57
                            v57 = v49
                            v49 = tmp
                            pos = 57
                        elif v41 > v49:
                            if v58 > v59:
                                if v58 - v59 + 1.67 > v41 - v49:
                                    move(East)
                                    move(East)
                                    swap(East)
                                    tmp = v58
                                    v58 = v59
                                    v59 = tmp
                                    pos = 58
                                    continue
                            move(East)
                            move(South)
                            swap(South)
                            tmp = v49
                            v49 = v41
                            v41 = tmp
                            pos = 49
                        elif v58 > v59:
                            move(East)
                            move(East)
                            swap(East)
                            tmp = v58
                            v58 = v59
                            v59 = tmp
                            pos = 58
                        else:
                            break
                    else:
                        if v57 > v58:
                            if v56 > v57:
                                best = v57 - v58
                                edge = 0
                                score = v56 - v57
                                if score > best:
                                    best = score
                                    edge = 1
                                if v49 > v57:
                                    if v49 - v57 > best:
                                        edge = 4
                                if edge == 1:
                                    swap(West)
                                    tmp = v57
                                    v57 = v56
                                    v56 = tmp
                                    continue
                                elif edge == 4:
                                    swap(South)
                                    tmp = v57
                                    v57 = v49
                                    v49 = tmp
                                    continue
                            elif v49 > v57:
                                if v49 - v57 > v57 - v58:
                                    swap(South)
                                    tmp = v57
                                    v57 = v49
                                    v49 = tmp
                                    continue
                            swap(East)
                            tmp = v57
                            v57 = v58
                            v58 = tmp
                        elif v56 > v57:
                            if v49 > v57:
                                if v49 - v57 > v56 - v57:
                                    swap(South)
                                    tmp = v57
                                    v57 = v49
                                    v49 = tmp
                                    continue
                            swap(West)
                            tmp = v57
                            v57 = v56
                            v56 = tmp
                        elif v49 > v57:
                            swap(South)
                            tmp = v57
                            v57 = v49
                            v49 = tmp
                        elif v48 > v49:
                            best = v48 - v49
                            edge = 2
                            if v48 > v56:
                                score = v48 - v56 + 1.67
                                if score > best:
                                    edge = 3
                                    best = score
                            if v41 > v49:
                                score = v41 - v49
                                if score > best:
                                    edge = 5
                                    best = score
                            if v58 > v59:
                                score = v58 - v59 + 1.67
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
                            elif edge == 3:
                                move(West)
                                swap(South)
                                tmp = v56
                                v56 = v48
                                v48 = tmp
                                pos = 56
                            elif edge == 5:
                                move(South)
                                swap(South)
                                tmp = v49
                                v49 = v41
                                v41 = tmp
                                pos = 49
                            else:
                                move(East)
                                swap(East)
                                tmp = v58
                                v58 = v59
                                v59 = tmp
                                pos = 58
                        elif v48 > v56:
                            if v41 > v49:
                                best = v48 - v56
                                edge = 3
                                score = v41 - v49 - 1.67
                                if score > best:
                                    best = score
                                    edge = 5
                                if v58 > v59:
                                    if v58 - v59 > best:
                                        edge = 6
                                if edge == 5:
                                    move(South)
                                    swap(South)
                                    tmp = v49
                                    v49 = v41
                                    v41 = tmp
                                    pos = 49
                                    continue
                                elif edge == 6:
                                    move(East)
                                    swap(East)
                                    tmp = v58
                                    v58 = v59
                                    v59 = tmp
                                    pos = 58
                                    continue
                            elif v58 > v59:
                                if v58 - v59 > v48 - v56:
                                    move(East)
                                    swap(East)
                                    tmp = v58
                                    v58 = v59
                                    v59 = tmp
                                    pos = 58
                                    continue
                            move(West)
                            swap(South)
                            tmp = v56
                            v56 = v48
                            v48 = tmp
                            pos = 56
                        elif v41 > v49:
                            if v58 > v59:
                                if v58 - v59 + 1.67 > v41 - v49:
                                    move(East)
                                    swap(East)
                                    tmp = v58
                                    v58 = v59
                                    v59 = tmp
                                    pos = 58
                                    continue
                            move(South)
                            swap(South)
                            tmp = v49
                            v49 = v41
                            v41 = tmp
                            pos = 49
                        elif v58 > v59:
                            move(East)
                            swap(East)
                            tmp = v58
                            v58 = v59
                            v59 = tmp
                            pos = 58
                        else:
                            break
                else:
                    if pos == 58:
                        if v57 > v58:
                            if v58 > v59:
                                if v58 - v59 > v57 - v58:
                                    swap(East)
                                    tmp = v58
                                    v58 = v59
                                    v59 = tmp
                                    continue
                            swap(West)
                            tmp = v58
                            v58 = v57
                            v57 = tmp
                        elif v58 > v59:
                            swap(East)
                            tmp = v58
                            v58 = v59
                            v59 = tmp
                        elif v56 > v57:
                            if v49 > v57:
                                if v49 - v57 > v56 - v57:
                                    move(West)
                                    swap(South)
                                    tmp = v57
                                    v57 = v49
                                    v49 = tmp
                                    pos = 57
                                    continue
                            move(West)
                            swap(West)
                            tmp = v57
                            v57 = v56
                            v56 = tmp
                            pos = 57
                        elif v49 > v57:
                            move(West)
                            swap(South)
                            tmp = v57
                            v57 = v49
                            v49 = tmp
                            pos = 57
                        elif v48 > v49:
                            if v48 > v56:
                                best = v48 - v49
                                edge = 2
                                score = v48 - v56 + 1.67
                                if score > best:
                                    best = score
                                    edge = 3
                                if v41 > v49:
                                    if v41 - v49 > best:
                                        edge = 5
                                if edge == 3:
                                    move(West)
                                    move(West)
                                    swap(South)
                                    tmp = v56
                                    v56 = v48
                                    v48 = tmp
                                    pos = 56
                                    continue
                                elif edge == 5:
                                    move(West)
                                    move(South)
                                    swap(South)
                                    tmp = v49
                                    v49 = v41
                                    v41 = tmp
                                    pos = 49
                                    continue
                            elif v41 > v49:
                                if v41 - v49 > v48 - v49:
                                    move(West)
                                    move(South)
                                    swap(South)
                                    tmp = v49
                                    v49 = v41
                                    v41 = tmp
                                    pos = 49
                                    continue
                            move(West)
                            move(South)
                            swap(West)
                            tmp = v49
                            v49 = v48
                            v48 = tmp
                            pos = 49
                        elif v48 > v56:
                            if v41 > v49:
                                if v41 - v49 - 1.67 > v48 - v56:
                                    move(West)
                                    move(South)
                                    swap(South)
                                    tmp = v49
                                    v49 = v41
                                    v41 = tmp
                                    pos = 49
                                    continue
                            move(West)
                            move(West)
                            swap(South)
                            tmp = v56
                            v56 = v48
                            v48 = tmp
                            pos = 56
                        elif v41 > v49:
                            move(West)
                            move(South)
                            swap(South)
                            tmp = v49
                            v49 = v41
                            v41 = tmp
                            pos = 49
                        else:
                            break
                    else:
                        if v58 > v59:
                            swap(West)
                            tmp = v59
                            v59 = v58
                            v58 = tmp
                        elif v57 > v58:
                            move(West)
                            swap(West)
                            tmp = v58
                            v58 = v57
                            v57 = tmp
                            pos = 58
                        elif v56 > v57:
                            if v49 > v57:
                                if v49 - v57 > v56 - v57:
                                    move(West)
                                    move(West)
                                    swap(South)
                                    tmp = v57
                                    v57 = v49
                                    v49 = tmp
                                    pos = 57
                                    continue
                            move(West)
                            move(West)
                            swap(West)
                            tmp = v57
                            v57 = v56
                            v56 = tmp
                            pos = 57
                        elif v49 > v57:
                            move(West)
                            move(West)
                            swap(South)
                            tmp = v57
                            v57 = v49
                            v49 = tmp
                            pos = 57
                        elif v48 > v49:
                            if v48 > v56:
                                best = v48 - v49
                                edge = 2
                                score = v48 - v56 + 1.67
                                if score > best:
                                    best = score
                                    edge = 3
                                if v41 > v49:
                                    if v41 - v49 > best:
                                        edge = 5
                                if edge == 3:
                                    move(West)
                                    move(West)
                                    move(West)
                                    swap(South)
                                    tmp = v56
                                    v56 = v48
                                    v48 = tmp
                                    pos = 56
                                    continue
                                elif edge == 5:
                                    move(West)
                                    move(West)
                                    move(South)
                                    swap(South)
                                    tmp = v49
                                    v49 = v41
                                    v41 = tmp
                                    pos = 49
                                    continue
                            elif v41 > v49:
                                if v41 - v49 > v48 - v49:
                                    move(West)
                                    move(West)
                                    move(South)
                                    swap(South)
                                    tmp = v49
                                    v49 = v41
                                    v41 = tmp
                                    pos = 49
                                    continue
                            move(West)
                            move(West)
                            move(South)
                            swap(West)
                            tmp = v49
                            v49 = v48
                            v48 = tmp
                            pos = 49
                        elif v48 > v56:
                            if v41 > v49:
                                if v41 - v49 - 1.67 > v48 - v56:
                                    move(West)
                                    move(West)
                                    move(South)
                                    swap(South)
                                    tmp = v49
                                    v49 = v41
                                    v41 = tmp
                                    pos = 49
                                    continue
                            move(West)
                            move(West)
                            move(West)
                            swap(South)
                            tmp = v56
                            v56 = v48
                            v48 = tmp
                            pos = 56
                        elif v41 > v49:
                            move(West)
                            move(West)
                            move(South)
                            swap(South)
                            tmp = v49
                            v49 = v41
                            v41 = tmp
                            pos = 49
                        else:
                            break
    if pos < 56:
        if pos == 41:
            move(East)
            move(East)
            move(East)
            move(East)
            move(North)
            move(North)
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
    else:
        if pos < 58:
            if pos == 56:
                move(West)
                move(West)
                move(West)
            elif pos == 57:
                move(East)
                move(East)
                move(East)
                move(East)
        else:
            if pos == 58:
                move(East)
                move(East)
                move(East)
            elif pos == 59:
                move(East)
                move(East)
    till()
    plant(Entities.Cactus)
    v61 = measure()
    if v5 > v6:
        best = v5 - v6
        edge = 4
        if v5 > v13:
            score = v5 - v13
            if score > best:
                best = score
                edge = 5
        if v4 > v5:
            if v4 - v5 > best:
                edge = 6
        if edge == 4:
            move(North)
            swap(East)
            tmp = v5
            v5 = v6
            v6 = tmp
            pos = 5
            more = True
        elif edge == 5:
            move(North)
            swap(North)
            tmp = v5
            v5 = v13
            v13 = tmp
            pos = 5
            more = True
        else:
            move(North)
            swap(West)
            tmp = v5
            v5 = v4
            v4 = tmp
            pos = 5
            more = True
    elif v5 > v13:
        edge = 0
        if v4 > v5:
            if v4 - v5 > v5 - v13:
                edge = 1
        if edge:
            move(North)
            swap(West)
            tmp = v5
            v5 = v4
            v4 = tmp
            pos = 5
            more = True
        else:
            move(North)
            swap(North)
            tmp = v5
            v5 = v13
            v13 = tmp
            pos = 5
            more = True
    elif v4 > v5:
        move(North)
        swap(West)
        tmp = v5
        v5 = v4
        v4 = tmp
        pos = 5
        more = True
    elif v13 > v14:
        best = v13 - v14
        edge = 0
        if v13 > v21:
            score = v13 - v21
            if score > best:
                edge = 1
                best = score
        if v6 > v7:
            score = v6 - v7 + 1.67
            if score > best:
                edge = 2
                best = score
        if v6 > v14:
            score = v6 - v14 + 1.67
            if score > best:
                edge = 3
                best = score
        if v3 > v4:
            score = v3 - v4
            if score > best:
                edge = 7
                best = score
        if not edge:
            move(North)
            move(North)
            swap(East)
            tmp = v13
            v13 = v14
            v14 = tmp
            pos = 13
            more = True
        elif edge == 1:
            move(North)
            move(North)
            swap(North)
            tmp = v13
            v13 = v21
            v21 = tmp
            pos = 13
            more = True
        elif edge == 2:
            move(East)
            move(North)
            swap(East)
            tmp = v6
            v6 = v7
            v7 = tmp
            pos = 6
            more = True
        elif edge == 3:
            move(East)
            move(North)
            swap(North)
            tmp = v6
            v6 = v14
            v14 = tmp
            pos = 6
            more = True
        else:
            move(West)
            move(North)
            swap(West)
            tmp = v4
            v4 = v3
            v3 = tmp
            pos = 4
            more = True
    elif v13 > v21:
        best = v13 - v21
        edge = 1
        if v6 > v7:
            score = v6 - v7 + 1.67
            if score > best:
                edge = 2
                best = score
        if v6 > v14:
            score = v6 - v14 + 1.67
            if score > best:
                edge = 3
                best = score
        if v3 > v4:
            score = v3 - v4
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
            more = True
        elif edge == 2:
            move(East)
            move(North)
            swap(East)
            tmp = v6
            v6 = v7
            v7 = tmp
            pos = 6
            more = True
        elif edge == 3:
            move(East)
            move(North)
            swap(North)
            tmp = v6
            v6 = v14
            v14 = tmp
            pos = 6
            more = True
        else:
            move(West)
            move(North)
            swap(West)
            tmp = v4
            v4 = v3
            v3 = tmp
            pos = 4
            more = True
    elif v6 > v7:
        best = v6 - v7
        edge = 2
        if v6 > v14:
            score = v6 - v14
            if score > best:
                best = score
                edge = 3
        if v3 > v4:
            if v3 - v4 - 1.67 > best:
                edge = 7
        if edge == 2:
            move(East)
            move(North)
            swap(East)
            tmp = v6
            v6 = v7
            v7 = tmp
            pos = 6
            more = True
        elif edge == 3:
            move(East)
            move(North)
            swap(North)
            tmp = v6
            v6 = v14
            v14 = tmp
            pos = 6
            more = True
        else:
            move(West)
            move(North)
            swap(West)
            tmp = v4
            v4 = v3
            v3 = tmp
            pos = 4
            more = True
    elif v6 > v14:
        edge = 0
        if v3 > v4:
            if v3 - v4 - 1.67 > v6 - v14:
                edge = 1
        if edge:
            move(West)
            move(North)
            swap(West)
            tmp = v4
            v4 = v3
            v3 = tmp
            pos = 4
            more = True
        else:
            move(East)
            move(North)
            swap(North)
            tmp = v6
            v6 = v14
            v14 = tmp
            pos = 6
            more = True
    elif v3 > v4:
        move(West)
        move(North)
        swap(West)
        tmp = v4
        v4 = v3
        v3 = tmp
        pos = 4
        more = True
    else:
        pos = 61
        more = False
    if more:
        while True:
            if pos < 7:
                if pos < 5:
                    if pos == 3:
                        if v3 > v4:
                            swap(East)
                            tmp = v3
                            v3 = v4
                            v4 = tmp
                        elif v4 > v5:
                            move(East)
                            swap(East)
                            tmp = v4
                            v4 = v5
                            v5 = tmp
                            pos = 4
                        elif v5 > v6:
                            if v5 > v13:
                                if v5 - v13 > v5 - v6:
                                    move(East)
                                    move(East)
                                    swap(North)
                                    tmp = v5
                                    v5 = v13
                                    v13 = tmp
                                    pos = 5
                                    continue
                            move(East)
                            move(East)
                            swap(East)
                            tmp = v5
                            v5 = v6
                            v6 = tmp
                            pos = 5
                        elif v5 > v13:
                            move(East)
                            move(East)
                            swap(North)
                            tmp = v5
                            v5 = v13
                            v13 = tmp
                            pos = 5
                        elif v13 > v14:
                            best = v13 - v14
                            edge = 0
                            if v13 > v21:
                                score = v13 - v21
                                if score > best:
                                    edge = 1
                                    best = score
                            if v6 > v7:
                                score = v6 - v7 + 1.67
                                if score > best:
                                    edge = 2
                                    best = score
                            if v6 > v14:
                                score = v6 - v14 + 1.67
                                if score > best:
                                    edge = 3
                                    best = score
                            if not edge:
                                move(East)
                                move(East)
                                move(North)
                                swap(East)
                                tmp = v13
                                v13 = v14
                                v14 = tmp
                                pos = 13
                            elif edge == 1:
                                move(East)
                                move(East)
                                move(North)
                                swap(North)
                                tmp = v13
                                v13 = v21
                                v21 = tmp
                                pos = 13
                            elif edge == 2:
                                move(East)
                                move(East)
                                move(East)
                                swap(East)
                                tmp = v6
                                v6 = v7
                                v7 = tmp
                                pos = 6
                            else:
                                move(East)
                                move(East)
                                move(East)
                                swap(North)
                                tmp = v6
                                v6 = v14
                                v14 = tmp
                                pos = 6
                        elif v13 > v21:
                            if v6 > v7:
                                best = v13 - v21
                                edge = 1
                                score = v6 - v7 + 1.67
                                if score > best:
                                    best = score
                                    edge = 2
                                if v6 > v14:
                                    if v6 - v14 + 1.67 > best:
                                        edge = 3
                                if edge == 2:
                                    move(East)
                                    move(East)
                                    move(East)
                                    swap(East)
                                    tmp = v6
                                    v6 = v7
                                    v7 = tmp
                                    pos = 6
                                    continue
                                elif edge == 3:
                                    move(East)
                                    move(East)
                                    move(East)
                                    swap(North)
                                    tmp = v6
                                    v6 = v14
                                    v14 = tmp
                                    pos = 6
                                    continue
                            elif v6 > v14:
                                if v6 - v14 + 1.67 > v13 - v21:
                                    move(East)
                                    move(East)
                                    move(East)
                                    swap(North)
                                    tmp = v6
                                    v6 = v14
                                    v14 = tmp
                                    pos = 6
                                    continue
                            move(East)
                            move(East)
                            move(North)
                            swap(North)
                            tmp = v13
                            v13 = v21
                            v21 = tmp
                            pos = 13
                        elif v6 > v7:
                            if v6 > v14:
                                if v6 - v14 > v6 - v7:
                                    move(East)
                                    move(East)
                                    move(East)
                                    swap(North)
                                    tmp = v6
                                    v6 = v14
                                    v14 = tmp
                                    pos = 6
                                    continue
                            move(East)
                            move(East)
                            move(East)
                            swap(East)
                            tmp = v6
                            v6 = v7
                            v7 = tmp
                            pos = 6
                        elif v6 > v14:
                            move(East)
                            move(East)
                            move(East)
                            swap(North)
                            tmp = v6
                            v6 = v14
                            v14 = tmp
                            pos = 6
                        else:
                            break
                    else:
                        if v4 > v5:
                            if v3 > v4:
                                if v3 - v4 > v4 - v5:
                                    swap(West)
                                    tmp = v4
                                    v4 = v3
                                    v3 = tmp
                                    continue
                            swap(East)
                            tmp = v4
                            v4 = v5
                            v5 = tmp
                        elif v3 > v4:
                            swap(West)
                            tmp = v4
                            v4 = v3
                            v3 = tmp
                        elif v5 > v6:
                            if v5 > v13:
                                if v5 - v13 > v5 - v6:
                                    move(East)
                                    swap(North)
                                    tmp = v5
                                    v5 = v13
                                    v13 = tmp
                                    pos = 5
                                    continue
                            move(East)
                            swap(East)
                            tmp = v5
                            v5 = v6
                            v6 = tmp
                            pos = 5
                        elif v5 > v13:
                            move(East)
                            swap(North)
                            tmp = v5
                            v5 = v13
                            v13 = tmp
                            pos = 5
                        elif v13 > v14:
                            best = v13 - v14
                            edge = 0
                            if v13 > v21:
                                score = v13 - v21
                                if score > best:
                                    edge = 1
                                    best = score
                            if v6 > v7:
                                score = v6 - v7 + 1.67
                                if score > best:
                                    edge = 2
                                    best = score
                            if v6 > v14:
                                score = v6 - v14 + 1.67
                                if score > best:
                                    edge = 3
                                    best = score
                            if not edge:
                                move(East)
                                move(North)
                                swap(East)
                                tmp = v13
                                v13 = v14
                                v14 = tmp
                                pos = 13
                            elif edge == 1:
                                move(East)
                                move(North)
                                swap(North)
                                tmp = v13
                                v13 = v21
                                v21 = tmp
                                pos = 13
                            elif edge == 2:
                                move(East)
                                move(East)
                                swap(East)
                                tmp = v6
                                v6 = v7
                                v7 = tmp
                                pos = 6
                            else:
                                move(East)
                                move(East)
                                swap(North)
                                tmp = v6
                                v6 = v14
                                v14 = tmp
                                pos = 6
                        elif v13 > v21:
                            if v6 > v7:
                                best = v13 - v21
                                edge = 1
                                score = v6 - v7 + 1.67
                                if score > best:
                                    best = score
                                    edge = 2
                                if v6 > v14:
                                    if v6 - v14 + 1.67 > best:
                                        edge = 3
                                if edge == 2:
                                    move(East)
                                    move(East)
                                    swap(East)
                                    tmp = v6
                                    v6 = v7
                                    v7 = tmp
                                    pos = 6
                                    continue
                                elif edge == 3:
                                    move(East)
                                    move(East)
                                    swap(North)
                                    tmp = v6
                                    v6 = v14
                                    v14 = tmp
                                    pos = 6
                                    continue
                            elif v6 > v14:
                                if v6 - v14 + 1.67 > v13 - v21:
                                    move(East)
                                    move(East)
                                    swap(North)
                                    tmp = v6
                                    v6 = v14
                                    v14 = tmp
                                    pos = 6
                                    continue
                            move(East)
                            move(North)
                            swap(North)
                            tmp = v13
                            v13 = v21
                            v21 = tmp
                            pos = 13
                        elif v6 > v7:
                            if v6 > v14:
                                if v6 - v14 > v6 - v7:
                                    move(East)
                                    move(East)
                                    swap(North)
                                    tmp = v6
                                    v6 = v14
                                    v14 = tmp
                                    pos = 6
                                    continue
                            move(East)
                            move(East)
                            swap(East)
                            tmp = v6
                            v6 = v7
                            v7 = tmp
                            pos = 6
                        elif v6 > v14:
                            move(East)
                            move(East)
                            swap(North)
                            tmp = v6
                            v6 = v14
                            v14 = tmp
                            pos = 6
                        else:
                            break
                else:
                    if pos == 5:
                        if v5 > v6:
                            if v5 > v13:
                                best = v5 - v6
                                edge = 4
                                score = v5 - v13
                                if score > best:
                                    best = score
                                    edge = 5
                                if v4 > v5:
                                    if v4 - v5 > best:
                                        edge = 6
                                if edge == 5:
                                    swap(North)
                                    tmp = v5
                                    v5 = v13
                                    v13 = tmp
                                    continue
                                elif edge == 6:
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    continue
                            elif v4 > v5:
                                if v4 - v5 > v5 - v6:
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    continue
                            swap(East)
                            tmp = v5
                            v5 = v6
                            v6 = tmp
                        elif v5 > v13:
                            if v4 > v5:
                                if v4 - v5 > v5 - v13:
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    continue
                            swap(North)
                            tmp = v5
                            v5 = v13
                            v13 = tmp
                        elif v4 > v5:
                            swap(West)
                            tmp = v5
                            v5 = v4
                            v4 = tmp
                        elif v13 > v14:
                            best = v13 - v14
                            edge = 0
                            if v13 > v21:
                                score = v13 - v21
                                if score > best:
                                    edge = 1
                                    best = score
                            if v6 > v7:
                                score = v6 - v7 + 1.67
                                if score > best:
                                    edge = 2
                                    best = score
                            if v6 > v14:
                                score = v6 - v14 + 1.67
                                if score > best:
                                    edge = 3
                                    best = score
                            if v3 > v4:
                                score = v3 - v4
                                if score > best:
                                    edge = 7
                                    best = score
                            if not edge:
                                move(North)
                                swap(East)
                                tmp = v13
                                v13 = v14
                                v14 = tmp
                                pos = 13
                            elif edge == 1:
                                move(North)
                                swap(North)
                                tmp = v13
                                v13 = v21
                                v21 = tmp
                                pos = 13
                            elif edge == 2:
                                move(East)
                                swap(East)
                                tmp = v6
                                v6 = v7
                                v7 = tmp
                                pos = 6
                            elif edge == 3:
                                move(East)
                                swap(North)
                                tmp = v6
                                v6 = v14
                                v14 = tmp
                                pos = 6
                            else:
                                move(West)
                                swap(West)
                                tmp = v4
                                v4 = v3
                                v3 = tmp
                                pos = 4
                        elif v13 > v21:
                            best = v13 - v21
                            edge = 1
                            if v6 > v7:
                                score = v6 - v7 + 1.67
                                if score > best:
                                    edge = 2
                                    best = score
                            if v6 > v14:
                                score = v6 - v14 + 1.67
                                if score > best:
                                    edge = 3
                                    best = score
                            if v3 > v4:
                                score = v3 - v4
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
                            elif edge == 2:
                                move(East)
                                swap(East)
                                tmp = v6
                                v6 = v7
                                v7 = tmp
                                pos = 6
                            elif edge == 3:
                                move(East)
                                swap(North)
                                tmp = v6
                                v6 = v14
                                v14 = tmp
                                pos = 6
                            else:
                                move(West)
                                swap(West)
                                tmp = v4
                                v4 = v3
                                v3 = tmp
                                pos = 4
                        elif v6 > v7:
                            if v6 > v14:
                                best = v6 - v7
                                edge = 2
                                score = v6 - v14
                                if score > best:
                                    best = score
                                    edge = 3
                                if v3 > v4:
                                    if v3 - v4 - 1.67 > best:
                                        edge = 7
                                if edge == 3:
                                    move(East)
                                    swap(North)
                                    tmp = v6
                                    v6 = v14
                                    v14 = tmp
                                    pos = 6
                                    continue
                                elif edge == 7:
                                    move(West)
                                    swap(West)
                                    tmp = v4
                                    v4 = v3
                                    v3 = tmp
                                    pos = 4
                                    continue
                            elif v3 > v4:
                                if v3 - v4 - 1.67 > v6 - v7:
                                    move(West)
                                    swap(West)
                                    tmp = v4
                                    v4 = v3
                                    v3 = tmp
                                    pos = 4
                                    continue
                            move(East)
                            swap(East)
                            tmp = v6
                            v6 = v7
                            v7 = tmp
                            pos = 6
                        elif v6 > v14:
                            if v3 > v4:
                                if v3 - v4 - 1.67 > v6 - v14:
                                    move(West)
                                    swap(West)
                                    tmp = v4
                                    v4 = v3
                                    v3 = tmp
                                    pos = 4
                                    continue
                            move(East)
                            swap(North)
                            tmp = v6
                            v6 = v14
                            v14 = tmp
                            pos = 6
                        elif v3 > v4:
                            move(West)
                            swap(West)
                            tmp = v4
                            v4 = v3
                            v3 = tmp
                            pos = 4
                        else:
                            break
                    else:
                        if v6 > v7:
                            if v6 > v14:
                                best = v6 - v7
                                edge = 2
                                score = v6 - v14
                                if score > best:
                                    best = score
                                    edge = 3
                                if v5 > v6:
                                    if v5 - v6 > best:
                                        edge = 4
                                if edge == 3:
                                    swap(North)
                                    tmp = v6
                                    v6 = v14
                                    v14 = tmp
                                    continue
                                elif edge == 4:
                                    swap(West)
                                    tmp = v6
                                    v6 = v5
                                    v5 = tmp
                                    continue
                            elif v5 > v6:
                                if v5 - v6 > v6 - v7:
                                    swap(West)
                                    tmp = v6
                                    v6 = v5
                                    v5 = tmp
                                    continue
                            swap(East)
                            tmp = v6
                            v6 = v7
                            v7 = tmp
                        elif v6 > v14:
                            if v5 > v6:
                                if v5 - v6 > v6 - v14:
                                    swap(West)
                                    tmp = v6
                                    v6 = v5
                                    v5 = tmp
                                    continue
                            swap(North)
                            tmp = v6
                            v6 = v14
                            v14 = tmp
                        elif v5 > v6:
                            swap(West)
                            tmp = v6
                            v6 = v5
                            v5 = tmp
                        elif v13 > v14:
                            if v5 > v13:
                                best = v13 - v14
                                edge = 0
                                score = v5 - v13
                                if score > best:
                                    best = score
                                    edge = 5
                                if v4 > v5:
                                    if v4 - v5 > best:
                                        edge = 6
                                if edge == 5:
                                    move(West)
                                    swap(North)
                                    tmp = v5
                                    v5 = v13
                                    v13 = tmp
                                    pos = 5
                                    continue
                                elif edge == 6:
                                    move(West)
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    pos = 5
                                    continue
                            elif v4 > v5:
                                if v4 - v5 > v13 - v14:
                                    move(West)
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    pos = 5
                                    continue
                            move(North)
                            swap(West)
                            tmp = v14
                            v14 = v13
                            v13 = tmp
                            pos = 14
                        elif v5 > v13:
                            if v4 > v5:
                                if v4 - v5 > v5 - v13:
                                    move(West)
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    pos = 5
                                    continue
                            move(West)
                            swap(North)
                            tmp = v5
                            v5 = v13
                            v13 = tmp
                            pos = 5
                        elif v4 > v5:
                            move(West)
                            swap(West)
                            tmp = v5
                            v5 = v4
                            v4 = tmp
                            pos = 5
                        elif v13 > v21:
                            if v3 > v4:
                                if v3 - v4 > v13 - v21:
                                    move(West)
                                    move(West)
                                    swap(West)
                                    tmp = v4
                                    v4 = v3
                                    v3 = tmp
                                    pos = 4
                                    continue
                            move(West)
                            move(North)
                            swap(North)
                            tmp = v13
                            v13 = v21
                            v21 = tmp
                            pos = 13
                        elif v3 > v4:
                            move(West)
                            move(West)
                            swap(West)
                            tmp = v4
                            v4 = v3
                            v3 = tmp
                            pos = 4
                        else:
                            break
            else:
                if pos < 14:
                    if pos == 7:
                        if v6 > v7:
                            swap(West)
                            tmp = v7
                            v7 = v6
                            v6 = tmp
                        elif v6 > v14:
                            if v5 > v6:
                                if v5 - v6 > v6 - v14:
                                    move(West)
                                    swap(West)
                                    tmp = v6
                                    v6 = v5
                                    v5 = tmp
                                    pos = 6
                                    continue
                            move(West)
                            swap(North)
                            tmp = v6
                            v6 = v14
                            v14 = tmp
                            pos = 6
                        elif v5 > v6:
                            move(West)
                            swap(West)
                            tmp = v6
                            v6 = v5
                            v5 = tmp
                            pos = 6
                        elif v13 > v14:
                            if v5 > v13:
                                best = v13 - v14
                                edge = 0
                                score = v5 - v13
                                if score > best:
                                    best = score
                                    edge = 5
                                if v4 > v5:
                                    if v4 - v5 > best:
                                        edge = 6
                                if edge == 5:
                                    move(West)
                                    move(West)
                                    swap(North)
                                    tmp = v5
                                    v5 = v13
                                    v13 = tmp
                                    pos = 5
                                    continue
                                elif edge == 6:
                                    move(West)
                                    move(West)
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    pos = 5
                                    continue
                            elif v4 > v5:
                                if v4 - v5 > v13 - v14:
                                    move(West)
                                    move(West)
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    pos = 5
                                    continue
                            move(West)
                            move(North)
                            swap(West)
                            tmp = v14
                            v14 = v13
                            v13 = tmp
                            pos = 14
                        elif v5 > v13:
                            if v4 > v5:
                                if v4 - v5 > v5 - v13:
                                    move(West)
                                    move(West)
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    pos = 5
                                    continue
                            move(West)
                            move(West)
                            swap(North)
                            tmp = v5
                            v5 = v13
                            v13 = tmp
                            pos = 5
                        elif v4 > v5:
                            move(West)
                            move(West)
                            swap(West)
                            tmp = v5
                            v5 = v4
                            v4 = tmp
                            pos = 5
                        elif v13 > v21:
                            if v3 > v4:
                                if v3 - v4 > v13 - v21:
                                    move(West)
                                    move(West)
                                    move(West)
                                    swap(West)
                                    tmp = v4
                                    v4 = v3
                                    v3 = tmp
                                    pos = 4
                                    continue
                            move(West)
                            move(West)
                            move(North)
                            swap(North)
                            tmp = v13
                            v13 = v21
                            v21 = tmp
                            pos = 13
                        elif v3 > v4:
                            move(West)
                            move(West)
                            move(West)
                            swap(West)
                            tmp = v4
                            v4 = v3
                            v3 = tmp
                            pos = 4
                        else:
                            break
                    else:
                        if v13 > v14:
                            if v13 > v21:
                                best = v13 - v14
                                edge = 0
                                score = v13 - v21
                                if score > best:
                                    best = score
                                    edge = 1
                                if v5 > v13:
                                    if v5 - v13 > best:
                                        edge = 5
                                if edge == 1:
                                    swap(North)
                                    tmp = v13
                                    v13 = v21
                                    v21 = tmp
                                    continue
                                elif edge == 5:
                                    swap(South)
                                    tmp = v13
                                    v13 = v5
                                    v5 = tmp
                                    continue
                            elif v5 > v13:
                                if v5 - v13 > v13 - v14:
                                    swap(South)
                                    tmp = v13
                                    v13 = v5
                                    v5 = tmp
                                    continue
                            swap(East)
                            tmp = v13
                            v13 = v14
                            v14 = tmp
                        elif v13 > v21:
                            if v5 > v13:
                                if v5 - v13 > v13 - v21:
                                    swap(South)
                                    tmp = v13
                                    v13 = v5
                                    v5 = tmp
                                    continue
                            swap(North)
                            tmp = v13
                            v13 = v21
                            v21 = tmp
                        elif v5 > v13:
                            swap(South)
                            tmp = v13
                            v13 = v5
                            v5 = tmp
                        elif v6 > v14:
                            if v5 > v6:
                                best = v6 - v14
                                edge = 3
                                score = v5 - v6
                                if score > best:
                                    best = score
                                    edge = 4
                                if v4 > v5:
                                    if v4 - v5 > best:
                                        edge = 6
                                if edge == 4:
                                    move(South)
                                    swap(East)
                                    tmp = v5
                                    v5 = v6
                                    v6 = tmp
                                    pos = 5
                                    continue
                                elif edge == 6:
                                    move(South)
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    pos = 5
                                    continue
                            elif v4 > v5:
                                if v4 - v5 > v6 - v14:
                                    move(South)
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    pos = 5
                                    continue
                            move(East)
                            swap(South)
                            tmp = v14
                            v14 = v6
                            v6 = tmp
                            pos = 14
                        elif v5 > v6:
                            if v4 > v5:
                                if v4 - v5 > v5 - v6:
                                    move(South)
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    pos = 5
                                    continue
                            move(South)
                            swap(East)
                            tmp = v5
                            v5 = v6
                            v6 = tmp
                            pos = 5
                        elif v4 > v5:
                            move(South)
                            swap(West)
                            tmp = v5
                            v5 = v4
                            v4 = tmp
                            pos = 5
                        elif v6 > v7:
                            if v3 > v4:
                                if v3 - v4 - 1.67 > v6 - v7:
                                    move(West)
                                    move(South)
                                    swap(West)
                                    tmp = v4
                                    v4 = v3
                                    v3 = tmp
                                    pos = 4
                                    continue
                            move(East)
                            move(South)
                            swap(East)
                            tmp = v6
                            v6 = v7
                            v7 = tmp
                            pos = 6
                        elif v3 > v4:
                            move(West)
                            move(South)
                            swap(West)
                            tmp = v4
                            v4 = v3
                            v3 = tmp
                            pos = 4
                        else:
                            break
                else:
                    if pos == 14:
                        if v13 > v14:
                            if v6 > v14:
                                if v6 - v14 > v13 - v14:
                                    swap(South)
                                    tmp = v14
                                    v14 = v6
                                    v6 = tmp
                                    continue
                            swap(West)
                            tmp = v14
                            v14 = v13
                            v13 = tmp
                        elif v6 > v14:
                            swap(South)
                            tmp = v14
                            v14 = v6
                            v6 = tmp
                        elif v13 > v21:
                            best = v13 - v21
                            edge = 1
                            if v6 > v7:
                                score = v6 - v7 + 1.67
                                if score > best:
                                    edge = 2
                                    best = score
                            if v5 > v6:
                                score = v5 - v6 + 1.67
                                if score > best:
                                    edge = 4
                                    best = score
                            if v5 > v13:
                                score = v5 - v13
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
                            elif edge == 2:
                                move(South)
                                swap(East)
                                tmp = v6
                                v6 = v7
                                v7 = tmp
                                pos = 6
                            elif edge == 4:
                                move(South)
                                swap(West)
                                tmp = v6
                                v6 = v5
                                v5 = tmp
                                pos = 6
                            else:
                                move(West)
                                swap(South)
                                tmp = v13
                                v13 = v5
                                v5 = tmp
                                pos = 13
                        elif v6 > v7:
                            if v5 > v6:
                                best = v6 - v7
                                edge = 2
                                score = v5 - v6
                                if score > best:
                                    best = score
                                    edge = 4
                                if v5 > v13:
                                    if v5 - v13 - 1.67 > best:
                                        edge = 5
                                if edge == 4:
                                    move(South)
                                    swap(West)
                                    tmp = v6
                                    v6 = v5
                                    v5 = tmp
                                    pos = 6
                                    continue
                                elif edge == 5:
                                    move(West)
                                    swap(South)
                                    tmp = v13
                                    v13 = v5
                                    v5 = tmp
                                    pos = 13
                                    continue
                            elif v5 > v13:
                                if v5 - v13 - 1.67 > v6 - v7:
                                    move(West)
                                    swap(South)
                                    tmp = v13
                                    v13 = v5
                                    v5 = tmp
                                    pos = 13
                                    continue
                            move(South)
                            swap(East)
                            tmp = v6
                            v6 = v7
                            v7 = tmp
                            pos = 6
                        elif v5 > v6:
                            if v5 > v13:
                                if v5 - v13 - 1.67 > v5 - v6:
                                    move(West)
                                    swap(South)
                                    tmp = v13
                                    v13 = v5
                                    v5 = tmp
                                    pos = 13
                                    continue
                            move(South)
                            swap(West)
                            tmp = v6
                            v6 = v5
                            v5 = tmp
                            pos = 6
                        elif v5 > v13:
                            move(West)
                            swap(South)
                            tmp = v13
                            v13 = v5
                            v5 = tmp
                            pos = 13
                        elif v4 > v5:
                            move(West)
                            move(South)
                            swap(West)
                            tmp = v5
                            v5 = v4
                            v4 = tmp
                            pos = 5
                        elif v3 > v4:
                            move(West)
                            move(West)
                            move(South)
                            swap(West)
                            tmp = v4
                            v4 = v3
                            v3 = tmp
                            pos = 4
                        else:
                            break
                    else:
                        if v13 > v21:
                            swap(South)
                            tmp = v21
                            v21 = v13
                            v13 = tmp
                        elif v13 > v14:
                            if v5 > v13:
                                if v5 - v13 > v13 - v14:
                                    move(South)
                                    swap(South)
                                    tmp = v13
                                    v13 = v5
                                    v5 = tmp
                                    pos = 13
                                    continue
                            move(South)
                            swap(East)
                            tmp = v13
                            v13 = v14
                            v14 = tmp
                            pos = 13
                        elif v5 > v13:
                            move(South)
                            swap(South)
                            tmp = v13
                            v13 = v5
                            v5 = tmp
                            pos = 13
                        elif v6 > v14:
                            if v5 > v6:
                                best = v6 - v14
                                edge = 3
                                score = v5 - v6
                                if score > best:
                                    best = score
                                    edge = 4
                                if v4 > v5:
                                    if v4 - v5 > best:
                                        edge = 6
                                if edge == 4:
                                    move(South)
                                    move(South)
                                    swap(East)
                                    tmp = v5
                                    v5 = v6
                                    v6 = tmp
                                    pos = 5
                                    continue
                                elif edge == 6:
                                    move(South)
                                    move(South)
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    pos = 5
                                    continue
                            elif v4 > v5:
                                if v4 - v5 > v6 - v14:
                                    move(South)
                                    move(South)
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    pos = 5
                                    continue
                            move(East)
                            move(South)
                            swap(South)
                            tmp = v14
                            v14 = v6
                            v6 = tmp
                            pos = 14
                        elif v5 > v6:
                            if v4 > v5:
                                if v4 - v5 > v5 - v6:
                                    move(South)
                                    move(South)
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    pos = 5
                                    continue
                            move(South)
                            move(South)
                            swap(East)
                            tmp = v5
                            v5 = v6
                            v6 = tmp
                            pos = 5
                        elif v4 > v5:
                            move(South)
                            move(South)
                            swap(West)
                            tmp = v5
                            v5 = v4
                            v4 = tmp
                            pos = 5
                        elif v6 > v7:
                            if v3 > v4:
                                if v3 - v4 - 1.67 > v6 - v7:
                                    move(West)
                                    move(South)
                                    move(South)
                                    swap(West)
                                    tmp = v4
                                    v4 = v3
                                    v3 = tmp
                                    pos = 4
                                    continue
                            move(East)
                            move(South)
                            move(South)
                            swap(East)
                            tmp = v6
                            v6 = v7
                            v7 = tmp
                            pos = 6
                        elif v3 > v4:
                            move(West)
                            move(South)
                            move(South)
                            swap(West)
                            tmp = v4
                            v4 = v3
                            v3 = tmp
                            pos = 4
                        else:
                            break
    if pos < 7:
        if pos < 5:
            if pos == 3:
                move(East)
                move(East)
                move(East)
                move(South)
            elif pos == 4:
                move(East)
                move(East)
                move(South)
        else:
            if pos == 5:
                move(East)
                move(South)
            elif pos == 6:
                move(South)
    else:
        if pos < 14:
            if pos == 7:
                move(West)
                move(South)
            elif pos == 13:
                move(East)
                move(South)
                move(South)
        else:
            if pos == 14:
                move(South)
                move(South)
            elif pos == 21:
                move(East)
                move(South)
                move(South)
                move(South)
            elif pos == 61:
                move(East)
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
    deadline = get_time() + 1.0005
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
    while True:
        if v38 > v39:
            if v31 > v39:
                best = v38 - v39
                edge = 38
                score = v31 - v39
                if score > best:
                    best = score
                    edge = 31
                if v39 > v47:
                    if v39 - v47 > best:
                        edge = 47
                if edge == 31:
                    swap(South)
                    tmp = v39
                    v39 = v31
                    v31 = tmp
                    continue
                elif edge == 47:
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    continue
            elif v39 > v47:
                if v39 - v47 > v38 - v39:
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    continue
            swap(West)
            tmp = v39
            v39 = v38
            v38 = tmp
        elif v31 > v39:
            if v39 > v47:
                if v39 - v47 > v31 - v39:
                    swap(North)
                    tmp = v39
                    v39 = v47
                    v47 = tmp
                    continue
            swap(South)
            tmp = v39
            v39 = v31
            v31 = tmp
        elif v39 > v47:
            swap(North)
            tmp = v39
            v39 = v47
            v47 = tmp
        else:
            break
    if v38 > v39:
        best = v38 - v39
        edge = 1
        if v31 > v39:
            score = v31 - v39
            if score > best:
                best = score
                edge = 4
        if v39 > v47:
            if v39 - v47 > best:
                edge = 7
        if edge == 1:
            swap(West)
            tmp = v39
            v39 = v38
            v38 = tmp
            pos = 39
            more = True
        elif edge == 4:
            swap(South)
            tmp = v39
            v39 = v31
            v31 = tmp
            pos = 39
            more = True
        else:
            swap(North)
            tmp = v39
            v39 = v47
            v47 = tmp
            pos = 39
            more = True
    elif v31 > v39:
        edge = 0
        if v39 > v47:
            if v39 - v47 > v31 - v39:
                edge = 1
        if edge:
            swap(North)
            tmp = v39
            v39 = v47
            v47 = tmp
            pos = 39
            more = True
        else:
            swap(South)
            tmp = v39
            v39 = v31
            v31 = tmp
            pos = 39
            more = True
    elif v39 > v47:
        swap(North)
        tmp = v39
        v39 = v47
        v47 = tmp
        pos = 39
        more = True
    elif v37 > v38:
        best = v37 - v38
        edge = 0
        if v30 > v31:
            score = v30 - v31
            if score > best:
                edge = 2
                best = score
        if v30 > v38:
            score = v30 - v38
            if score > best:
                edge = 3
                best = score
        if v23 > v31:
            score = v23 - v31
            if score > best:
                edge = 5
                best = score
        if v47 > v55:
            score = v47 - v55
            if score > best:
                edge = 6
                best = score
        if not edge:
            move(West)
            swap(West)
            tmp = v38
            v38 = v37
            v37 = tmp
            pos = 38
            more = True
        elif edge == 2:
            move(South)
            swap(West)
            tmp = v31
            v31 = v30
            v30 = tmp
            pos = 31
            more = True
        elif edge == 3:
            move(West)
            swap(South)
            tmp = v38
            v38 = v30
            v30 = tmp
            pos = 38
            more = True
        elif edge == 5:
            move(South)
            swap(South)
            tmp = v31
            v31 = v23
            v23 = tmp
            pos = 31
            more = True
        else:
            move(North)
            swap(North)
            tmp = v47
            v47 = v55
            v55 = tmp
            pos = 47
            more = True
    elif v30 > v31:
        best = v30 - v31
        edge = 2
        if v30 > v38:
            score = v30 - v38
            if score > best:
                edge = 3
                best = score
        if v23 > v31:
            score = v23 - v31
            if score > best:
                edge = 5
                best = score
        if v47 > v55:
            score = v47 - v55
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
            more = True
        elif edge == 3:
            move(West)
            swap(South)
            tmp = v38
            v38 = v30
            v30 = tmp
            pos = 38
            more = True
        elif edge == 5:
            move(South)
            swap(South)
            tmp = v31
            v31 = v23
            v23 = tmp
            pos = 31
            more = True
        else:
            move(North)
            swap(North)
            tmp = v47
            v47 = v55
            v55 = tmp
            pos = 47
            more = True
    elif v30 > v38:
        best = v30 - v38
        edge = 3
        if v23 > v31:
            score = v23 - v31
            if score > best:
                best = score
                edge = 5
        if v47 > v55:
            if v47 - v55 > best:
                edge = 6
        if edge == 3:
            move(West)
            swap(South)
            tmp = v38
            v38 = v30
            v30 = tmp
            pos = 38
            more = True
        elif edge == 5:
            move(South)
            swap(South)
            tmp = v31
            v31 = v23
            v23 = tmp
            pos = 31
            more = True
        else:
            move(North)
            swap(North)
            tmp = v47
            v47 = v55
            v55 = tmp
            pos = 47
            more = True
    elif v23 > v31:
        edge = 0
        if v47 > v55:
            if v47 - v55 > v23 - v31:
                edge = 1
        if edge:
            move(North)
            swap(North)
            tmp = v47
            v47 = v55
            v55 = tmp
            pos = 47
            more = True
        else:
            move(South)
            swap(South)
            tmp = v31
            v31 = v23
            v23 = tmp
            pos = 31
            more = True
    elif v47 > v55:
        move(North)
        swap(North)
        tmp = v47
        v47 = v55
        v55 = tmp
        pos = 47
        more = True
    else:
        pos = 39
        more = False
    if more:
        while True:
            if pos < 38:
                if pos < 31:
                    if pos == 23:
                        if v23 > v31:
                            swap(North)
                            tmp = v23
                            v23 = v31
                            v31 = tmp
                        elif v30 > v31:
                            if v31 > v39:
                                if v31 - v39 > v30 - v31:
                                    move(North)
                                    swap(North)
                                    tmp = v31
                                    v31 = v39
                                    v39 = tmp
                                    pos = 31
                                    continue
                            move(North)
                            swap(West)
                            tmp = v31
                            v31 = v30
                            v30 = tmp
                            pos = 31
                        elif v31 > v39:
                            move(North)
                            swap(North)
                            tmp = v31
                            v31 = v39
                            v39 = tmp
                            pos = 31
                        elif v38 > v39:
                            if v30 > v38:
                                best = v38 - v39
                                edge = 1
                                score = v30 - v38 - 1.67
                                if score > best:
                                    best = score
                                    edge = 3
                                if v39 > v47:
                                    if v39 - v47 > best:
                                        edge = 7
                                if edge == 3:
                                    move(West)
                                    move(North)
                                    swap(North)
                                    tmp = v30
                                    v30 = v38
                                    v38 = tmp
                                    pos = 30
                                    continue
                                elif edge == 7:
                                    move(North)
                                    move(North)
                                    swap(North)
                                    tmp = v39
                                    v39 = v47
                                    v47 = tmp
                                    pos = 39
                                    continue
                            elif v39 > v47:
                                if v39 - v47 > v38 - v39:
                                    move(North)
                                    move(North)
                                    swap(North)
                                    tmp = v39
                                    v39 = v47
                                    v47 = tmp
                                    pos = 39
                                    continue
                            move(North)
                            move(North)
                            swap(West)
                            tmp = v39
                            v39 = v38
                            v38 = tmp
                            pos = 39
                        elif v30 > v38:
                            if v39 > v47:
                                if v39 - v47 + 1.67 > v30 - v38:
                                    move(North)
                                    move(North)
                                    swap(North)
                                    tmp = v39
                                    v39 = v47
                                    v47 = tmp
                                    pos = 39
                                    continue
                            move(West)
                            move(North)
                            swap(North)
                            tmp = v30
                            v30 = v38
                            v38 = tmp
                            pos = 30
                        elif v39 > v47:
                            move(North)
                            move(North)
                            swap(North)
                            tmp = v39
                            v39 = v47
                            v47 = tmp
                            pos = 39
                        elif v37 > v38:
                            if v47 > v55:
                                if v47 - v55 > v37 - v38:
                                    move(North)
                                    move(North)
                                    move(North)
                                    swap(North)
                                    tmp = v47
                                    v47 = v55
                                    v55 = tmp
                                    pos = 47
                                    continue
                            move(West)
                            move(North)
                            move(North)
                            swap(West)
                            tmp = v38
                            v38 = v37
                            v37 = tmp
                            pos = 38
                        elif v47 > v55:
                            move(North)
                            move(North)
                            move(North)
                            swap(North)
                            tmp = v47
                            v47 = v55
                            v55 = tmp
                            pos = 47
                        else:
                            break
                    else:
                        if v30 > v31:
                            if v30 > v38:
                                if v30 - v38 > v30 - v31:
                                    swap(North)
                                    tmp = v30
                                    v30 = v38
                                    v38 = tmp
                                    continue
                            swap(East)
                            tmp = v30
                            v30 = v31
                            v31 = tmp
                        elif v30 > v38:
                            swap(North)
                            tmp = v30
                            v30 = v38
                            v38 = tmp
                        elif v37 > v38:
                            best = v37 - v38
                            edge = 0
                            if v38 > v39:
                                score = v38 - v39
                                if score > best:
                                    edge = 1
                                    best = score
                            if v31 > v39:
                                score = v31 - v39
                                if score > best:
                                    edge = 4
                                    best = score
                            if v23 > v31:
                                score = v23 - v31
                                if score > best:
                                    edge = 5
                                    best = score
                            if not edge:
                                move(North)
                                swap(West)
                                tmp = v38
                                v38 = v37
                                v37 = tmp
                                pos = 38
                            elif edge == 1:
                                move(North)
                                swap(East)
                                tmp = v38
                                v38 = v39
                                v39 = tmp
                                pos = 38
                            elif edge == 4:
                                move(East)
                                swap(North)
                                tmp = v31
                                v31 = v39
                                v39 = tmp
                                pos = 31
                            else:
                                move(East)
                                swap(South)
                                tmp = v31
                                v31 = v23
                                v23 = tmp
                                pos = 31
                        elif v38 > v39:
                            if v31 > v39:
                                best = v38 - v39
                                edge = 1
                                score = v31 - v39
                                if score > best:
                                    best = score
                                    edge = 4
                                if v23 > v31:
                                    if v23 - v31 > best:
                                        edge = 5
                                if edge == 4:
                                    move(East)
                                    swap(North)
                                    tmp = v31
                                    v31 = v39
                                    v39 = tmp
                                    pos = 31
                                    continue
                                elif edge == 5:
                                    move(East)
                                    swap(South)
                                    tmp = v31
                                    v31 = v23
                                    v23 = tmp
                                    pos = 31
                                    continue
                            elif v23 > v31:
                                if v23 - v31 > v38 - v39:
                                    move(East)
                                    swap(South)
                                    tmp = v31
                                    v31 = v23
                                    v23 = tmp
                                    pos = 31
                                    continue
                            move(North)
                            swap(East)
                            tmp = v38
                            v38 = v39
                            v39 = tmp
                            pos = 38
                        elif v31 > v39:
                            if v23 > v31:
                                if v23 - v31 > v31 - v39:
                                    move(East)
                                    swap(South)
                                    tmp = v31
                                    v31 = v23
                                    v23 = tmp
                                    pos = 31
                                    continue
                            move(East)
                            swap(North)
                            tmp = v31
                            v31 = v39
                            v39 = tmp
                            pos = 31
                        elif v23 > v31:
                            move(East)
                            swap(South)
                            tmp = v31
                            v31 = v23
                            v23 = tmp
                            pos = 31
                        elif v39 > v47:
                            move(East)
                            move(North)
                            swap(North)
                            tmp = v39
                            v39 = v47
                            v47 = tmp
                            pos = 39
                        elif v47 > v55:
                            move(East)
                            move(North)
                            move(North)
                            swap(North)
                            tmp = v47
                            v47 = v55
                            v55 = tmp
                            pos = 47
                        else:
                            break
                else:
                    if pos == 31:
                        if v30 > v31:
                            if v31 > v39:
                                best = v30 - v31
                                edge = 2
                                score = v31 - v39
                                if score > best:
                                    best = score
                                    edge = 4
                                if v23 > v31:
                                    if v23 - v31 > best:
                                        edge = 5
                                if edge == 4:
                                    swap(North)
                                    tmp = v31
                                    v31 = v39
                                    v39 = tmp
                                    continue
                                elif edge == 5:
                                    swap(South)
                                    tmp = v31
                                    v31 = v23
                                    v23 = tmp
                                    continue
                            elif v23 > v31:
                                if v23 - v31 > v30 - v31:
                                    swap(South)
                                    tmp = v31
                                    v31 = v23
                                    v23 = tmp
                                    continue
                            swap(West)
                            tmp = v31
                            v31 = v30
                            v30 = tmp
                        elif v31 > v39:
                            if v23 > v31:
                                if v23 - v31 > v31 - v39:
                                    swap(South)
                                    tmp = v31
                                    v31 = v23
                                    v23 = tmp
                                    continue
                            swap(North)
                            tmp = v31
                            v31 = v39
                            v39 = tmp
                        elif v23 > v31:
                            swap(South)
                            tmp = v31
                            v31 = v23
                            v23 = tmp
                        elif v38 > v39:
                            if v30 > v38:
                                best = v38 - v39
                                edge = 1
                                score = v30 - v38 - 1.67
                                if score > best:
                                    best = score
                                    edge = 3
                                if v39 > v47:
                                    if v39 - v47 > best:
                                        edge = 7
                                if edge == 3:
                                    move(West)
                                    swap(North)
                                    tmp = v30
                                    v30 = v38
                                    v38 = tmp
                                    pos = 30
                                    continue
                                elif edge == 7:
                                    move(North)
                                    swap(North)
                                    tmp = v39
                                    v39 = v47
                                    v47 = tmp
                                    pos = 39
                                    continue
                            elif v39 > v47:
                                if v39 - v47 > v38 - v39:
                                    move(North)
                                    swap(North)
                                    tmp = v39
                                    v39 = v47
                                    v47 = tmp
                                    pos = 39
                                    continue
                            move(North)
                            swap(West)
                            tmp = v39
                            v39 = v38
                            v38 = tmp
                            pos = 39
                        elif v30 > v38:
                            if v39 > v47:
                                if v39 - v47 + 1.67 > v30 - v38:
                                    move(North)
                                    swap(North)
                                    tmp = v39
                                    v39 = v47
                                    v47 = tmp
                                    pos = 39
                                    continue
                            move(West)
                            swap(North)
                            tmp = v30
                            v30 = v38
                            v38 = tmp
                            pos = 30
                        elif v39 > v47:
                            move(North)
                            swap(North)
                            tmp = v39
                            v39 = v47
                            v47 = tmp
                            pos = 39
                        elif v37 > v38:
                            if v47 > v55:
                                if v47 - v55 > v37 - v38:
                                    move(North)
                                    move(North)
                                    swap(North)
                                    tmp = v47
                                    v47 = v55
                                    v55 = tmp
                                    pos = 47
                                    continue
                            move(West)
                            move(North)
                            swap(West)
                            tmp = v38
                            v38 = v37
                            v37 = tmp
                            pos = 38
                        elif v47 > v55:
                            move(North)
                            move(North)
                            swap(North)
                            tmp = v47
                            v47 = v55
                            v55 = tmp
                            pos = 47
                        else:
                            break
                    else:
                        if v37 > v38:
                            swap(East)
                            tmp = v37
                            v37 = v38
                            v38 = tmp
                        elif v38 > v39:
                            if v30 > v38:
                                if v30 - v38 > v38 - v39:
                                    move(East)
                                    swap(South)
                                    tmp = v38
                                    v38 = v30
                                    v30 = tmp
                                    pos = 38
                                    continue
                            move(East)
                            swap(East)
                            tmp = v38
                            v38 = v39
                            v39 = tmp
                            pos = 38
                        elif v30 > v38:
                            move(East)
                            swap(South)
                            tmp = v38
                            v38 = v30
                            v30 = tmp
                            pos = 38
                        elif v30 > v31:
                            if v31 > v39:
                                best = v30 - v31
                                edge = 2
                                score = v31 - v39 + 1.67
                                if score > best:
                                    best = score
                                    edge = 4
                                if v39 > v47:
                                    if v39 - v47 + 1.67 > best:
                                        edge = 7
                                if edge == 4:
                                    move(East)
                                    move(East)
                                    swap(South)
                                    tmp = v39
                                    v39 = v31
                                    v31 = tmp
                                    pos = 39
                                    continue
                                elif edge == 7:
                                    move(East)
                                    move(East)
                                    swap(North)
                                    tmp = v39
                                    v39 = v47
                                    v47 = tmp
                                    pos = 39
                                    continue
                            elif v39 > v47:
                                if v39 - v47 + 1.67 > v30 - v31:
                                    move(East)
                                    move(East)
                                    swap(North)
                                    tmp = v39
                                    v39 = v47
                                    v47 = tmp
                                    pos = 39
                                    continue
                            move(East)
                            move(South)
                            swap(East)
                            tmp = v30
                            v30 = v31
                            v31 = tmp
                            pos = 30
                        elif v31 > v39:
                            if v39 > v47:
                                if v39 - v47 > v31 - v39:
                                    move(East)
                                    move(East)
                                    swap(North)
                                    tmp = v39
                                    v39 = v47
                                    v47 = tmp
                                    pos = 39
                                    continue
                            move(East)
                            move(East)
                            swap(South)
                            tmp = v39
                            v39 = v31
                            v31 = tmp
                            pos = 39
                        elif v39 > v47:
                            move(East)
                            move(East)
                            swap(North)
                            tmp = v39
                            v39 = v47
                            v47 = tmp
                            pos = 39
                        elif v23 > v31:
                            if v47 > v55:
                                if v47 - v55 > v23 - v31:
                                    move(East)
                                    move(East)
                                    move(North)
                                    swap(North)
                                    tmp = v47
                                    v47 = v55
                                    v55 = tmp
                                    pos = 47
                                    continue
                            move(East)
                            move(East)
                            move(South)
                            swap(South)
                            tmp = v31
                            v31 = v23
                            v23 = tmp
                            pos = 31
                        elif v47 > v55:
                            move(East)
                            move(East)
                            move(North)
                            swap(North)
                            tmp = v47
                            v47 = v55
                            v55 = tmp
                            pos = 47
                        else:
                            break
            else:
                if pos < 47:
                    if pos == 38:
                        if v37 > v38:
                            if v38 > v39:
                                best = v37 - v38
                                edge = 0
                                score = v38 - v39
                                if score > best:
                                    best = score
                                    edge = 1
                                if v30 > v38:
                                    if v30 - v38 > best:
                                        edge = 3
                                if edge == 1:
                                    swap(East)
                                    tmp = v38
                                    v38 = v39
                                    v39 = tmp
                                    continue
                                elif edge == 3:
                                    swap(South)
                                    tmp = v38
                                    v38 = v30
                                    v30 = tmp
                                    continue
                            elif v30 > v38:
                                if v30 - v38 > v37 - v38:
                                    swap(South)
                                    tmp = v38
                                    v38 = v30
                                    v30 = tmp
                                    continue
                            swap(West)
                            tmp = v38
                            v38 = v37
                            v37 = tmp
                        elif v38 > v39:
                            if v30 > v38:
                                if v30 - v38 > v38 - v39:
                                    swap(South)
                                    tmp = v38
                                    v38 = v30
                                    v30 = tmp
                                    continue
                            swap(East)
                            tmp = v38
                            v38 = v39
                            v39 = tmp
                        elif v30 > v38:
                            swap(South)
                            tmp = v38
                            v38 = v30
                            v30 = tmp
                        elif v30 > v31:
                            if v31 > v39:
                                best = v30 - v31
                                edge = 2
                                score = v31 - v39 + 1.67
                                if score > best:
                                    best = score
                                    edge = 4
                                if v39 > v47:
                                    if v39 - v47 + 1.67 > best:
                                        edge = 7
                                if edge == 4:
                                    move(East)
                                    swap(South)
                                    tmp = v39
                                    v39 = v31
                                    v31 = tmp
                                    pos = 39
                                    continue
                                elif edge == 7:
                                    move(East)
                                    swap(North)
                                    tmp = v39
                                    v39 = v47
                                    v47 = tmp
                                    pos = 39
                                    continue
                            elif v39 > v47:
                                if v39 - v47 + 1.67 > v30 - v31:
                                    move(East)
                                    swap(North)
                                    tmp = v39
                                    v39 = v47
                                    v47 = tmp
                                    pos = 39
                                    continue
                            move(South)
                            swap(East)
                            tmp = v30
                            v30 = v31
                            v31 = tmp
                            pos = 30
                        elif v31 > v39:
                            if v39 > v47:
                                if v39 - v47 > v31 - v39:
                                    move(East)
                                    swap(North)
                                    tmp = v39
                                    v39 = v47
                                    v47 = tmp
                                    pos = 39
                                    continue
                            move(East)
                            swap(South)
                            tmp = v39
                            v39 = v31
                            v31 = tmp
                            pos = 39
                        elif v39 > v47:
                            move(East)
                            swap(North)
                            tmp = v39
                            v39 = v47
                            v47 = tmp
                            pos = 39
                        elif v23 > v31:
                            if v47 > v55:
                                if v47 - v55 > v23 - v31:
                                    move(East)
                                    move(North)
                                    swap(North)
                                    tmp = v47
                                    v47 = v55
                                    v55 = tmp
                                    pos = 47
                                    continue
                            move(East)
                            move(South)
                            swap(South)
                            tmp = v31
                            v31 = v23
                            v23 = tmp
                            pos = 31
                        elif v47 > v55:
                            move(East)
                            move(North)
                            swap(North)
                            tmp = v47
                            v47 = v55
                            v55 = tmp
                            pos = 47
                        else:
                            break
                    else:
                        if v38 > v39:
                            if v31 > v39:
                                best = v38 - v39
                                edge = 1
                                score = v31 - v39
                                if score > best:
                                    best = score
                                    edge = 4
                                if v39 > v47:
                                    if v39 - v47 > best:
                                        edge = 7
                                if edge == 4:
                                    swap(South)
                                    tmp = v39
                                    v39 = v31
                                    v31 = tmp
                                    continue
                                elif edge == 7:
                                    swap(North)
                                    tmp = v39
                                    v39 = v47
                                    v47 = tmp
                                    continue
                            elif v39 > v47:
                                if v39 - v47 > v38 - v39:
                                    swap(North)
                                    tmp = v39
                                    v39 = v47
                                    v47 = tmp
                                    continue
                            swap(West)
                            tmp = v39
                            v39 = v38
                            v38 = tmp
                        elif v31 > v39:
                            if v39 > v47:
                                if v39 - v47 > v31 - v39:
                                    swap(North)
                                    tmp = v39
                                    v39 = v47
                                    v47 = tmp
                                    continue
                            swap(South)
                            tmp = v39
                            v39 = v31
                            v31 = tmp
                        elif v39 > v47:
                            swap(North)
                            tmp = v39
                            v39 = v47
                            v47 = tmp
                        elif v37 > v38:
                            best = v37 - v38
                            edge = 0
                            if v30 > v31:
                                score = v30 - v31
                                if score > best:
                                    edge = 2
                                    best = score
                            if v30 > v38:
                                score = v30 - v38
                                if score > best:
                                    edge = 3
                                    best = score
                            if v23 > v31:
                                score = v23 - v31
                                if score > best:
                                    edge = 5
                                    best = score
                            if v47 > v55:
                                score = v47 - v55
                                if score > best:
                                    edge = 6
                                    best = score
                            if not edge:
                                move(West)
                                swap(West)
                                tmp = v38
                                v38 = v37
                                v37 = tmp
                                pos = 38
                            elif edge == 2:
                                move(South)
                                swap(West)
                                tmp = v31
                                v31 = v30
                                v30 = tmp
                                pos = 31
                            elif edge == 3:
                                move(West)
                                swap(South)
                                tmp = v38
                                v38 = v30
                                v30 = tmp
                                pos = 38
                            elif edge == 5:
                                move(South)
                                swap(South)
                                tmp = v31
                                v31 = v23
                                v23 = tmp
                                pos = 31
                            else:
                                move(North)
                                swap(North)
                                tmp = v47
                                v47 = v55
                                v55 = tmp
                                pos = 47
                        elif v30 > v31:
                            best = v30 - v31
                            edge = 2
                            if v30 > v38:
                                score = v30 - v38
                                if score > best:
                                    edge = 3
                                    best = score
                            if v23 > v31:
                                score = v23 - v31
                                if score > best:
                                    edge = 5
                                    best = score
                            if v47 > v55:
                                score = v47 - v55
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
                            elif edge == 3:
                                move(West)
                                swap(South)
                                tmp = v38
                                v38 = v30
                                v30 = tmp
                                pos = 38
                            elif edge == 5:
                                move(South)
                                swap(South)
                                tmp = v31
                                v31 = v23
                                v23 = tmp
                                pos = 31
                            else:
                                move(North)
                                swap(North)
                                tmp = v47
                                v47 = v55
                                v55 = tmp
                                pos = 47
                        elif v30 > v38:
                            if v23 > v31:
                                best = v30 - v38
                                edge = 3
                                score = v23 - v31
                                if score > best:
                                    best = score
                                    edge = 5
                                if v47 > v55:
                                    if v47 - v55 > best:
                                        edge = 6
                                if edge == 5:
                                    move(South)
                                    swap(South)
                                    tmp = v31
                                    v31 = v23
                                    v23 = tmp
                                    pos = 31
                                    continue
                                elif edge == 6:
                                    move(North)
                                    swap(North)
                                    tmp = v47
                                    v47 = v55
                                    v55 = tmp
                                    pos = 47
                                    continue
                            elif v47 > v55:
                                if v47 - v55 > v30 - v38:
                                    move(North)
                                    swap(North)
                                    tmp = v47
                                    v47 = v55
                                    v55 = tmp
                                    pos = 47
                                    continue
                            move(West)
                            swap(South)
                            tmp = v38
                            v38 = v30
                            v30 = tmp
                            pos = 38
                        elif v23 > v31:
                            if v47 > v55:
                                if v47 - v55 > v23 - v31:
                                    move(North)
                                    swap(North)
                                    tmp = v47
                                    v47 = v55
                                    v55 = tmp
                                    pos = 47
                                    continue
                            move(South)
                            swap(South)
                            tmp = v31
                            v31 = v23
                            v23 = tmp
                            pos = 31
                        elif v47 > v55:
                            move(North)
                            swap(North)
                            tmp = v47
                            v47 = v55
                            v55 = tmp
                            pos = 47
                        else:
                            break
                else:
                    if pos == 47:
                        if v47 > v55:
                            if v39 > v47:
                                if v39 - v47 > v47 - v55:
                                    swap(South)
                                    tmp = v47
                                    v47 = v39
                                    v39 = tmp
                                    continue
                            swap(North)
                            tmp = v47
                            v47 = v55
                            v55 = tmp
                        elif v39 > v47:
                            swap(South)
                            tmp = v47
                            v47 = v39
                            v39 = tmp
                        elif v38 > v39:
                            if v31 > v39:
                                if v31 - v39 > v38 - v39:
                                    move(South)
                                    swap(South)
                                    tmp = v39
                                    v39 = v31
                                    v31 = tmp
                                    pos = 39
                                    continue
                            move(South)
                            swap(West)
                            tmp = v39
                            v39 = v38
                            v38 = tmp
                            pos = 39
                        elif v31 > v39:
                            move(South)
                            swap(South)
                            tmp = v39
                            v39 = v31
                            v31 = tmp
                            pos = 39
                        elif v37 > v38:
                            best = v37 - v38
                            edge = 0
                            if v30 > v31:
                                score = v30 - v31
                                if score > best:
                                    edge = 2
                                    best = score
                            if v30 > v38:
                                score = v30 - v38
                                if score > best:
                                    edge = 3
                                    best = score
                            if v23 > v31:
                                score = v23 - v31
                                if score > best:
                                    edge = 5
                                    best = score
                            if not edge:
                                move(West)
                                move(South)
                                swap(West)
                                tmp = v38
                                v38 = v37
                                v37 = tmp
                                pos = 38
                            elif edge == 2:
                                move(South)
                                move(South)
                                swap(West)
                                tmp = v31
                                v31 = v30
                                v30 = tmp
                                pos = 31
                            elif edge == 3:
                                move(West)
                                move(South)
                                swap(South)
                                tmp = v38
                                v38 = v30
                                v30 = tmp
                                pos = 38
                            else:
                                move(South)
                                move(South)
                                swap(South)
                                tmp = v31
                                v31 = v23
                                v23 = tmp
                                pos = 31
                        elif v30 > v31:
                            if v30 > v38:
                                best = v30 - v31
                                edge = 2
                                score = v30 - v38
                                if score > best:
                                    best = score
                                    edge = 3
                                if v23 > v31:
                                    if v23 - v31 > best:
                                        edge = 5
                                if edge == 3:
                                    move(West)
                                    move(South)
                                    swap(South)
                                    tmp = v38
                                    v38 = v30
                                    v30 = tmp
                                    pos = 38
                                    continue
                                elif edge == 5:
                                    move(South)
                                    move(South)
                                    swap(South)
                                    tmp = v31
                                    v31 = v23
                                    v23 = tmp
                                    pos = 31
                                    continue
                            elif v23 > v31:
                                if v23 - v31 > v30 - v31:
                                    move(South)
                                    move(South)
                                    swap(South)
                                    tmp = v31
                                    v31 = v23
                                    v23 = tmp
                                    pos = 31
                                    continue
                            move(South)
                            move(South)
                            swap(West)
                            tmp = v31
                            v31 = v30
                            v30 = tmp
                            pos = 31
                        elif v30 > v38:
                            if v23 > v31:
                                if v23 - v31 > v30 - v38:
                                    move(South)
                                    move(South)
                                    swap(South)
                                    tmp = v31
                                    v31 = v23
                                    v23 = tmp
                                    pos = 31
                                    continue
                            move(West)
                            move(South)
                            swap(South)
                            tmp = v38
                            v38 = v30
                            v30 = tmp
                            pos = 38
                        elif v23 > v31:
                            move(South)
                            move(South)
                            swap(South)
                            tmp = v31
                            v31 = v23
                            v23 = tmp
                            pos = 31
                        else:
                            break
                    else:
                        if v47 > v55:
                            swap(South)
                            tmp = v55
                            v55 = v47
                            v47 = tmp
                        elif v39 > v47:
                            move(South)
                            swap(South)
                            tmp = v47
                            v47 = v39
                            v39 = tmp
                            pos = 47
                        elif v38 > v39:
                            if v31 > v39:
                                if v31 - v39 > v38 - v39:
                                    move(South)
                                    move(South)
                                    swap(South)
                                    tmp = v39
                                    v39 = v31
                                    v31 = tmp
                                    pos = 39
                                    continue
                            move(South)
                            move(South)
                            swap(West)
                            tmp = v39
                            v39 = v38
                            v38 = tmp
                            pos = 39
                        elif v31 > v39:
                            move(South)
                            move(South)
                            swap(South)
                            tmp = v39
                            v39 = v31
                            v31 = tmp
                            pos = 39
                        elif v37 > v38:
                            best = v37 - v38
                            edge = 0
                            if v30 > v31:
                                score = v30 - v31
                                if score > best:
                                    edge = 2
                                    best = score
                            if v30 > v38:
                                score = v30 - v38
                                if score > best:
                                    edge = 3
                                    best = score
                            if v23 > v31:
                                score = v23 - v31
                                if score > best:
                                    edge = 5
                                    best = score
                            if not edge:
                                move(West)
                                move(South)
                                move(South)
                                swap(West)
                                tmp = v38
                                v38 = v37
                                v37 = tmp
                                pos = 38
                            elif edge == 2:
                                move(South)
                                move(South)
                                move(South)
                                swap(West)
                                tmp = v31
                                v31 = v30
                                v30 = tmp
                                pos = 31
                            elif edge == 3:
                                move(West)
                                move(South)
                                move(South)
                                swap(South)
                                tmp = v38
                                v38 = v30
                                v30 = tmp
                                pos = 38
                            else:
                                move(South)
                                move(South)
                                move(South)
                                swap(South)
                                tmp = v31
                                v31 = v23
                                v23 = tmp
                                pos = 31
                        elif v30 > v31:
                            if v30 > v38:
                                best = v30 - v31
                                edge = 2
                                score = v30 - v38
                                if score > best:
                                    best = score
                                    edge = 3
                                if v23 > v31:
                                    if v23 - v31 > best:
                                        edge = 5
                                if edge == 3:
                                    move(West)
                                    move(South)
                                    move(South)
                                    swap(South)
                                    tmp = v38
                                    v38 = v30
                                    v30 = tmp
                                    pos = 38
                                    continue
                                elif edge == 5:
                                    move(South)
                                    move(South)
                                    move(South)
                                    swap(South)
                                    tmp = v31
                                    v31 = v23
                                    v23 = tmp
                                    pos = 31
                                    continue
                            elif v23 > v31:
                                if v23 - v31 > v30 - v31:
                                    move(South)
                                    move(South)
                                    move(South)
                                    swap(South)
                                    tmp = v31
                                    v31 = v23
                                    v23 = tmp
                                    pos = 31
                                    continue
                            move(South)
                            move(South)
                            move(South)
                            swap(West)
                            tmp = v31
                            v31 = v30
                            v30 = tmp
                            pos = 31
                        elif v30 > v38:
                            if v23 > v31:
                                if v23 - v31 > v30 - v38:
                                    move(South)
                                    move(South)
                                    move(South)
                                    swap(South)
                                    tmp = v31
                                    v31 = v23
                                    v23 = tmp
                                    pos = 31
                                    continue
                            move(West)
                            move(South)
                            move(South)
                            swap(South)
                            tmp = v38
                            v38 = v30
                            v30 = tmp
                            pos = 38
                        elif v23 > v31:
                            move(South)
                            move(South)
                            move(South)
                            swap(South)
                            tmp = v31
                            v31 = v23
                            v23 = tmp
                            pos = 31
                        else:
                            break
    if pos < 38:
        if pos < 31:
            if pos == 23:
                move(East)
                move(North)
                move(North)
            elif pos == 30:
                move(East)
                move(East)
                move(North)
        else:
            if pos == 31:
                move(East)
                move(North)
            elif pos == 37:
                move(East)
                move(East)
                move(East)
    else:
        if pos < 47:
            if pos == 38:
                move(East)
                move(East)
            elif pos == 39:
                move(East)
        else:
            if pos == 47:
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
    due = born32 + 0.2088
    if due > deadline:
        deadline = due
    plant(Entities.Cactus)
    v32 = measure()
    move(South)
    till()
    plant(Entities.Cactus)
    use_item(Items.Fertilizer, 1)
    v24 = measure()
    if v16 > v24:
        edge = 0
        if v24 > v32:
            if v24 - v32 > v16 - v24:
                edge = 1
        if edge:
            swap(North)
            tmp = v24
            v24 = v32
            v32 = tmp
            if active32:
                active32 = False
                elapsed = get_time() - born32 - 0.035
                if elapsed < 0.208334:
                    due = born32 + 1.0005 - 3.8 * elapsed
                    if deadline < due:
                        deadline = due
            if v16 > v24:
                swap(South)
                tmp = v24
                v24 = v16
                v16 = tmp
                if v24 > v32:
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    if active32:
                        active32 = False
                        elapsed = get_time() - born32 - 0.035
                        if elapsed < 0.208334:
                            due = born32 + 1.0005 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
        else:
            swap(South)
            tmp = v24
            v24 = v16
            v16 = tmp
            if v24 > v32:
                swap(North)
                tmp = v24
                v24 = v32
                v32 = tmp
                if active32:
                    active32 = False
                    elapsed = get_time() - born32 - 0.035
                    if elapsed < 0.208334:
                        due = born32 + 1.0005 - 3.8 * elapsed
                        if deadline < due:
                            deadline = due
                if v16 > v24:
                    swap(South)
                    tmp = v24
                    v24 = v16
                    v16 = tmp
    elif v24 > v32:
        swap(North)
        tmp = v24
        v24 = v32
        v32 = tmp
        if active32:
            active32 = False
            elapsed = get_time() - born32 - 0.035
            if elapsed < 0.208334:
                due = born32 + 1.0005 - 3.8 * elapsed
                if deadline < due:
                    deadline = due
        if v16 > v24:
            swap(South)
            tmp = v24
            v24 = v16
            v16 = tmp
            if v24 > v32:
                swap(North)
                tmp = v24
                v24 = v32
                v32 = tmp
                if active32:
                    active32 = False
                    elapsed = get_time() - born32 - 0.035
                    if elapsed < 0.208334:
                        due = born32 + 1.0005 - 3.8 * elapsed
                        if deadline < due:
                            deadline = due
    if v16 > v24:
        swap(South)
        tmp = v24
        v24 = v16
        v16 = tmp
        pos = 24
        more = True
    elif v16 > v17:
        edge = 0
        if v8 > v16:
            if v8 - v16 > v16 - v17:
                edge = 1
        if edge:
            move(South)
            swap(South)
            tmp = v16
            v16 = v8
            v8 = tmp
            pos = 16
            more = True
        else:
            move(South)
            swap(East)
            tmp = v16
            v16 = v17
            v17 = tmp
            pos = 16
            more = True
    elif v8 > v16:
        move(South)
        swap(South)
        tmp = v16
        v16 = v8
        v8 = tmp
        pos = 16
        more = True
    elif v0 > v8:
        move(South)
        move(South)
        swap(South)
        tmp = v8
        v8 = v0
        v0 = tmp
        pos = 8
        more = True
    else:
        pos = 24
        more = False
    if more:
        while True:
            if pos < 16:
                if not pos:
                    if v0 > v8:
                        swap(North)
                        tmp = v0
                        v0 = v8
                        v8 = tmp
                    elif v8 > v16:
                        move(North)
                        swap(North)
                        tmp = v8
                        v8 = v16
                        v16 = tmp
                        pos = 8
                    elif v16 > v17:
                        if v16 > v24:
                            if v16 - v24 > v16 - v17:
                                move(North)
                                move(North)
                                swap(North)
                                tmp = v16
                                v16 = v24
                                v24 = tmp
                                pos = 16
                                continue
                        move(North)
                        move(North)
                        swap(East)
                        tmp = v16
                        v16 = v17
                        v17 = tmp
                        pos = 16
                    elif v16 > v24:
                        move(North)
                        move(North)
                        swap(North)
                        tmp = v16
                        v16 = v24
                        v24 = tmp
                        pos = 16
                    else:
                        break
                else:
                    if v0 > v8:
                        if v8 > v16:
                            if v8 - v16 > v0 - v8:
                                swap(North)
                                tmp = v8
                                v8 = v16
                                v16 = tmp
                                continue
                        swap(South)
                        tmp = v8
                        v8 = v0
                        v0 = tmp
                    elif v8 > v16:
                        swap(North)
                        tmp = v8
                        v8 = v16
                        v16 = tmp
                    elif v16 > v17:
                        if v16 > v24:
                            if v16 - v24 > v16 - v17:
                                move(North)
                                swap(North)
                                tmp = v16
                                v16 = v24
                                v24 = tmp
                                pos = 16
                                continue
                        move(North)
                        swap(East)
                        tmp = v16
                        v16 = v17
                        v17 = tmp
                        pos = 16
                    elif v16 > v24:
                        move(North)
                        swap(North)
                        tmp = v16
                        v16 = v24
                        v24 = tmp
                        pos = 16
                    else:
                        break
            else:
                if pos == 16:
                    if v16 > v17:
                        if v16 > v24:
                            best = v16 - v17
                            edge = 1
                            score = v16 - v24
                            if score > best:
                                best = score
                                edge = 2
                            if v8 > v16:
                                if v8 - v16 > best:
                                    edge = 3
                            if edge == 2:
                                swap(North)
                                tmp = v16
                                v16 = v24
                                v24 = tmp
                                continue
                            elif edge == 3:
                                swap(South)
                                tmp = v16
                                v16 = v8
                                v8 = tmp
                                continue
                        elif v8 > v16:
                            if v8 - v16 > v16 - v17:
                                swap(South)
                                tmp = v16
                                v16 = v8
                                v8 = tmp
                                continue
                        swap(East)
                        tmp = v16
                        v16 = v17
                        v17 = tmp
                    elif v16 > v24:
                        if v8 > v16:
                            if v8 - v16 > v16 - v24:
                                swap(South)
                                tmp = v16
                                v16 = v8
                                v8 = tmp
                                continue
                        swap(North)
                        tmp = v16
                        v16 = v24
                        v24 = tmp
                    elif v8 > v16:
                        swap(South)
                        tmp = v16
                        v16 = v8
                        v8 = tmp
                    elif v0 > v8:
                        move(South)
                        swap(South)
                        tmp = v8
                        v8 = v0
                        v0 = tmp
                        pos = 8
                    else:
                        break
                elif pos == 17:
                    if v16 > v17:
                        swap(West)
                        tmp = v17
                        v17 = v16
                        v16 = tmp
                    elif v16 > v24:
                        if v8 > v16:
                            if v8 - v16 > v16 - v24:
                                move(West)
                                swap(South)
                                tmp = v16
                                v16 = v8
                                v8 = tmp
                                pos = 16
                                continue
                        move(West)
                        swap(North)
                        tmp = v16
                        v16 = v24
                        v24 = tmp
                        pos = 16
                    elif v8 > v16:
                        move(West)
                        swap(South)
                        tmp = v16
                        v16 = v8
                        v8 = tmp
                        pos = 16
                    elif v0 > v8:
                        move(West)
                        move(South)
                        swap(South)
                        tmp = v8
                        v8 = v0
                        v0 = tmp
                        pos = 8
                    else:
                        break
                else:
                    if v16 > v24:
                        swap(South)
                        tmp = v24
                        v24 = v16
                        v16 = tmp
                    elif v16 > v17:
                        if v8 > v16:
                            if v8 - v16 > v16 - v17:
                                move(South)
                                swap(South)
                                tmp = v16
                                v16 = v8
                                v8 = tmp
                                pos = 16
                                continue
                        move(South)
                        swap(East)
                        tmp = v16
                        v16 = v17
                        v17 = tmp
                        pos = 16
                    elif v8 > v16:
                        move(South)
                        swap(South)
                        tmp = v16
                        v16 = v8
                        v8 = tmp
                        pos = 16
                    elif v0 > v8:
                        move(South)
                        move(South)
                        swap(South)
                        tmp = v8
                        v8 = v0
                        v0 = tmp
                        pos = 8
                    else:
                        break
    if pos < 16:
        if not pos:
            move(East)
            move(North)
            move(North)
            move(North)
        elif pos == 8:
            move(East)
            move(North)
            move(North)
    else:
        if pos == 16:
            move(East)
            move(North)
        elif pos == 17:
            move(North)
        elif pos == 24:
            move(East)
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
    if v17 > v25:
        edge = 0
        if v24 > v25:
            if v24 - v25 > v17 - v25:
                edge = 1
        if edge:
            swap(West)
            tmp = v25
            v25 = v24
            v24 = tmp
            pos = 25
            more = True
        else:
            swap(South)
            tmp = v25
            v25 = v17
            v17 = tmp
            pos = 25
            more = True
    elif v24 > v25:
        swap(West)
        tmp = v25
        v25 = v24
        v24 = tmp
        pos = 25
        more = True
    elif v16 > v17:
        best = v16 - v17
        edge = 1
        if v16 > v24:
            score = v16 - v24
            if score > best:
                edge = 2
                best = score
        if v17 > v18:
            score = v17 - v18
            if score > best:
                edge = 4
                best = score
        if v24 > v32:
            score = v24 - v32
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
            more = True
        elif edge == 2:
            move(West)
            swap(South)
            tmp = v24
            v24 = v16
            v16 = tmp
            pos = 24
            more = True
        elif edge == 4:
            move(South)
            swap(East)
            tmp = v17
            v17 = v18
            v18 = tmp
            pos = 17
            more = True
        else:
            move(West)
            swap(North)
            tmp = v24
            v24 = v32
            v32 = tmp
            if active32:
                active32 = False
                elapsed = get_time() - born32 - 0.035
                if elapsed < 0.208334:
                    due = born32 + 1.0005 - 3.8 * elapsed
                    if deadline < due:
                        deadline = due
            pos = 24
            more = True
    elif v16 > v24:
        best = v16 - v24
        edge = 2
        if v17 > v18:
            score = v17 - v18
            if score > best:
                best = score
                edge = 4
        if v24 > v32:
            if v24 - v32 > best:
                edge = 7
        if edge == 2:
            move(West)
            swap(South)
            tmp = v24
            v24 = v16
            v16 = tmp
            pos = 24
            more = True
        elif edge == 4:
            move(South)
            swap(East)
            tmp = v17
            v17 = v18
            v18 = tmp
            pos = 17
            more = True
        else:
            move(West)
            swap(North)
            tmp = v24
            v24 = v32
            v32 = tmp
            if active32:
                active32 = False
                elapsed = get_time() - born32 - 0.035
                if elapsed < 0.208334:
                    due = born32 + 1.0005 - 3.8 * elapsed
                    if deadline < due:
                        deadline = due
            pos = 24
            more = True
    elif v17 > v18:
        edge = 0
        if v24 > v32:
            if v24 - v32 > v17 - v18:
                edge = 1
        if edge:
            move(West)
            swap(North)
            tmp = v24
            v24 = v32
            v32 = tmp
            if active32:
                active32 = False
                elapsed = get_time() - born32 - 0.035
                if elapsed < 0.208334:
                    due = born32 + 1.0005 - 3.8 * elapsed
                    if deadline < due:
                        deadline = due
            pos = 24
            more = True
        else:
            move(South)
            swap(East)
            tmp = v17
            v17 = v18
            v18 = tmp
            pos = 17
            more = True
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
                due = born32 + 1.0005 - 3.8 * elapsed
                if deadline < due:
                    deadline = due
        pos = 24
        more = True
    elif v8 > v16:
        move(West)
        move(South)
        swap(South)
        tmp = v16
        v16 = v8
        v8 = tmp
        pos = 16
        more = True
    elif v0 > v8:
        move(West)
        move(South)
        move(South)
        swap(South)
        tmp = v8
        v8 = v0
        v0 = tmp
        pos = 8
        more = True
    else:
        pos = 25
        more = False
    if more:
        while True:
            if pos < 18:
                if pos < 16:
                    if not pos:
                        if v0 > v8:
                            swap(North)
                            tmp = v0
                            v0 = v8
                            v8 = tmp
                        elif v8 > v16:
                            move(North)
                            swap(North)
                            tmp = v8
                            v8 = v16
                            v16 = tmp
                            pos = 8
                        elif v16 > v17:
                            if v16 > v24:
                                if v16 - v24 > v16 - v17:
                                    move(North)
                                    move(North)
                                    swap(North)
                                    tmp = v16
                                    v16 = v24
                                    v24 = tmp
                                    pos = 16
                                    continue
                            move(North)
                            move(North)
                            swap(East)
                            tmp = v16
                            v16 = v17
                            v17 = tmp
                            pos = 16
                        elif v16 > v24:
                            move(North)
                            move(North)
                            swap(North)
                            tmp = v16
                            v16 = v24
                            v24 = tmp
                            pos = 16
                        elif v17 > v18:
                            best = v17 - v18
                            edge = 4
                            if v17 > v25:
                                score = v17 - v25
                                if score > best:
                                    edge = 5
                                    best = score
                            if v24 > v25:
                                score = v24 - v25
                                if score > best:
                                    edge = 6
                                    best = score
                            if v24 > v32:
                                score = v24 - v32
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
                            elif edge == 5:
                                move(East)
                                move(North)
                                move(North)
                                swap(North)
                                tmp = v17
                                v17 = v25
                                v25 = tmp
                                pos = 17
                            elif edge == 6:
                                move(North)
                                move(North)
                                move(North)
                                swap(East)
                                tmp = v24
                                v24 = v25
                                v25 = tmp
                                pos = 24
                            else:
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
                                        due = born32 + 1.0005 - 3.8 * elapsed
                                        if deadline < due:
                                            deadline = due
                                pos = 24
                        elif v17 > v25:
                            if v24 > v25:
                                best = v17 - v25
                                edge = 5
                                score = v24 - v25
                                if score > best:
                                    best = score
                                    edge = 6
                                if v24 > v32:
                                    if v24 - v32 > best:
                                        edge = 7
                                if edge == 6:
                                    move(North)
                                    move(North)
                                    move(North)
                                    swap(East)
                                    tmp = v24
                                    v24 = v25
                                    v25 = tmp
                                    pos = 24
                                    continue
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
                                            due = born32 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    pos = 24
                                    continue
                            elif v24 > v32:
                                if v24 - v32 > v17 - v25:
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
                                            due = born32 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    pos = 24
                                    continue
                            move(East)
                            move(North)
                            move(North)
                            swap(North)
                            tmp = v17
                            v17 = v25
                            v25 = tmp
                            pos = 17
                        elif v24 > v25:
                            if v24 > v32:
                                if v24 - v32 > v24 - v25:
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
                                            due = born32 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    pos = 24
                                    continue
                            move(North)
                            move(North)
                            move(North)
                            swap(East)
                            tmp = v24
                            v24 = v25
                            v25 = tmp
                            pos = 24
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
                                    due = born32 + 1.0005 - 3.8 * elapsed
                                    if deadline < due:
                                        deadline = due
                            pos = 24
                        else:
                            break
                    else:
                        if v0 > v8:
                            if v8 > v16:
                                if v8 - v16 > v0 - v8:
                                    swap(North)
                                    tmp = v8
                                    v8 = v16
                                    v16 = tmp
                                    continue
                            swap(South)
                            tmp = v8
                            v8 = v0
                            v0 = tmp
                        elif v8 > v16:
                            swap(North)
                            tmp = v8
                            v8 = v16
                            v16 = tmp
                        elif v16 > v17:
                            if v16 > v24:
                                if v16 - v24 > v16 - v17:
                                    move(North)
                                    swap(North)
                                    tmp = v16
                                    v16 = v24
                                    v24 = tmp
                                    pos = 16
                                    continue
                            move(North)
                            swap(East)
                            tmp = v16
                            v16 = v17
                            v17 = tmp
                            pos = 16
                        elif v16 > v24:
                            move(North)
                            swap(North)
                            tmp = v16
                            v16 = v24
                            v24 = tmp
                            pos = 16
                        elif v17 > v18:
                            best = v17 - v18
                            edge = 4
                            if v17 > v25:
                                score = v17 - v25
                                if score > best:
                                    edge = 5
                                    best = score
                            if v24 > v25:
                                score = v24 - v25
                                if score > best:
                                    edge = 6
                                    best = score
                            if v24 > v32:
                                score = v24 - v32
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
                            elif edge == 5:
                                move(East)
                                move(North)
                                swap(North)
                                tmp = v17
                                v17 = v25
                                v25 = tmp
                                pos = 17
                            elif edge == 6:
                                move(North)
                                move(North)
                                swap(East)
                                tmp = v24
                                v24 = v25
                                v25 = tmp
                                pos = 24
                            else:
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
                                        due = born32 + 1.0005 - 3.8 * elapsed
                                        if deadline < due:
                                            deadline = due
                                pos = 24
                        elif v17 > v25:
                            if v24 > v25:
                                best = v17 - v25
                                edge = 5
                                score = v24 - v25
                                if score > best:
                                    best = score
                                    edge = 6
                                if v24 > v32:
                                    if v24 - v32 > best:
                                        edge = 7
                                if edge == 6:
                                    move(North)
                                    move(North)
                                    swap(East)
                                    tmp = v24
                                    v24 = v25
                                    v25 = tmp
                                    pos = 24
                                    continue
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
                                            due = born32 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    pos = 24
                                    continue
                            elif v24 > v32:
                                if v24 - v32 > v17 - v25:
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
                                            due = born32 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    pos = 24
                                    continue
                            move(East)
                            move(North)
                            swap(North)
                            tmp = v17
                            v17 = v25
                            v25 = tmp
                            pos = 17
                        elif v24 > v25:
                            if v24 > v32:
                                if v24 - v32 > v24 - v25:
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
                                            due = born32 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    pos = 24
                                    continue
                            move(North)
                            move(North)
                            swap(East)
                            tmp = v24
                            v24 = v25
                            v25 = tmp
                            pos = 24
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
                                    due = born32 + 1.0005 - 3.8 * elapsed
                                    if deadline < due:
                                        deadline = due
                            pos = 24
                        else:
                            break
                else:
                    if pos == 16:
                        if v16 > v17:
                            if v16 > v24:
                                best = v16 - v17
                                edge = 1
                                score = v16 - v24
                                if score > best:
                                    best = score
                                    edge = 2
                                if v8 > v16:
                                    if v8 - v16 > best:
                                        edge = 3
                                if edge == 2:
                                    swap(North)
                                    tmp = v16
                                    v16 = v24
                                    v24 = tmp
                                    continue
                                elif edge == 3:
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    continue
                            elif v8 > v16:
                                if v8 - v16 > v16 - v17:
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    continue
                            swap(East)
                            tmp = v16
                            v16 = v17
                            v17 = tmp
                        elif v16 > v24:
                            if v8 > v16:
                                if v8 - v16 > v16 - v24:
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    continue
                            swap(North)
                            tmp = v16
                            v16 = v24
                            v24 = tmp
                        elif v8 > v16:
                            swap(South)
                            tmp = v16
                            v16 = v8
                            v8 = tmp
                        elif v0 > v8:
                            best = v0 - v8
                            edge = 0
                            if v17 > v18:
                                score = v17 - v18 + 1.67
                                if score > best:
                                    edge = 4
                                    best = score
                            if v17 > v25:
                                score = v17 - v25 + 1.67
                                if score > best:
                                    edge = 5
                                    best = score
                            if v24 > v25:
                                score = v24 - v25 + 1.67
                                if score > best:
                                    edge = 6
                                    best = score
                            if v24 > v32:
                                score = v24 - v32 + 1.67
                                if score > best:
                                    edge = 7
                                    best = score
                            if not edge:
                                move(South)
                                swap(South)
                                tmp = v8
                                v8 = v0
                                v0 = tmp
                                pos = 8
                            elif edge == 4:
                                move(East)
                                swap(East)
                                tmp = v17
                                v17 = v18
                                v18 = tmp
                                pos = 17
                            elif edge == 5:
                                move(East)
                                swap(North)
                                tmp = v17
                                v17 = v25
                                v25 = tmp
                                pos = 17
                            elif edge == 6:
                                move(North)
                                swap(East)
                                tmp = v24
                                v24 = v25
                                v25 = tmp
                                pos = 24
                            else:
                                move(North)
                                swap(North)
                                tmp = v24
                                v24 = v32
                                v32 = tmp
                                if active32:
                                    active32 = False
                                    elapsed = get_time() - born32 - 0.035
                                    if elapsed < 0.208334:
                                        due = born32 + 1.0005 - 3.8 * elapsed
                                        if deadline < due:
                                            deadline = due
                                pos = 24
                        elif v17 > v18:
                            best = v17 - v18
                            edge = 4
                            if v17 > v25:
                                score = v17 - v25
                                if score > best:
                                    edge = 5
                                    best = score
                            if v24 > v25:
                                score = v24 - v25
                                if score > best:
                                    edge = 6
                                    best = score
                            if v24 > v32:
                                score = v24 - v32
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
                            elif edge == 5:
                                move(East)
                                swap(North)
                                tmp = v17
                                v17 = v25
                                v25 = tmp
                                pos = 17
                            elif edge == 6:
                                move(North)
                                swap(East)
                                tmp = v24
                                v24 = v25
                                v25 = tmp
                                pos = 24
                            else:
                                move(North)
                                swap(North)
                                tmp = v24
                                v24 = v32
                                v32 = tmp
                                if active32:
                                    active32 = False
                                    elapsed = get_time() - born32 - 0.035
                                    if elapsed < 0.208334:
                                        due = born32 + 1.0005 - 3.8 * elapsed
                                        if deadline < due:
                                            deadline = due
                                pos = 24
                        elif v17 > v25:
                            if v24 > v25:
                                best = v17 - v25
                                edge = 5
                                score = v24 - v25
                                if score > best:
                                    best = score
                                    edge = 6
                                if v24 > v32:
                                    if v24 - v32 > best:
                                        edge = 7
                                if edge == 6:
                                    move(North)
                                    swap(East)
                                    tmp = v24
                                    v24 = v25
                                    v25 = tmp
                                    pos = 24
                                    continue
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
                                            due = born32 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    pos = 24
                                    continue
                            elif v24 > v32:
                                if v24 - v32 > v17 - v25:
                                    move(North)
                                    swap(North)
                                    tmp = v24
                                    v24 = v32
                                    v32 = tmp
                                    if active32:
                                        active32 = False
                                        elapsed = get_time() - born32 - 0.035
                                        if elapsed < 0.208334:
                                            due = born32 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    pos = 24
                                    continue
                            move(East)
                            swap(North)
                            tmp = v17
                            v17 = v25
                            v25 = tmp
                            pos = 17
                        elif v24 > v25:
                            if v24 > v32:
                                if v24 - v32 > v24 - v25:
                                    move(North)
                                    swap(North)
                                    tmp = v24
                                    v24 = v32
                                    v32 = tmp
                                    if active32:
                                        active32 = False
                                        elapsed = get_time() - born32 - 0.035
                                        if elapsed < 0.208334:
                                            due = born32 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    pos = 24
                                    continue
                            move(North)
                            swap(East)
                            tmp = v24
                            v24 = v25
                            v25 = tmp
                            pos = 24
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
                                    due = born32 + 1.0005 - 3.8 * elapsed
                                    if deadline < due:
                                        deadline = due
                            pos = 24
                        else:
                            break
                    else:
                        if v16 > v17:
                            if v17 > v18:
                                best = v16 - v17
                                edge = 1
                                score = v17 - v18
                                if score > best:
                                    best = score
                                    edge = 4
                                if v17 > v25:
                                    if v17 - v25 > best:
                                        edge = 5
                                if edge == 4:
                                    swap(East)
                                    tmp = v17
                                    v17 = v18
                                    v18 = tmp
                                    continue
                                elif edge == 5:
                                    swap(North)
                                    tmp = v17
                                    v17 = v25
                                    v25 = tmp
                                    continue
                            elif v17 > v25:
                                if v17 - v25 > v16 - v17:
                                    swap(North)
                                    tmp = v17
                                    v17 = v25
                                    v25 = tmp
                                    continue
                            swap(West)
                            tmp = v17
                            v17 = v16
                            v16 = tmp
                        elif v17 > v18:
                            if v17 > v25:
                                if v17 - v25 > v17 - v18:
                                    swap(North)
                                    tmp = v17
                                    v17 = v25
                                    v25 = tmp
                                    continue
                            swap(East)
                            tmp = v17
                            v17 = v18
                            v18 = tmp
                        elif v17 > v25:
                            swap(North)
                            tmp = v17
                            v17 = v25
                            v25 = tmp
                        elif v16 > v24:
                            if v8 > v16:
                                best = v16 - v24
                                edge = 2
                                score = v8 - v16
                                if score > best:
                                    best = score
                                    edge = 3
                                if v24 > v25:
                                    if v24 - v25 + 1.67 > best:
                                        edge = 6
                                if edge == 3:
                                    move(West)
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    pos = 16
                                    continue
                                elif edge == 6:
                                    move(North)
                                    swap(West)
                                    tmp = v25
                                    v25 = v24
                                    v24 = tmp
                                    pos = 25
                                    continue
                            elif v24 > v25:
                                if v24 - v25 + 1.67 > v16 - v24:
                                    move(North)
                                    swap(West)
                                    tmp = v25
                                    v25 = v24
                                    v24 = tmp
                                    pos = 25
                                    continue
                            move(West)
                            swap(North)
                            tmp = v16
                            v16 = v24
                            v24 = tmp
                            pos = 16
                        elif v8 > v16:
                            if v24 > v25:
                                if v24 - v25 + 1.67 > v8 - v16:
                                    move(North)
                                    swap(West)
                                    tmp = v25
                                    v25 = v24
                                    v24 = tmp
                                    pos = 25
                                    continue
                            move(West)
                            swap(South)
                            tmp = v16
                            v16 = v8
                            v8 = tmp
                            pos = 16
                        elif v24 > v25:
                            move(North)
                            swap(West)
                            tmp = v25
                            v25 = v24
                            v24 = tmp
                            pos = 25
                        elif v0 > v8:
                            if v24 > v32:
                                if v24 - v32 + 1.67 > v0 - v8:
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
                                            due = born32 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    pos = 24
                                    continue
                            move(West)
                            move(South)
                            swap(South)
                            tmp = v8
                            v8 = v0
                            v0 = tmp
                            pos = 8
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
                                    due = born32 + 1.0005 - 3.8 * elapsed
                                    if deadline < due:
                                        deadline = due
                            pos = 24
                        else:
                            break
            else:
                if pos < 25:
                    if pos == 18:
                        if v17 > v18:
                            swap(West)
                            tmp = v18
                            v18 = v17
                            v17 = tmp
                        elif v16 > v17:
                            if v17 > v25:
                                if v17 - v25 > v16 - v17:
                                    move(West)
                                    swap(North)
                                    tmp = v17
                                    v17 = v25
                                    v25 = tmp
                                    pos = 17
                                    continue
                            move(West)
                            swap(West)
                            tmp = v17
                            v17 = v16
                            v16 = tmp
                            pos = 17
                        elif v17 > v25:
                            move(West)
                            swap(North)
                            tmp = v17
                            v17 = v25
                            v25 = tmp
                            pos = 17
                        elif v16 > v24:
                            if v8 > v16:
                                best = v16 - v24
                                edge = 2
                                score = v8 - v16
                                if score > best:
                                    best = score
                                    edge = 3
                                if v24 > v25:
                                    if v24 - v25 + 1.67 > best:
                                        edge = 6
                                if edge == 3:
                                    move(West)
                                    move(West)
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    pos = 16
                                    continue
                                elif edge == 6:
                                    move(West)
                                    move(North)
                                    swap(West)
                                    tmp = v25
                                    v25 = v24
                                    v24 = tmp
                                    pos = 25
                                    continue
                            elif v24 > v25:
                                if v24 - v25 + 1.67 > v16 - v24:
                                    move(West)
                                    move(North)
                                    swap(West)
                                    tmp = v25
                                    v25 = v24
                                    v24 = tmp
                                    pos = 25
                                    continue
                            move(West)
                            move(West)
                            swap(North)
                            tmp = v16
                            v16 = v24
                            v24 = tmp
                            pos = 16
                        elif v8 > v16:
                            if v24 > v25:
                                if v24 - v25 + 1.67 > v8 - v16:
                                    move(West)
                                    move(North)
                                    swap(West)
                                    tmp = v25
                                    v25 = v24
                                    v24 = tmp
                                    pos = 25
                                    continue
                            move(West)
                            move(West)
                            swap(South)
                            tmp = v16
                            v16 = v8
                            v8 = tmp
                            pos = 16
                        elif v24 > v25:
                            move(West)
                            move(North)
                            swap(West)
                            tmp = v25
                            v25 = v24
                            v24 = tmp
                            pos = 25
                        elif v0 > v8:
                            if v24 > v32:
                                if v24 - v32 + 1.67 > v0 - v8:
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
                                            due = born32 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    pos = 24
                                    continue
                            move(West)
                            move(West)
                            move(South)
                            swap(South)
                            tmp = v8
                            v8 = v0
                            v0 = tmp
                            pos = 8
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
                                    due = born32 + 1.0005 - 3.8 * elapsed
                                    if deadline < due:
                                        deadline = due
                            pos = 24
                        else:
                            break
                    else:
                        if v16 > v24:
                            if v24 > v25:
                                best = v16 - v24
                                edge = 2
                                score = v24 - v25
                                if score > best:
                                    best = score
                                    edge = 6
                                if v24 > v32:
                                    if v24 - v32 > best:
                                        edge = 7
                                if edge == 6:
                                    swap(East)
                                    tmp = v24
                                    v24 = v25
                                    v25 = tmp
                                    continue
                                elif edge == 7:
                                    swap(North)
                                    tmp = v24
                                    v24 = v32
                                    v32 = tmp
                                    if active32:
                                        active32 = False
                                        elapsed = get_time() - born32 - 0.035
                                        if elapsed < 0.208334:
                                            due = born32 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    continue
                            elif v24 > v32:
                                if v24 - v32 > v16 - v24:
                                    swap(North)
                                    tmp = v24
                                    v24 = v32
                                    v32 = tmp
                                    if active32:
                                        active32 = False
                                        elapsed = get_time() - born32 - 0.035
                                        if elapsed < 0.208334:
                                            due = born32 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    continue
                            swap(South)
                            tmp = v24
                            v24 = v16
                            v16 = tmp
                        elif v24 > v25:
                            if v24 > v32:
                                if v24 - v32 > v24 - v25:
                                    swap(North)
                                    tmp = v24
                                    v24 = v32
                                    v32 = tmp
                                    if active32:
                                        active32 = False
                                        elapsed = get_time() - born32 - 0.035
                                        if elapsed < 0.208334:
                                            due = born32 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    continue
                            swap(East)
                            tmp = v24
                            v24 = v25
                            v25 = tmp
                        elif v24 > v32:
                            swap(North)
                            tmp = v24
                            v24 = v32
                            v32 = tmp
                            if active32:
                                active32 = False
                                elapsed = get_time() - born32 - 0.035
                                if elapsed < 0.208334:
                                    due = born32 + 1.0005 - 3.8 * elapsed
                                    if deadline < due:
                                        deadline = due
                        elif v16 > v17:
                            if v8 > v16:
                                best = v16 - v17
                                edge = 1
                                score = v8 - v16
                                if score > best:
                                    best = score
                                    edge = 3
                                if v17 > v25:
                                    if v17 - v25 + 1.67 > best:
                                        edge = 5
                                if edge == 3:
                                    move(South)
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    pos = 16
                                    continue
                                elif edge == 5:
                                    move(East)
                                    swap(South)
                                    tmp = v25
                                    v25 = v17
                                    v17 = tmp
                                    pos = 25
                                    continue
                            elif v17 > v25:
                                if v17 - v25 + 1.67 > v16 - v17:
                                    move(East)
                                    swap(South)
                                    tmp = v25
                                    v25 = v17
                                    v17 = tmp
                                    pos = 25
                                    continue
                            move(South)
                            swap(East)
                            tmp = v16
                            v16 = v17
                            v17 = tmp
                            pos = 16
                        elif v8 > v16:
                            if v17 > v25:
                                if v17 - v25 + 1.67 > v8 - v16:
                                    move(East)
                                    swap(South)
                                    tmp = v25
                                    v25 = v17
                                    v17 = tmp
                                    pos = 25
                                    continue
                            move(South)
                            swap(South)
                            tmp = v16
                            v16 = v8
                            v8 = tmp
                            pos = 16
                        elif v17 > v25:
                            move(East)
                            swap(South)
                            tmp = v25
                            v25 = v17
                            v17 = tmp
                            pos = 25
                        elif v0 > v8:
                            if v17 > v18:
                                if v17 - v18 + 1.67 > v0 - v8:
                                    move(East)
                                    move(South)
                                    swap(East)
                                    tmp = v17
                                    v17 = v18
                                    v18 = tmp
                                    pos = 17
                                    continue
                            move(South)
                            move(South)
                            swap(South)
                            tmp = v8
                            v8 = v0
                            v0 = tmp
                            pos = 8
                        elif v17 > v18:
                            move(East)
                            move(South)
                            swap(East)
                            tmp = v17
                            v17 = v18
                            v18 = tmp
                            pos = 17
                        else:
                            break
                else:
                    if pos == 25:
                        if v17 > v25:
                            if v24 > v25:
                                if v24 - v25 > v17 - v25:
                                    swap(West)
                                    tmp = v25
                                    v25 = v24
                                    v24 = tmp
                                    continue
                            swap(South)
                            tmp = v25
                            v25 = v17
                            v17 = tmp
                        elif v24 > v25:
                            swap(West)
                            tmp = v25
                            v25 = v24
                            v24 = tmp
                        elif v16 > v17:
                            best = v16 - v17
                            edge = 1
                            if v16 > v24:
                                score = v16 - v24
                                if score > best:
                                    edge = 2
                                    best = score
                            if v17 > v18:
                                score = v17 - v18
                                if score > best:
                                    edge = 4
                                    best = score
                            if v24 > v32:
                                score = v24 - v32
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
                            elif edge == 2:
                                move(West)
                                swap(South)
                                tmp = v24
                                v24 = v16
                                v16 = tmp
                                pos = 24
                            elif edge == 4:
                                move(South)
                                swap(East)
                                tmp = v17
                                v17 = v18
                                v18 = tmp
                                pos = 17
                            else:
                                move(West)
                                swap(North)
                                tmp = v24
                                v24 = v32
                                v32 = tmp
                                if active32:
                                    active32 = False
                                    elapsed = get_time() - born32 - 0.035
                                    if elapsed < 0.208334:
                                        due = born32 + 1.0005 - 3.8 * elapsed
                                        if deadline < due:
                                            deadline = due
                                pos = 24
                        elif v16 > v24:
                            if v17 > v18:
                                best = v16 - v24
                                edge = 2
                                score = v17 - v18
                                if score > best:
                                    best = score
                                    edge = 4
                                if v24 > v32:
                                    if v24 - v32 > best:
                                        edge = 7
                                if edge == 4:
                                    move(South)
                                    swap(East)
                                    tmp = v17
                                    v17 = v18
                                    v18 = tmp
                                    pos = 17
                                    continue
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
                                            due = born32 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    pos = 24
                                    continue
                            elif v24 > v32:
                                if v24 - v32 > v16 - v24:
                                    move(West)
                                    swap(North)
                                    tmp = v24
                                    v24 = v32
                                    v32 = tmp
                                    if active32:
                                        active32 = False
                                        elapsed = get_time() - born32 - 0.035
                                        if elapsed < 0.208334:
                                            due = born32 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    pos = 24
                                    continue
                            move(West)
                            swap(South)
                            tmp = v24
                            v24 = v16
                            v16 = tmp
                            pos = 24
                        elif v17 > v18:
                            if v24 > v32:
                                if v24 - v32 > v17 - v18:
                                    move(West)
                                    swap(North)
                                    tmp = v24
                                    v24 = v32
                                    v32 = tmp
                                    if active32:
                                        active32 = False
                                        elapsed = get_time() - born32 - 0.035
                                        if elapsed < 0.208334:
                                            due = born32 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    pos = 24
                                    continue
                            move(South)
                            swap(East)
                            tmp = v17
                            v17 = v18
                            v18 = tmp
                            pos = 17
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
                                    due = born32 + 1.0005 - 3.8 * elapsed
                                    if deadline < due:
                                        deadline = due
                            pos = 24
                        elif v8 > v16:
                            move(West)
                            move(South)
                            swap(South)
                            tmp = v16
                            v16 = v8
                            v8 = tmp
                            pos = 16
                        elif v0 > v8:
                            move(West)
                            move(South)
                            move(South)
                            swap(South)
                            tmp = v8
                            v8 = v0
                            v0 = tmp
                            pos = 8
                        else:
                            break
                    else:
                        if v24 > v32:
                            swap(South)
                            tmp = v32
                            v32 = v24
                            v24 = tmp
                            if active32:
                                active32 = False
                                elapsed = get_time() - born32 - 0.035
                                if elapsed < 0.208334:
                                    due = born32 + 1.0005 - 3.8 * elapsed
                                    if deadline < due:
                                        deadline = due
                        elif v16 > v24:
                            if v24 > v25:
                                if v24 - v25 > v16 - v24:
                                    move(South)
                                    swap(East)
                                    tmp = v24
                                    v24 = v25
                                    v25 = tmp
                                    pos = 24
                                    continue
                            move(South)
                            swap(South)
                            tmp = v24
                            v24 = v16
                            v16 = tmp
                            pos = 24
                        elif v24 > v25:
                            move(South)
                            swap(East)
                            tmp = v24
                            v24 = v25
                            v25 = tmp
                            pos = 24
                        elif v16 > v17:
                            if v8 > v16:
                                best = v16 - v17
                                edge = 1
                                score = v8 - v16
                                if score > best:
                                    best = score
                                    edge = 3
                                if v17 > v25:
                                    if v17 - v25 + 1.67 > best:
                                        edge = 5
                                if edge == 3:
                                    move(South)
                                    move(South)
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    pos = 16
                                    continue
                                elif edge == 5:
                                    move(East)
                                    move(South)
                                    swap(South)
                                    tmp = v25
                                    v25 = v17
                                    v17 = tmp
                                    pos = 25
                                    continue
                            elif v17 > v25:
                                if v17 - v25 + 1.67 > v16 - v17:
                                    move(East)
                                    move(South)
                                    swap(South)
                                    tmp = v25
                                    v25 = v17
                                    v17 = tmp
                                    pos = 25
                                    continue
                            move(South)
                            move(South)
                            swap(East)
                            tmp = v16
                            v16 = v17
                            v17 = tmp
                            pos = 16
                        elif v8 > v16:
                            if v17 > v25:
                                if v17 - v25 + 1.67 > v8 - v16:
                                    move(East)
                                    move(South)
                                    swap(South)
                                    tmp = v25
                                    v25 = v17
                                    v17 = tmp
                                    pos = 25
                                    continue
                            move(South)
                            move(South)
                            swap(South)
                            tmp = v16
                            v16 = v8
                            v8 = tmp
                            pos = 16
                        elif v17 > v25:
                            move(East)
                            move(South)
                            swap(South)
                            tmp = v25
                            v25 = v17
                            v17 = tmp
                            pos = 25
                        elif v0 > v8:
                            if v17 > v18:
                                if v17 - v18 + 1.67 > v0 - v8:
                                    move(East)
                                    move(South)
                                    move(South)
                                    swap(East)
                                    tmp = v17
                                    v17 = v18
                                    v18 = tmp
                                    pos = 17
                                    continue
                            move(South)
                            move(South)
                            move(South)
                            swap(South)
                            tmp = v8
                            v8 = v0
                            v0 = tmp
                            pos = 8
                        elif v17 > v18:
                            move(East)
                            move(South)
                            move(South)
                            swap(East)
                            tmp = v17
                            v17 = v18
                            v18 = tmp
                            pos = 17
                        else:
                            break
    while get_time() < deadline:
        q = 0
    harvest()
    if pos == 25:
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
        if pos < 18:
            if not pos:
                move(North)
                move(North)
            elif pos == 8:
                move(North)
            elif pos == 17:
                move(West)
        else:
            if pos == 18:
                move(West)
                move(West)
            elif pos == 24:
                move(South)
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
        if v16 > v24:
            edge = 0
            if v24 > v32:
                if v24 - v32 > v16 - v24:
                    edge = 1
            if edge:
                swap(North)
                tmp = v24
                v24 = v32
                v32 = tmp
                if v16 > v24:
                    swap(South)
                    tmp = v24
                    v24 = v16
                    v16 = tmp
                    if v24 > v32:
                        swap(North)
                        tmp = v24
                        v24 = v32
                        v32 = tmp
            else:
                swap(South)
                tmp = v24
                v24 = v16
                v16 = tmp
                if v24 > v32:
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
                    if v16 > v24:
                        swap(South)
                        tmp = v24
                        v24 = v16
                        v16 = tmp
        elif v24 > v32:
            swap(North)
            tmp = v24
            v24 = v32
            v32 = tmp
            if v16 > v24:
                swap(South)
                tmp = v24
                v24 = v16
                v16 = tmp
                if v24 > v32:
                    swap(North)
                    tmp = v24
                    v24 = v32
                    v32 = tmp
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
    if v16 > v17:
        edge = 0
        if v17 > v25:
            if v17 - v25 > v16 - v17:
                edge = 1
        if edge:
            swap(North)
            tmp = v17
            v17 = v25
            v25 = tmp
            if v16 > v17:
                swap(West)
                tmp = v17
                v17 = v16
                v16 = tmp
                if v17 > v25:
                    swap(North)
                    tmp = v17
                    v17 = v25
                    v25 = tmp
        else:
            swap(West)
            tmp = v17
            v17 = v16
            v16 = tmp
            if v17 > v25:
                swap(North)
                tmp = v17
                v17 = v25
                v25 = tmp
                if v16 > v17:
                    swap(West)
                    tmp = v17
                    v17 = v16
                    v16 = tmp
    elif v17 > v25:
        swap(North)
        tmp = v17
        v17 = v25
        v25 = tmp
        if v16 > v17:
            swap(West)
            tmp = v17
            v17 = v16
            v16 = tmp
            if v17 > v25:
                swap(North)
                tmp = v17
                v17 = v25
                v25 = tmp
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
    if v37 > v38:
        edge = 0
        if v38 > v39:
            if v38 - v39 > v37 - v38:
                edge = 1
        if edge:
            swap(East)
            tmp = v38
            v38 = v39
            v39 = tmp
            if v37 > v38:
                swap(West)
                tmp = v38
                v38 = v37
                v37 = tmp
                if v38 > v39:
                    swap(East)
                    tmp = v38
                    v38 = v39
                    v39 = tmp
        else:
            swap(West)
            tmp = v38
            v38 = v37
            v37 = tmp
            if v38 > v39:
                swap(East)
                tmp = v38
                v38 = v39
                v39 = tmp
                if v37 > v38:
                    swap(West)
                    tmp = v38
                    v38 = v37
                    v37 = tmp
    elif v38 > v39:
        swap(East)
        tmp = v38
        v38 = v39
        v39 = tmp
        if v37 > v38:
            swap(West)
            tmp = v38
            v38 = v37
            v37 = tmp
            if v38 > v39:
                swap(East)
                tmp = v38
                v38 = v39
                v39 = tmp
    if v38 > v39:
        swap(East)
        tmp = v38
        v38 = v39
        v39 = tmp
        pos = 38
        more = True
    elif v31 > v39:
        move(East)
        swap(South)
        tmp = v39
        v39 = v31
        v31 = tmp
        pos = 39
        more = True
    else:
        pos = 38
        more = False
    if more:
        while True:
            if pos == 31:
                if v31 > v39:
                    swap(North)
                    tmp = v31
                    v31 = v39
                    v39 = tmp
                elif v38 > v39:
                    move(North)
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                    pos = 39
                else:
                    break
            elif pos == 38:
                if v38 > v39:
                    swap(East)
                    tmp = v38
                    v38 = v39
                    v39 = tmp
                elif v31 > v39:
                    move(East)
                    swap(South)
                    tmp = v39
                    v39 = v31
                    v31 = tmp
                    pos = 39
                else:
                    break
            else:
                if v31 > v39:
                    if v38 > v39:
                        if v38 - v39 > v31 - v39:
                            swap(West)
                            tmp = v39
                            v39 = v38
                            v38 = tmp
                            continue
                    swap(South)
                    tmp = v39
                    v39 = v31
                    v31 = tmp
                elif v38 > v39:
                    swap(West)
                    tmp = v39
                    v39 = v38
                    v38 = tmp
                else:
                    break
    if pos == 31:
        move(North)
        move(North)
    elif pos == 38:
        move(East)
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
    if v5 > v13:
        edge = 0
        if v13 > v14:
            if v13 - v14 > v5 - v13:
                edge = 1
        if edge:
            swap(East)
            tmp = v13
            v13 = v14
            v14 = tmp
            if v5 > v13:
                swap(South)
                tmp = v13
                v13 = v5
                v5 = tmp
                if v13 > v14:
                    swap(East)
                    tmp = v13
                    v13 = v14
                    v14 = tmp
        else:
            swap(South)
            tmp = v13
            v13 = v5
            v5 = tmp
            if v13 > v14:
                swap(East)
                tmp = v13
                v13 = v14
                v14 = tmp
                if v5 > v13:
                    swap(South)
                    tmp = v13
                    v13 = v5
                    v5 = tmp
    elif v13 > v14:
        swap(East)
        tmp = v13
        v13 = v14
        v14 = tmp
        if v5 > v13:
            swap(South)
            tmp = v13
            v13 = v5
            v5 = tmp
            if v13 > v14:
                swap(East)
                tmp = v13
                v13 = v14
                v14 = tmp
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
    if v57 > v58:
        edge = 0
        if v58 > v59:
            if v58 - v59 > v57 - v58:
                edge = 1
        if edge:
            swap(East)
            tmp = v58
            v58 = v59
            v59 = tmp
            if v57 > v58:
                swap(West)
                tmp = v58
                v58 = v57
                v57 = tmp
                if v58 > v59:
                    swap(East)
                    tmp = v58
                    v58 = v59
                    v59 = tmp
        else:
            swap(West)
            tmp = v58
            v58 = v57
            v57 = tmp
            if v58 > v59:
                swap(East)
                tmp = v58
                v58 = v59
                v59 = tmp
                if v57 > v58:
                    swap(West)
                    tmp = v58
                    v58 = v57
                    v57 = tmp
    elif v58 > v59:
        swap(East)
        tmp = v58
        v58 = v59
        v59 = tmp
        if v57 > v58:
            swap(West)
            tmp = v58
            v58 = v57
            v57 = tmp
            if v58 > v59:
                swap(East)
                tmp = v58
                v58 = v59
                v59 = tmp
    if v57 > v58:
        edge = 0
        if v58 > v59:
            if v58 - v59 > v57 - v58:
                edge = 1
        if edge:
            swap(East)
            tmp = v58
            v58 = v59
            v59 = tmp
            pos = 58
            more = True
        else:
            swap(West)
            tmp = v58
            v58 = v57
            v57 = tmp
            pos = 58
            more = True
    elif v58 > v59:
        swap(East)
        tmp = v58
        v58 = v59
        v59 = tmp
        pos = 58
        more = True
    elif v49 > v57:
        edge = 0
        if v56 > v57:
            if v56 - v57 > v49 - v57:
                edge = 1
        if edge:
            move(West)
            swap(West)
            tmp = v57
            v57 = v56
            v56 = tmp
            pos = 57
            more = True
        else:
            move(West)
            swap(South)
            tmp = v57
            v57 = v49
            v49 = tmp
            pos = 57
            more = True
    elif v56 > v57:
        move(West)
        swap(West)
        tmp = v57
        v57 = v56
        v56 = tmp
        pos = 57
        more = True
    elif v41 > v49:
        best = v41 - v49
        edge = 0
        if v48 > v49:
            score = v48 - v49
            if score > best:
                best = score
                edge = 2
        if v48 > v56:
            if v48 - v56 > best:
                edge = 3
        if not edge:
            move(West)
            move(South)
            swap(South)
            tmp = v49
            v49 = v41
            v41 = tmp
            pos = 49
            more = True
        elif edge == 2:
            move(West)
            move(South)
            swap(West)
            tmp = v49
            v49 = v48
            v48 = tmp
            pos = 49
            more = True
        else:
            move(West)
            move(West)
            swap(South)
            tmp = v56
            v56 = v48
            v48 = tmp
            pos = 56
            more = True
    elif v48 > v49:
        edge = 0
        if v48 > v56:
            if v48 - v56 > v48 - v49:
                edge = 1
        if edge:
            move(West)
            move(West)
            swap(South)
            tmp = v56
            v56 = v48
            v48 = tmp
            pos = 56
            more = True
        else:
            move(West)
            move(South)
            swap(West)
            tmp = v49
            v49 = v48
            v48 = tmp
            pos = 49
            more = True
    elif v48 > v56:
        move(West)
        move(West)
        swap(South)
        tmp = v56
        v56 = v48
        v48 = tmp
        pos = 56
        more = True
    else:
        pos = 58
        more = False
    if more:
        while True:
            if pos < 56:
                if pos == 41:
                    if v41 > v49:
                        swap(North)
                        tmp = v41
                        v41 = v49
                        v49 = tmp
                    elif v49 > v57:
                        if v48 > v49:
                            if v48 - v49 > v49 - v57:
                                move(North)
                                swap(West)
                                tmp = v49
                                v49 = v48
                                v48 = tmp
                                pos = 49
                                continue
                        move(North)
                        swap(North)
                        tmp = v49
                        v49 = v57
                        v57 = tmp
                        pos = 49
                    elif v48 > v49:
                        move(North)
                        swap(West)
                        tmp = v49
                        v49 = v48
                        v48 = tmp
                        pos = 49
                    elif v48 > v56:
                        if v56 > v57:
                            best = v48 - v56
                            edge = 3
                            score = v56 - v57 + 1.67
                            if score > best:
                                best = score
                                edge = 4
                            if v57 > v58:
                                if v57 - v58 + 1.67 > best:
                                    edge = 5
                            if edge == 4:
                                move(North)
                                move(North)
                                swap(West)
                                tmp = v57
                                v57 = v56
                                v56 = tmp
                                pos = 57
                                continue
                            elif edge == 5:
                                move(North)
                                move(North)
                                swap(East)
                                tmp = v57
                                v57 = v58
                                v58 = tmp
                                pos = 57
                                continue
                        elif v57 > v58:
                            if v57 - v58 + 1.67 > v48 - v56:
                                move(North)
                                move(North)
                                swap(East)
                                tmp = v57
                                v57 = v58
                                v58 = tmp
                                pos = 57
                                continue
                        move(West)
                        move(North)
                        swap(North)
                        tmp = v48
                        v48 = v56
                        v56 = tmp
                        pos = 48
                    elif v56 > v57:
                        if v57 > v58:
                            if v57 - v58 > v56 - v57:
                                move(North)
                                move(North)
                                swap(East)
                                tmp = v57
                                v57 = v58
                                v58 = tmp
                                pos = 57
                                continue
                        move(North)
                        move(North)
                        swap(West)
                        tmp = v57
                        v57 = v56
                        v56 = tmp
                        pos = 57
                    elif v57 > v58:
                        move(North)
                        move(North)
                        swap(East)
                        tmp = v57
                        v57 = v58
                        v58 = tmp
                        pos = 57
                    elif v58 > v59:
                        move(East)
                        move(North)
                        move(North)
                        swap(East)
                        tmp = v58
                        v58 = v59
                        v59 = tmp
                        pos = 58
                    else:
                        break
                elif pos == 48:
                    if v48 > v49:
                        if v48 > v56:
                            if v48 - v56 > v48 - v49:
                                swap(North)
                                tmp = v48
                                v48 = v56
                                v56 = tmp
                                continue
                        swap(East)
                        tmp = v48
                        v48 = v49
                        v49 = tmp
                    elif v48 > v56:
                        swap(North)
                        tmp = v48
                        v48 = v56
                        v56 = tmp
                    elif v41 > v49:
                        if v49 > v57:
                            best = v41 - v49
                            edge = 0
                            score = v49 - v57
                            if score > best:
                                best = score
                                edge = 1
                            if v56 > v57:
                                if v56 - v57 > best:
                                    edge = 4
                            if edge == 1:
                                move(East)
                                swap(North)
                                tmp = v49
                                v49 = v57
                                v57 = tmp
                                pos = 49
                                continue
                            elif edge == 4:
                                move(North)
                                swap(East)
                                tmp = v56
                                v56 = v57
                                v57 = tmp
                                pos = 56
                                continue
                        elif v56 > v57:
                            if v56 - v57 > v41 - v49:
                                move(North)
                                swap(East)
                                tmp = v56
                                v56 = v57
                                v57 = tmp
                                pos = 56
                                continue
                        move(East)
                        swap(South)
                        tmp = v49
                        v49 = v41
                        v41 = tmp
                        pos = 49
                    elif v49 > v57:
                        if v56 > v57:
                            if v56 - v57 > v49 - v57:
                                move(North)
                                swap(East)
                                tmp = v56
                                v56 = v57
                                v57 = tmp
                                pos = 56
                                continue
                        move(East)
                        swap(North)
                        tmp = v49
                        v49 = v57
                        v57 = tmp
                        pos = 49
                    elif v56 > v57:
                        move(North)
                        swap(East)
                        tmp = v56
                        v56 = v57
                        v57 = tmp
                        pos = 56
                    elif v57 > v58:
                        move(East)
                        move(North)
                        swap(East)
                        tmp = v57
                        v57 = v58
                        v58 = tmp
                        pos = 57
                    elif v58 > v59:
                        move(East)
                        move(East)
                        move(North)
                        swap(East)
                        tmp = v58
                        v58 = v59
                        v59 = tmp
                        pos = 58
                    else:
                        break
                else:
                    if v41 > v49:
                        if v49 > v57:
                            best = v41 - v49
                            edge = 0
                            score = v49 - v57
                            if score > best:
                                best = score
                                edge = 1
                            if v48 > v49:
                                if v48 - v49 > best:
                                    edge = 2
                            if edge == 1:
                                swap(North)
                                tmp = v49
                                v49 = v57
                                v57 = tmp
                                continue
                            elif edge == 2:
                                swap(West)
                                tmp = v49
                                v49 = v48
                                v48 = tmp
                                continue
                        elif v48 > v49:
                            if v48 - v49 > v41 - v49:
                                swap(West)
                                tmp = v49
                                v49 = v48
                                v48 = tmp
                                continue
                        swap(South)
                        tmp = v49
                        v49 = v41
                        v41 = tmp
                    elif v49 > v57:
                        if v48 > v49:
                            if v48 - v49 > v49 - v57:
                                swap(West)
                                tmp = v49
                                v49 = v48
                                v48 = tmp
                                continue
                        swap(North)
                        tmp = v49
                        v49 = v57
                        v57 = tmp
                    elif v48 > v49:
                        swap(West)
                        tmp = v49
                        v49 = v48
                        v48 = tmp
                    elif v48 > v56:
                        if v56 > v57:
                            best = v48 - v56
                            edge = 3
                            score = v56 - v57 + 1.67
                            if score > best:
                                best = score
                                edge = 4
                            if v57 > v58:
                                if v57 - v58 + 1.67 > best:
                                    edge = 5
                            if edge == 4:
                                move(North)
                                swap(West)
                                tmp = v57
                                v57 = v56
                                v56 = tmp
                                pos = 57
                                continue
                            elif edge == 5:
                                move(North)
                                swap(East)
                                tmp = v57
                                v57 = v58
                                v58 = tmp
                                pos = 57
                                continue
                        elif v57 > v58:
                            if v57 - v58 + 1.67 > v48 - v56:
                                move(North)
                                swap(East)
                                tmp = v57
                                v57 = v58
                                v58 = tmp
                                pos = 57
                                continue
                        move(West)
                        swap(North)
                        tmp = v48
                        v48 = v56
                        v56 = tmp
                        pos = 48
                    elif v56 > v57:
                        if v57 > v58:
                            if v57 - v58 > v56 - v57:
                                move(North)
                                swap(East)
                                tmp = v57
                                v57 = v58
                                v58 = tmp
                                pos = 57
                                continue
                        move(North)
                        swap(West)
                        tmp = v57
                        v57 = v56
                        v56 = tmp
                        pos = 57
                    elif v57 > v58:
                        move(North)
                        swap(East)
                        tmp = v57
                        v57 = v58
                        v58 = tmp
                        pos = 57
                    elif v58 > v59:
                        move(East)
                        move(North)
                        swap(East)
                        tmp = v58
                        v58 = v59
                        v59 = tmp
                        pos = 58
                    else:
                        break
            else:
                if pos < 58:
                    if pos == 56:
                        if v48 > v56:
                            if v56 > v57:
                                if v56 - v57 > v48 - v56:
                                    swap(East)
                                    tmp = v56
                                    v56 = v57
                                    v57 = tmp
                                    continue
                            swap(South)
                            tmp = v56
                            v56 = v48
                            v48 = tmp
                        elif v56 > v57:
                            swap(East)
                            tmp = v56
                            v56 = v57
                            v57 = tmp
                        elif v49 > v57:
                            if v48 > v49:
                                best = v49 - v57
                                edge = 1
                                score = v48 - v49 - 1.67
                                if score > best:
                                    best = score
                                    edge = 2
                                if v57 > v58:
                                    if v57 - v58 > best:
                                        edge = 5
                                if edge == 2:
                                    move(South)
                                    swap(East)
                                    tmp = v48
                                    v48 = v49
                                    v49 = tmp
                                    pos = 48
                                    continue
                                elif edge == 5:
                                    move(East)
                                    swap(East)
                                    tmp = v57
                                    v57 = v58
                                    v58 = tmp
                                    pos = 57
                                    continue
                            elif v57 > v58:
                                if v57 - v58 > v49 - v57:
                                    move(East)
                                    swap(East)
                                    tmp = v57
                                    v57 = v58
                                    v58 = tmp
                                    pos = 57
                                    continue
                            move(East)
                            swap(South)
                            tmp = v57
                            v57 = v49
                            v49 = tmp
                            pos = 57
                        elif v48 > v49:
                            if v57 > v58:
                                if v57 - v58 + 1.67 > v48 - v49:
                                    move(East)
                                    swap(East)
                                    tmp = v57
                                    v57 = v58
                                    v58 = tmp
                                    pos = 57
                                    continue
                            move(South)
                            swap(East)
                            tmp = v48
                            v48 = v49
                            v49 = tmp
                            pos = 48
                        elif v57 > v58:
                            move(East)
                            swap(East)
                            tmp = v57
                            v57 = v58
                            v58 = tmp
                            pos = 57
                        elif v41 > v49:
                            if v58 > v59:
                                if v58 - v59 > v41 - v49:
                                    move(East)
                                    move(East)
                                    swap(East)
                                    tmp = v58
                                    v58 = v59
                                    v59 = tmp
                                    pos = 58
                                    continue
                            move(East)
                            move(South)
                            swap(South)
                            tmp = v49
                            v49 = v41
                            v41 = tmp
                            pos = 49
                        elif v58 > v59:
                            move(East)
                            move(East)
                            swap(East)
                            tmp = v58
                            v58 = v59
                            v59 = tmp
                            pos = 58
                        else:
                            break
                    else:
                        if v49 > v57:
                            if v56 > v57:
                                best = v49 - v57
                                edge = 1
                                score = v56 - v57
                                if score > best:
                                    best = score
                                    edge = 4
                                if v57 > v58:
                                    if v57 - v58 > best:
                                        edge = 5
                                if edge == 4:
                                    swap(West)
                                    tmp = v57
                                    v57 = v56
                                    v56 = tmp
                                    continue
                                elif edge == 5:
                                    swap(East)
                                    tmp = v57
                                    v57 = v58
                                    v58 = tmp
                                    continue
                            elif v57 > v58:
                                if v57 - v58 > v49 - v57:
                                    swap(East)
                                    tmp = v57
                                    v57 = v58
                                    v58 = tmp
                                    continue
                            swap(South)
                            tmp = v57
                            v57 = v49
                            v49 = tmp
                        elif v56 > v57:
                            if v57 > v58:
                                if v57 - v58 > v56 - v57:
                                    swap(East)
                                    tmp = v57
                                    v57 = v58
                                    v58 = tmp
                                    continue
                            swap(West)
                            tmp = v57
                            v57 = v56
                            v56 = tmp
                        elif v57 > v58:
                            swap(East)
                            tmp = v57
                            v57 = v58
                            v58 = tmp
                        elif v41 > v49:
                            best = v41 - v49
                            edge = 0
                            if v48 > v49:
                                score = v48 - v49
                                if score > best:
                                    edge = 2
                                    best = score
                            if v48 > v56:
                                score = v48 - v56
                                if score > best:
                                    edge = 3
                                    best = score
                            if v58 > v59:
                                score = v58 - v59
                                if score > best:
                                    edge = 6
                                    best = score
                            if not edge:
                                move(South)
                                swap(South)
                                tmp = v49
                                v49 = v41
                                v41 = tmp
                                pos = 49
                            elif edge == 2:
                                move(South)
                                swap(West)
                                tmp = v49
                                v49 = v48
                                v48 = tmp
                                pos = 49
                            elif edge == 3:
                                move(West)
                                swap(South)
                                tmp = v56
                                v56 = v48
                                v48 = tmp
                                pos = 56
                            else:
                                move(East)
                                swap(East)
                                tmp = v58
                                v58 = v59
                                v59 = tmp
                                pos = 58
                        elif v48 > v49:
                            if v48 > v56:
                                best = v48 - v49
                                edge = 2
                                score = v48 - v56
                                if score > best:
                                    best = score
                                    edge = 3
                                if v58 > v59:
                                    if v58 - v59 > best:
                                        edge = 6
                                if edge == 3:
                                    move(West)
                                    swap(South)
                                    tmp = v56
                                    v56 = v48
                                    v48 = tmp
                                    pos = 56
                                    continue
                                elif edge == 6:
                                    move(East)
                                    swap(East)
                                    tmp = v58
                                    v58 = v59
                                    v59 = tmp
                                    pos = 58
                                    continue
                            elif v58 > v59:
                                if v58 - v59 > v48 - v49:
                                    move(East)
                                    swap(East)
                                    tmp = v58
                                    v58 = v59
                                    v59 = tmp
                                    pos = 58
                                    continue
                            move(South)
                            swap(West)
                            tmp = v49
                            v49 = v48
                            v48 = tmp
                            pos = 49
                        elif v48 > v56:
                            if v58 > v59:
                                if v58 - v59 > v48 - v56:
                                    move(East)
                                    swap(East)
                                    tmp = v58
                                    v58 = v59
                                    v59 = tmp
                                    pos = 58
                                    continue
                            move(West)
                            swap(South)
                            tmp = v56
                            v56 = v48
                            v48 = tmp
                            pos = 56
                        elif v58 > v59:
                            move(East)
                            swap(East)
                            tmp = v58
                            v58 = v59
                            v59 = tmp
                            pos = 58
                        else:
                            break
                else:
                    if pos == 58:
                        if v57 > v58:
                            if v58 > v59:
                                if v58 - v59 > v57 - v58:
                                    swap(East)
                                    tmp = v58
                                    v58 = v59
                                    v59 = tmp
                                    continue
                            swap(West)
                            tmp = v58
                            v58 = v57
                            v57 = tmp
                        elif v58 > v59:
                            swap(East)
                            tmp = v58
                            v58 = v59
                            v59 = tmp
                        elif v49 > v57:
                            if v56 > v57:
                                if v56 - v57 > v49 - v57:
                                    move(West)
                                    swap(West)
                                    tmp = v57
                                    v57 = v56
                                    v56 = tmp
                                    pos = 57
                                    continue
                            move(West)
                            swap(South)
                            tmp = v57
                            v57 = v49
                            v49 = tmp
                            pos = 57
                        elif v56 > v57:
                            move(West)
                            swap(West)
                            tmp = v57
                            v57 = v56
                            v56 = tmp
                            pos = 57
                        elif v41 > v49:
                            if v48 > v49:
                                best = v41 - v49
                                edge = 0
                                score = v48 - v49
                                if score > best:
                                    best = score
                                    edge = 2
                                if v48 > v56:
                                    if v48 - v56 > best:
                                        edge = 3
                                if edge == 2:
                                    move(West)
                                    move(South)
                                    swap(West)
                                    tmp = v49
                                    v49 = v48
                                    v48 = tmp
                                    pos = 49
                                    continue
                                elif edge == 3:
                                    move(West)
                                    move(West)
                                    swap(South)
                                    tmp = v56
                                    v56 = v48
                                    v48 = tmp
                                    pos = 56
                                    continue
                            elif v48 > v56:
                                if v48 - v56 > v41 - v49:
                                    move(West)
                                    move(West)
                                    swap(South)
                                    tmp = v56
                                    v56 = v48
                                    v48 = tmp
                                    pos = 56
                                    continue
                            move(West)
                            move(South)
                            swap(South)
                            tmp = v49
                            v49 = v41
                            v41 = tmp
                            pos = 49
                        elif v48 > v49:
                            if v48 > v56:
                                if v48 - v56 > v48 - v49:
                                    move(West)
                                    move(West)
                                    swap(South)
                                    tmp = v56
                                    v56 = v48
                                    v48 = tmp
                                    pos = 56
                                    continue
                            move(West)
                            move(South)
                            swap(West)
                            tmp = v49
                            v49 = v48
                            v48 = tmp
                            pos = 49
                        elif v48 > v56:
                            move(West)
                            move(West)
                            swap(South)
                            tmp = v56
                            v56 = v48
                            v48 = tmp
                            pos = 56
                        else:
                            break
                    else:
                        if v58 > v59:
                            swap(West)
                            tmp = v59
                            v59 = v58
                            v58 = tmp
                        elif v57 > v58:
                            move(West)
                            swap(West)
                            tmp = v58
                            v58 = v57
                            v57 = tmp
                            pos = 58
                        elif v49 > v57:
                            if v56 > v57:
                                if v56 - v57 > v49 - v57:
                                    move(West)
                                    move(West)
                                    swap(West)
                                    tmp = v57
                                    v57 = v56
                                    v56 = tmp
                                    pos = 57
                                    continue
                            move(West)
                            move(West)
                            swap(South)
                            tmp = v57
                            v57 = v49
                            v49 = tmp
                            pos = 57
                        elif v56 > v57:
                            move(West)
                            move(West)
                            swap(West)
                            tmp = v57
                            v57 = v56
                            v56 = tmp
                            pos = 57
                        elif v41 > v49:
                            if v48 > v49:
                                best = v41 - v49
                                edge = 0
                                score = v48 - v49
                                if score > best:
                                    best = score
                                    edge = 2
                                if v48 > v56:
                                    if v48 - v56 > best:
                                        edge = 3
                                if edge == 2:
                                    move(West)
                                    move(West)
                                    move(South)
                                    swap(West)
                                    tmp = v49
                                    v49 = v48
                                    v48 = tmp
                                    pos = 49
                                    continue
                                elif edge == 3:
                                    move(West)
                                    move(West)
                                    move(West)
                                    swap(South)
                                    tmp = v56
                                    v56 = v48
                                    v48 = tmp
                                    pos = 56
                                    continue
                            elif v48 > v56:
                                if v48 - v56 > v41 - v49:
                                    move(West)
                                    move(West)
                                    move(West)
                                    swap(South)
                                    tmp = v56
                                    v56 = v48
                                    v48 = tmp
                                    pos = 56
                                    continue
                            move(West)
                            move(West)
                            move(South)
                            swap(South)
                            tmp = v49
                            v49 = v41
                            v41 = tmp
                            pos = 49
                        elif v48 > v49:
                            if v48 > v56:
                                if v48 - v56 > v48 - v49:
                                    move(West)
                                    move(West)
                                    move(West)
                                    swap(South)
                                    tmp = v56
                                    v56 = v48
                                    v48 = tmp
                                    pos = 56
                                    continue
                            move(West)
                            move(West)
                            move(South)
                            swap(West)
                            tmp = v49
                            v49 = v48
                            v48 = tmp
                            pos = 49
                        elif v48 > v56:
                            move(West)
                            move(West)
                            move(West)
                            swap(South)
                            tmp = v56
                            v56 = v48
                            v48 = tmp
                            pos = 56
                        else:
                            break
    if pos < 56:
        if pos == 41:
            move(North)
            move(North)
            move(North)
        elif pos == 48:
            move(East)
            move(North)
            move(North)
        elif pos == 49:
            move(North)
            move(North)
    else:
        if pos < 58:
            if pos == 56:
                move(East)
                move(North)
            elif pos == 57:
                move(North)
        else:
            if pos == 58:
                move(West)
                move(North)
            elif pos == 59:
                move(West)
                move(West)
                move(North)
    deadline = get_time() + 1.0005
    plant(Entities.Cactus)
    v1 = measure()
    move(West)
    use_item(Items.Water, 4)
    born0 = get_time()
    active0 = True
    due = born0 + 0.2088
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
                due = born0 + 1.0005 - 3.8 * elapsed
                if deadline < due:
                    deadline = due
    move(North)
    plant(Entities.Cactus)
    use_item(Items.Fertilizer, 1)
    v8 = measure()
    if v0 > v8:
        edge = 0
        if v8 > v16:
            if v8 - v16 > v0 - v8:
                edge = 1
        if edge:
            swap(North)
            tmp = v8
            v8 = v16
            v16 = tmp
            if v0 > v8:
                swap(South)
                tmp = v8
                v8 = v0
                v0 = tmp
                if active0:
                    active0 = False
                    elapsed = get_time() - born0 - 0.035
                    if elapsed < 0.208334:
                        due = born0 + 1.0005 - 3.8 * elapsed
                        if deadline < due:
                            deadline = due
                if v8 > v16:
                    swap(North)
                    tmp = v8
                    v8 = v16
                    v16 = tmp
        else:
            swap(South)
            tmp = v8
            v8 = v0
            v0 = tmp
            if active0:
                active0 = False
                elapsed = get_time() - born0 - 0.035
                if elapsed < 0.208334:
                    due = born0 + 1.0005 - 3.8 * elapsed
                    if deadline < due:
                        deadline = due
            if v8 > v16:
                swap(North)
                tmp = v8
                v8 = v16
                v16 = tmp
                if v0 > v8:
                    swap(South)
                    tmp = v8
                    v8 = v0
                    v0 = tmp
                    if active0:
                        active0 = False
                        elapsed = get_time() - born0 - 0.035
                        if elapsed < 0.208334:
                            due = born0 + 1.0005 - 3.8 * elapsed
                            if deadline < due:
                                deadline = due
    elif v8 > v16:
        swap(North)
        tmp = v8
        v8 = v16
        v16 = tmp
        if v0 > v8:
            swap(South)
            tmp = v8
            v8 = v0
            v0 = tmp
            if active0:
                active0 = False
                elapsed = get_time() - born0 - 0.035
                if elapsed < 0.208334:
                    due = born0 + 1.0005 - 3.8 * elapsed
                    if deadline < due:
                        deadline = due
            if v8 > v16:
                swap(North)
                tmp = v8
                v8 = v16
                v16 = tmp
    if v0 > v8:
        edge = 0
        if v8 > v16:
            if v8 - v16 > v0 - v8:
                edge = 1
        if edge:
            swap(North)
            tmp = v8
            v8 = v16
            v16 = tmp
            pos = 8
            more = True
        else:
            swap(South)
            tmp = v8
            v8 = v0
            v0 = tmp
            if active0:
                active0 = False
                elapsed = get_time() - born0 - 0.035
                if elapsed < 0.208334:
                    due = born0 + 1.0005 - 3.8 * elapsed
                    if deadline < due:
                        deadline = due
            pos = 8
            more = True
    elif v8 > v16:
        swap(North)
        tmp = v8
        v8 = v16
        v16 = tmp
        pos = 8
        more = True
    elif v16 > v17:
        edge = 0
        if v16 > v24:
            if v16 - v24 > v16 - v17:
                edge = 1
        if edge:
            move(North)
            swap(North)
            tmp = v16
            v16 = v24
            v24 = tmp
            pos = 16
            more = True
        else:
            move(North)
            swap(East)
            tmp = v16
            v16 = v17
            v17 = tmp
            pos = 16
            more = True
    elif v16 > v24:
        move(North)
        swap(North)
        tmp = v16
        v16 = v24
        v24 = tmp
        pos = 16
        more = True
    elif v24 > v25:
        best = v24 - v25
        edge = 0
        if v24 > v32:
            score = v24 - v32
            if score > best:
                edge = 1
                best = score
        if v17 > v18:
            score = v17 - v18 + 1.67
            if score > best:
                edge = 4
                best = score
        if v17 > v25:
            score = v17 - v25 + 1.67
            if score > best:
                edge = 5
                best = score
        if not edge:
            move(North)
            move(North)
            swap(East)
            tmp = v24
            v24 = v25
            v25 = tmp
            pos = 24
            more = True
        elif edge == 1:
            move(North)
            move(North)
            swap(North)
            tmp = v24
            v24 = v32
            v32 = tmp
            pos = 24
            more = True
        elif edge == 4:
            move(East)
            move(North)
            swap(East)
            tmp = v17
            v17 = v18
            v18 = tmp
            pos = 17
            more = True
        else:
            move(East)
            move(North)
            swap(North)
            tmp = v17
            v17 = v25
            v25 = tmp
            pos = 17
            more = True
    elif v24 > v32:
        best = v24 - v32
        edge = 1
        if v17 > v18:
            score = v17 - v18 + 1.67
            if score > best:
                best = score
                edge = 4
        if v17 > v25:
            if v17 - v25 + 1.67 > best:
                edge = 5
        if edge == 1:
            move(North)
            move(North)
            swap(North)
            tmp = v24
            v24 = v32
            v32 = tmp
            pos = 24
            more = True
        elif edge == 4:
            move(East)
            move(North)
            swap(East)
            tmp = v17
            v17 = v18
            v18 = tmp
            pos = 17
            more = True
        else:
            move(East)
            move(North)
            swap(North)
            tmp = v17
            v17 = v25
            v25 = tmp
            pos = 17
            more = True
    elif v17 > v18:
        edge = 0
        if v17 > v25:
            if v17 - v25 > v17 - v18:
                edge = 1
        if edge:
            move(East)
            move(North)
            swap(North)
            tmp = v17
            v17 = v25
            v25 = tmp
            pos = 17
            more = True
        else:
            move(East)
            move(North)
            swap(East)
            tmp = v17
            v17 = v18
            v18 = tmp
            pos = 17
            more = True
    elif v17 > v25:
        move(East)
        move(North)
        swap(North)
        tmp = v17
        v17 = v25
        v25 = tmp
        pos = 17
        more = True
    else:
        pos = 8
        more = False
    if more:
        while True:
            if pos < 18:
                if pos < 16:
                    if not pos:
                        if v0 > v8:
                            swap(North)
                            tmp = v0
                            v0 = v8
                            v8 = tmp
                            if active0:
                                active0 = False
                                elapsed = get_time() - born0 - 0.035
                                if elapsed < 0.208334:
                                    due = born0 + 1.0005 - 3.8 * elapsed
                                    if deadline < due:
                                        deadline = due
                        elif v8 > v16:
                            move(North)
                            swap(North)
                            tmp = v8
                            v8 = v16
                            v16 = tmp
                            pos = 8
                        elif v16 > v17:
                            if v16 > v24:
                                if v16 - v24 > v16 - v17:
                                    move(North)
                                    move(North)
                                    swap(North)
                                    tmp = v16
                                    v16 = v24
                                    v24 = tmp
                                    pos = 16
                                    continue
                            move(North)
                            move(North)
                            swap(East)
                            tmp = v16
                            v16 = v17
                            v17 = tmp
                            pos = 16
                        elif v16 > v24:
                            move(North)
                            move(North)
                            swap(North)
                            tmp = v16
                            v16 = v24
                            v24 = tmp
                            pos = 16
                        elif v24 > v25:
                            best = v24 - v25
                            edge = 0
                            if v24 > v32:
                                score = v24 - v32
                                if score > best:
                                    edge = 1
                                    best = score
                            if v17 > v18:
                                score = v17 - v18 + 1.67
                                if score > best:
                                    edge = 4
                                    best = score
                            if v17 > v25:
                                score = v17 - v25 + 1.67
                                if score > best:
                                    edge = 5
                                    best = score
                            if not edge:
                                move(North)
                                move(North)
                                move(North)
                                swap(East)
                                tmp = v24
                                v24 = v25
                                v25 = tmp
                                pos = 24
                            elif edge == 1:
                                move(North)
                                move(North)
                                move(North)
                                swap(North)
                                tmp = v24
                                v24 = v32
                                v32 = tmp
                                pos = 24
                            elif edge == 4:
                                move(East)
                                move(North)
                                move(North)
                                swap(East)
                                tmp = v17
                                v17 = v18
                                v18 = tmp
                                pos = 17
                            else:
                                move(East)
                                move(North)
                                move(North)
                                swap(North)
                                tmp = v17
                                v17 = v25
                                v25 = tmp
                                pos = 17
                        elif v24 > v32:
                            if v17 > v18:
                                best = v24 - v32
                                edge = 1
                                score = v17 - v18 + 1.67
                                if score > best:
                                    best = score
                                    edge = 4
                                if v17 > v25:
                                    if v17 - v25 + 1.67 > best:
                                        edge = 5
                                if edge == 4:
                                    move(East)
                                    move(North)
                                    move(North)
                                    swap(East)
                                    tmp = v17
                                    v17 = v18
                                    v18 = tmp
                                    pos = 17
                                    continue
                                elif edge == 5:
                                    move(East)
                                    move(North)
                                    move(North)
                                    swap(North)
                                    tmp = v17
                                    v17 = v25
                                    v25 = tmp
                                    pos = 17
                                    continue
                            elif v17 > v25:
                                if v17 - v25 + 1.67 > v24 - v32:
                                    move(East)
                                    move(North)
                                    move(North)
                                    swap(North)
                                    tmp = v17
                                    v17 = v25
                                    v25 = tmp
                                    pos = 17
                                    continue
                            move(North)
                            move(North)
                            move(North)
                            swap(North)
                            tmp = v24
                            v24 = v32
                            v32 = tmp
                            pos = 24
                        elif v17 > v18:
                            if v17 > v25:
                                if v17 - v25 > v17 - v18:
                                    move(East)
                                    move(North)
                                    move(North)
                                    swap(North)
                                    tmp = v17
                                    v17 = v25
                                    v25 = tmp
                                    pos = 17
                                    continue
                            move(East)
                            move(North)
                            move(North)
                            swap(East)
                            tmp = v17
                            v17 = v18
                            v18 = tmp
                            pos = 17
                        elif v17 > v25:
                            move(East)
                            move(North)
                            move(North)
                            swap(North)
                            tmp = v17
                            v17 = v25
                            v25 = tmp
                            pos = 17
                        else:
                            break
                    else:
                        if v0 > v8:
                            if v8 > v16:
                                if v8 - v16 > v0 - v8:
                                    swap(North)
                                    tmp = v8
                                    v8 = v16
                                    v16 = tmp
                                    continue
                            swap(South)
                            tmp = v8
                            v8 = v0
                            v0 = tmp
                            if active0:
                                active0 = False
                                elapsed = get_time() - born0 - 0.035
                                if elapsed < 0.208334:
                                    due = born0 + 1.0005 - 3.8 * elapsed
                                    if deadline < due:
                                        deadline = due
                        elif v8 > v16:
                            swap(North)
                            tmp = v8
                            v8 = v16
                            v16 = tmp
                        elif v16 > v17:
                            if v16 > v24:
                                if v16 - v24 > v16 - v17:
                                    move(North)
                                    swap(North)
                                    tmp = v16
                                    v16 = v24
                                    v24 = tmp
                                    pos = 16
                                    continue
                            move(North)
                            swap(East)
                            tmp = v16
                            v16 = v17
                            v17 = tmp
                            pos = 16
                        elif v16 > v24:
                            move(North)
                            swap(North)
                            tmp = v16
                            v16 = v24
                            v24 = tmp
                            pos = 16
                        elif v24 > v25:
                            best = v24 - v25
                            edge = 0
                            if v24 > v32:
                                score = v24 - v32
                                if score > best:
                                    edge = 1
                                    best = score
                            if v17 > v18:
                                score = v17 - v18 + 1.67
                                if score > best:
                                    edge = 4
                                    best = score
                            if v17 > v25:
                                score = v17 - v25 + 1.67
                                if score > best:
                                    edge = 5
                                    best = score
                            if not edge:
                                move(North)
                                move(North)
                                swap(East)
                                tmp = v24
                                v24 = v25
                                v25 = tmp
                                pos = 24
                            elif edge == 1:
                                move(North)
                                move(North)
                                swap(North)
                                tmp = v24
                                v24 = v32
                                v32 = tmp
                                pos = 24
                            elif edge == 4:
                                move(East)
                                move(North)
                                swap(East)
                                tmp = v17
                                v17 = v18
                                v18 = tmp
                                pos = 17
                            else:
                                move(East)
                                move(North)
                                swap(North)
                                tmp = v17
                                v17 = v25
                                v25 = tmp
                                pos = 17
                        elif v24 > v32:
                            if v17 > v18:
                                best = v24 - v32
                                edge = 1
                                score = v17 - v18 + 1.67
                                if score > best:
                                    best = score
                                    edge = 4
                                if v17 > v25:
                                    if v17 - v25 + 1.67 > best:
                                        edge = 5
                                if edge == 4:
                                    move(East)
                                    move(North)
                                    swap(East)
                                    tmp = v17
                                    v17 = v18
                                    v18 = tmp
                                    pos = 17
                                    continue
                                elif edge == 5:
                                    move(East)
                                    move(North)
                                    swap(North)
                                    tmp = v17
                                    v17 = v25
                                    v25 = tmp
                                    pos = 17
                                    continue
                            elif v17 > v25:
                                if v17 - v25 + 1.67 > v24 - v32:
                                    move(East)
                                    move(North)
                                    swap(North)
                                    tmp = v17
                                    v17 = v25
                                    v25 = tmp
                                    pos = 17
                                    continue
                            move(North)
                            move(North)
                            swap(North)
                            tmp = v24
                            v24 = v32
                            v32 = tmp
                            pos = 24
                        elif v17 > v18:
                            if v17 > v25:
                                if v17 - v25 > v17 - v18:
                                    move(East)
                                    move(North)
                                    swap(North)
                                    tmp = v17
                                    v17 = v25
                                    v25 = tmp
                                    pos = 17
                                    continue
                            move(East)
                            move(North)
                            swap(East)
                            tmp = v17
                            v17 = v18
                            v18 = tmp
                            pos = 17
                        elif v17 > v25:
                            move(East)
                            move(North)
                            swap(North)
                            tmp = v17
                            v17 = v25
                            v25 = tmp
                            pos = 17
                        else:
                            break
                else:
                    if pos == 16:
                        if v16 > v17:
                            if v16 > v24:
                                best = v16 - v17
                                edge = 2
                                score = v16 - v24
                                if score > best:
                                    best = score
                                    edge = 3
                                if v8 > v16:
                                    if v8 - v16 > best:
                                        edge = 7
                                if edge == 3:
                                    swap(North)
                                    tmp = v16
                                    v16 = v24
                                    v24 = tmp
                                    continue
                                elif edge == 7:
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    continue
                            elif v8 > v16:
                                if v8 - v16 > v16 - v17:
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    continue
                            swap(East)
                            tmp = v16
                            v16 = v17
                            v17 = tmp
                        elif v16 > v24:
                            if v8 > v16:
                                if v8 - v16 > v16 - v24:
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    continue
                            swap(North)
                            tmp = v16
                            v16 = v24
                            v24 = tmp
                        elif v8 > v16:
                            swap(South)
                            tmp = v16
                            v16 = v8
                            v8 = tmp
                        elif v24 > v25:
                            best = v24 - v25
                            edge = 0
                            if v24 > v32:
                                score = v24 - v32
                                if score > best:
                                    edge = 1
                                    best = score
                            if v17 > v18:
                                score = v17 - v18 + 1.67
                                if score > best:
                                    edge = 4
                                    best = score
                            if v17 > v25:
                                score = v17 - v25 + 1.67
                                if score > best:
                                    edge = 5
                                    best = score
                            if v0 > v8:
                                score = v0 - v8 + 1.67
                                if score > best:
                                    edge = 6
                                    best = score
                            if not edge:
                                move(North)
                                swap(East)
                                tmp = v24
                                v24 = v25
                                v25 = tmp
                                pos = 24
                            elif edge == 1:
                                move(North)
                                swap(North)
                                tmp = v24
                                v24 = v32
                                v32 = tmp
                                pos = 24
                            elif edge == 4:
                                move(East)
                                swap(East)
                                tmp = v17
                                v17 = v18
                                v18 = tmp
                                pos = 17
                            elif edge == 5:
                                move(East)
                                swap(North)
                                tmp = v17
                                v17 = v25
                                v25 = tmp
                                pos = 17
                            else:
                                move(South)
                                swap(South)
                                tmp = v8
                                v8 = v0
                                v0 = tmp
                                if active0:
                                    active0 = False
                                    elapsed = get_time() - born0 - 0.035
                                    if elapsed < 0.208334:
                                        due = born0 + 1.0005 - 3.8 * elapsed
                                        if deadline < due:
                                            deadline = due
                                pos = 8
                        elif v24 > v32:
                            best = v24 - v32
                            edge = 1
                            if v17 > v18:
                                score = v17 - v18 + 1.67
                                if score > best:
                                    edge = 4
                                    best = score
                            if v17 > v25:
                                score = v17 - v25 + 1.67
                                if score > best:
                                    edge = 5
                                    best = score
                            if v0 > v8:
                                score = v0 - v8 + 1.67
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
                            elif edge == 4:
                                move(East)
                                swap(East)
                                tmp = v17
                                v17 = v18
                                v18 = tmp
                                pos = 17
                            elif edge == 5:
                                move(East)
                                swap(North)
                                tmp = v17
                                v17 = v25
                                v25 = tmp
                                pos = 17
                            else:
                                move(South)
                                swap(South)
                                tmp = v8
                                v8 = v0
                                v0 = tmp
                                if active0:
                                    active0 = False
                                    elapsed = get_time() - born0 - 0.035
                                    if elapsed < 0.208334:
                                        due = born0 + 1.0005 - 3.8 * elapsed
                                        if deadline < due:
                                            deadline = due
                                pos = 8
                        elif v17 > v18:
                            if v17 > v25:
                                best = v17 - v18
                                edge = 4
                                score = v17 - v25
                                if score > best:
                                    best = score
                                    edge = 5
                                if v0 > v8:
                                    if v0 - v8 > best:
                                        edge = 6
                                if edge == 5:
                                    move(East)
                                    swap(North)
                                    tmp = v17
                                    v17 = v25
                                    v25 = tmp
                                    pos = 17
                                    continue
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
                                            due = born0 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    pos = 8
                                    continue
                            elif v0 > v8:
                                if v0 - v8 > v17 - v18:
                                    move(South)
                                    swap(South)
                                    tmp = v8
                                    v8 = v0
                                    v0 = tmp
                                    if active0:
                                        active0 = False
                                        elapsed = get_time() - born0 - 0.035
                                        if elapsed < 0.208334:
                                            due = born0 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    pos = 8
                                    continue
                            move(East)
                            swap(East)
                            tmp = v17
                            v17 = v18
                            v18 = tmp
                            pos = 17
                        elif v17 > v25:
                            if v0 > v8:
                                if v0 - v8 > v17 - v25:
                                    move(South)
                                    swap(South)
                                    tmp = v8
                                    v8 = v0
                                    v0 = tmp
                                    if active0:
                                        active0 = False
                                        elapsed = get_time() - born0 - 0.035
                                        if elapsed < 0.208334:
                                            due = born0 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    pos = 8
                                    continue
                            move(East)
                            swap(North)
                            tmp = v17
                            v17 = v25
                            v25 = tmp
                            pos = 17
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
                                    due = born0 + 1.0005 - 3.8 * elapsed
                                    if deadline < due:
                                        deadline = due
                            pos = 8
                        else:
                            break
                    else:
                        if v16 > v17:
                            if v17 > v18:
                                best = v16 - v17
                                edge = 2
                                score = v17 - v18
                                if score > best:
                                    best = score
                                    edge = 4
                                if v17 > v25:
                                    if v17 - v25 > best:
                                        edge = 5
                                if edge == 4:
                                    swap(East)
                                    tmp = v17
                                    v17 = v18
                                    v18 = tmp
                                    continue
                                elif edge == 5:
                                    swap(North)
                                    tmp = v17
                                    v17 = v25
                                    v25 = tmp
                                    continue
                            elif v17 > v25:
                                if v17 - v25 > v16 - v17:
                                    swap(North)
                                    tmp = v17
                                    v17 = v25
                                    v25 = tmp
                                    continue
                            swap(West)
                            tmp = v17
                            v17 = v16
                            v16 = tmp
                        elif v17 > v18:
                            if v17 > v25:
                                if v17 - v25 > v17 - v18:
                                    swap(North)
                                    tmp = v17
                                    v17 = v25
                                    v25 = tmp
                                    continue
                            swap(East)
                            tmp = v17
                            v17 = v18
                            v18 = tmp
                        elif v17 > v25:
                            swap(North)
                            tmp = v17
                            v17 = v25
                            v25 = tmp
                        elif v24 > v25:
                            if v16 > v24:
                                best = v24 - v25
                                edge = 0
                                score = v16 - v24
                                if score > best:
                                    best = score
                                    edge = 3
                                if v8 > v16:
                                    if v8 - v16 > best:
                                        edge = 7
                                if edge == 3:
                                    move(West)
                                    swap(North)
                                    tmp = v16
                                    v16 = v24
                                    v24 = tmp
                                    pos = 16
                                    continue
                                elif edge == 7:
                                    move(West)
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    pos = 16
                                    continue
                            elif v8 > v16:
                                if v8 - v16 > v24 - v25:
                                    move(West)
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    pos = 16
                                    continue
                            move(North)
                            swap(West)
                            tmp = v25
                            v25 = v24
                            v24 = tmp
                            pos = 25
                        elif v16 > v24:
                            if v8 > v16:
                                if v8 - v16 > v16 - v24:
                                    move(West)
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    pos = 16
                                    continue
                            move(West)
                            swap(North)
                            tmp = v16
                            v16 = v24
                            v24 = tmp
                            pos = 16
                        elif v8 > v16:
                            move(West)
                            swap(South)
                            tmp = v16
                            v16 = v8
                            v8 = tmp
                            pos = 16
                        elif v24 > v32:
                            if v0 > v8:
                                if v0 - v8 + 1.67 > v24 - v32:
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
                                            due = born0 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    pos = 8
                                    continue
                            move(West)
                            move(North)
                            swap(North)
                            tmp = v24
                            v24 = v32
                            v32 = tmp
                            pos = 24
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
                                    due = born0 + 1.0005 - 3.8 * elapsed
                                    if deadline < due:
                                        deadline = due
                            pos = 8
                        else:
                            break
            else:
                if pos < 25:
                    if pos == 18:
                        if v17 > v18:
                            swap(West)
                            tmp = v18
                            v18 = v17
                            v17 = tmp
                        elif v16 > v17:
                            if v17 > v25:
                                if v17 - v25 > v16 - v17:
                                    move(West)
                                    swap(North)
                                    tmp = v17
                                    v17 = v25
                                    v25 = tmp
                                    pos = 17
                                    continue
                            move(West)
                            swap(West)
                            tmp = v17
                            v17 = v16
                            v16 = tmp
                            pos = 17
                        elif v17 > v25:
                            move(West)
                            swap(North)
                            tmp = v17
                            v17 = v25
                            v25 = tmp
                            pos = 17
                        elif v24 > v25:
                            if v16 > v24:
                                best = v24 - v25
                                edge = 0
                                score = v16 - v24
                                if score > best:
                                    best = score
                                    edge = 3
                                if v8 > v16:
                                    if v8 - v16 > best:
                                        edge = 7
                                if edge == 3:
                                    move(West)
                                    move(West)
                                    swap(North)
                                    tmp = v16
                                    v16 = v24
                                    v24 = tmp
                                    pos = 16
                                    continue
                                elif edge == 7:
                                    move(West)
                                    move(West)
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    pos = 16
                                    continue
                            elif v8 > v16:
                                if v8 - v16 > v24 - v25:
                                    move(West)
                                    move(West)
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    pos = 16
                                    continue
                            move(West)
                            move(North)
                            swap(West)
                            tmp = v25
                            v25 = v24
                            v24 = tmp
                            pos = 25
                        elif v16 > v24:
                            if v8 > v16:
                                if v8 - v16 > v16 - v24:
                                    move(West)
                                    move(West)
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    pos = 16
                                    continue
                            move(West)
                            move(West)
                            swap(North)
                            tmp = v16
                            v16 = v24
                            v24 = tmp
                            pos = 16
                        elif v8 > v16:
                            move(West)
                            move(West)
                            swap(South)
                            tmp = v16
                            v16 = v8
                            v8 = tmp
                            pos = 16
                        elif v24 > v32:
                            if v0 > v8:
                                if v0 - v8 + 1.67 > v24 - v32:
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
                                            due = born0 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    pos = 8
                                    continue
                            move(West)
                            move(West)
                            move(North)
                            swap(North)
                            tmp = v24
                            v24 = v32
                            v32 = tmp
                            pos = 24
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
                                    due = born0 + 1.0005 - 3.8 * elapsed
                                    if deadline < due:
                                        deadline = due
                            pos = 8
                        else:
                            break
                    else:
                        if v24 > v25:
                            if v24 > v32:
                                best = v24 - v25
                                edge = 0
                                score = v24 - v32
                                if score > best:
                                    best = score
                                    edge = 1
                                if v16 > v24:
                                    if v16 - v24 > best:
                                        edge = 3
                                if edge == 1:
                                    swap(North)
                                    tmp = v24
                                    v24 = v32
                                    v32 = tmp
                                    continue
                                elif edge == 3:
                                    swap(South)
                                    tmp = v24
                                    v24 = v16
                                    v16 = tmp
                                    continue
                            elif v16 > v24:
                                if v16 - v24 > v24 - v25:
                                    swap(South)
                                    tmp = v24
                                    v24 = v16
                                    v16 = tmp
                                    continue
                            swap(East)
                            tmp = v24
                            v24 = v25
                            v25 = tmp
                        elif v24 > v32:
                            if v16 > v24:
                                if v16 - v24 > v24 - v32:
                                    swap(South)
                                    tmp = v24
                                    v24 = v16
                                    v16 = tmp
                                    continue
                            swap(North)
                            tmp = v24
                            v24 = v32
                            v32 = tmp
                        elif v16 > v24:
                            swap(South)
                            tmp = v24
                            v24 = v16
                            v16 = tmp
                        elif v16 > v17:
                            if v17 > v25:
                                best = v16 - v17
                                edge = 2
                                score = v17 - v25
                                if score > best:
                                    best = score
                                    edge = 5
                                if v8 > v16:
                                    if v8 - v16 > best:
                                        edge = 7
                                if edge == 5:
                                    move(East)
                                    swap(South)
                                    tmp = v25
                                    v25 = v17
                                    v17 = tmp
                                    pos = 25
                                    continue
                                elif edge == 7:
                                    move(South)
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    pos = 16
                                    continue
                            elif v8 > v16:
                                if v8 - v16 > v16 - v17:
                                    move(South)
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    pos = 16
                                    continue
                            move(South)
                            swap(East)
                            tmp = v16
                            v16 = v17
                            v17 = tmp
                            pos = 16
                        elif v17 > v25:
                            if v8 > v16:
                                if v8 - v16 > v17 - v25:
                                    move(South)
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    pos = 16
                                    continue
                            move(East)
                            swap(South)
                            tmp = v25
                            v25 = v17
                            v17 = tmp
                            pos = 25
                        elif v8 > v16:
                            move(South)
                            swap(South)
                            tmp = v16
                            v16 = v8
                            v8 = tmp
                            pos = 16
                        elif v17 > v18:
                            if v0 > v8:
                                if v0 - v8 > v17 - v18:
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
                                            due = born0 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    pos = 8
                                    continue
                            move(East)
                            move(South)
                            swap(East)
                            tmp = v17
                            v17 = v18
                            v18 = tmp
                            pos = 17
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
                                    due = born0 + 1.0005 - 3.8 * elapsed
                                    if deadline < due:
                                        deadline = due
                            pos = 8
                        else:
                            break
                else:
                    if pos == 25:
                        if v24 > v25:
                            if v17 > v25:
                                if v17 - v25 > v24 - v25:
                                    swap(South)
                                    tmp = v25
                                    v25 = v17
                                    v17 = tmp
                                    continue
                            swap(West)
                            tmp = v25
                            v25 = v24
                            v24 = tmp
                        elif v17 > v25:
                            swap(South)
                            tmp = v25
                            v25 = v17
                            v17 = tmp
                        elif v24 > v32:
                            best = v24 - v32
                            edge = 1
                            if v16 > v17:
                                score = v16 - v17 + 1.67
                                if score > best:
                                    edge = 2
                                    best = score
                            if v16 > v24:
                                score = v16 - v24
                                if score > best:
                                    edge = 3
                                    best = score
                            if v17 > v18:
                                score = v17 - v18 + 1.67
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
                            elif edge == 2:
                                move(South)
                                swap(West)
                                tmp = v17
                                v17 = v16
                                v16 = tmp
                                pos = 17
                            elif edge == 3:
                                move(West)
                                swap(South)
                                tmp = v24
                                v24 = v16
                                v16 = tmp
                                pos = 24
                            else:
                                move(South)
                                swap(East)
                                tmp = v17
                                v17 = v18
                                v18 = tmp
                                pos = 17
                        elif v16 > v17:
                            if v16 > v24:
                                best = v16 - v17
                                edge = 2
                                score = v16 - v24 - 1.67
                                if score > best:
                                    best = score
                                    edge = 3
                                if v17 > v18:
                                    if v17 - v18 > best:
                                        edge = 4
                                if edge == 3:
                                    move(West)
                                    swap(South)
                                    tmp = v24
                                    v24 = v16
                                    v16 = tmp
                                    pos = 24
                                    continue
                                elif edge == 4:
                                    move(South)
                                    swap(East)
                                    tmp = v17
                                    v17 = v18
                                    v18 = tmp
                                    pos = 17
                                    continue
                            elif v17 > v18:
                                if v17 - v18 > v16 - v17:
                                    move(South)
                                    swap(East)
                                    tmp = v17
                                    v17 = v18
                                    v18 = tmp
                                    pos = 17
                                    continue
                            move(South)
                            swap(West)
                            tmp = v17
                            v17 = v16
                            v16 = tmp
                            pos = 17
                        elif v16 > v24:
                            if v17 > v18:
                                if v17 - v18 + 1.67 > v16 - v24:
                                    move(South)
                                    swap(East)
                                    tmp = v17
                                    v17 = v18
                                    v18 = tmp
                                    pos = 17
                                    continue
                            move(West)
                            swap(South)
                            tmp = v24
                            v24 = v16
                            v16 = tmp
                            pos = 24
                        elif v17 > v18:
                            move(South)
                            swap(East)
                            tmp = v17
                            v17 = v18
                            v18 = tmp
                            pos = 17
                        elif v8 > v16:
                            move(West)
                            move(South)
                            swap(South)
                            tmp = v16
                            v16 = v8
                            v8 = tmp
                            pos = 16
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
                                    due = born0 + 1.0005 - 3.8 * elapsed
                                    if deadline < due:
                                        deadline = due
                            pos = 8
                        else:
                            break
                    else:
                        if v24 > v32:
                            swap(South)
                            tmp = v32
                            v32 = v24
                            v24 = tmp
                        elif v24 > v25:
                            if v16 > v24:
                                if v16 - v24 > v24 - v25:
                                    move(South)
                                    swap(South)
                                    tmp = v24
                                    v24 = v16
                                    v16 = tmp
                                    pos = 24
                                    continue
                            move(South)
                            swap(East)
                            tmp = v24
                            v24 = v25
                            v25 = tmp
                            pos = 24
                        elif v16 > v24:
                            move(South)
                            swap(South)
                            tmp = v24
                            v24 = v16
                            v16 = tmp
                            pos = 24
                        elif v16 > v17:
                            if v17 > v25:
                                best = v16 - v17
                                edge = 2
                                score = v17 - v25
                                if score > best:
                                    best = score
                                    edge = 5
                                if v8 > v16:
                                    if v8 - v16 > best:
                                        edge = 7
                                if edge == 5:
                                    move(East)
                                    move(South)
                                    swap(South)
                                    tmp = v25
                                    v25 = v17
                                    v17 = tmp
                                    pos = 25
                                    continue
                                elif edge == 7:
                                    move(South)
                                    move(South)
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    pos = 16
                                    continue
                            elif v8 > v16:
                                if v8 - v16 > v16 - v17:
                                    move(South)
                                    move(South)
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    pos = 16
                                    continue
                            move(South)
                            move(South)
                            swap(East)
                            tmp = v16
                            v16 = v17
                            v17 = tmp
                            pos = 16
                        elif v17 > v25:
                            if v8 > v16:
                                if v8 - v16 > v17 - v25:
                                    move(South)
                                    move(South)
                                    swap(South)
                                    tmp = v16
                                    v16 = v8
                                    v8 = tmp
                                    pos = 16
                                    continue
                            move(East)
                            move(South)
                            swap(South)
                            tmp = v25
                            v25 = v17
                            v17 = tmp
                            pos = 25
                        elif v8 > v16:
                            move(South)
                            move(South)
                            swap(South)
                            tmp = v16
                            v16 = v8
                            v8 = tmp
                            pos = 16
                        elif v17 > v18:
                            if v0 > v8:
                                if v0 - v8 > v17 - v18:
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
                                            due = born0 + 1.0005 - 3.8 * elapsed
                                            if deadline < due:
                                                deadline = due
                                    pos = 8
                                    continue
                            move(East)
                            move(South)
                            move(South)
                            swap(East)
                            tmp = v17
                            v17 = v18
                            v18 = tmp
                            pos = 17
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
                                    due = born0 + 1.0005 - 3.8 * elapsed
                                    if deadline < due:
                                        deadline = due
                            pos = 8
                        else:
                            break
    while True:
        if pos < 25:
            if pos < 17:
                if not pos:
                    if v23 > v31:
                        if v47 > v55:
                            if v47 - v55 > v23 - v31:
                                move(West)
                                move(South)
                                move(South)
                                swap(South)
                                tmp = v55
                                v55 = v47
                                v47 = tmp
                                pos = 55
                                continue
                        move(West)
                        move(North)
                        move(North)
                        swap(North)
                        tmp = v23
                        v23 = v31
                        v31 = tmp
                        pos = 23
                    elif v47 > v55:
                        move(West)
                        move(South)
                        move(South)
                        swap(South)
                        tmp = v55
                        v55 = v47
                        v47 = tmp
                        pos = 55
                    elif v39 > v47:
                        if v31 > v39:
                            if v31 - v39 > v39 - v47:
                                move(West)
                                move(North)
                                move(North)
                                move(North)
                                swap(North)
                                tmp = v31
                                v31 = v39
                                v39 = tmp
                                pos = 31
                                continue
                        move(West)
                        move(South)
                        move(South)
                        move(South)
                        swap(South)
                        tmp = v47
                        v47 = v39
                        v39 = tmp
                        pos = 47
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
                    else:
                        break
                elif pos == 8:
                    if v23 > v31:
                        move(West)
                        move(North)
                        swap(North)
                        tmp = v23
                        v23 = v31
                        v31 = tmp
                        pos = 23
                    elif v31 > v39:
                        move(West)
                        move(North)
                        move(North)
                        swap(North)
                        tmp = v31
                        v31 = v39
                        v39 = tmp
                        pos = 31
                    elif v39 > v47:
                        if v38 > v39:
                            best = v39 - v47
                            edge = 0
                            score = v38 - v39
                            if score > best:
                                best = score
                                edge = 4
                            if v47 > v55:
                                if v47 - v55 + 1.67 > best:
                                    edge = 5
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
                                continue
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
                                continue
                        elif v47 > v55:
                            if v47 - v55 + 1.67 > v39 - v47:
                                move(West)
                                move(South)
                                move(South)
                                move(South)
                                swap(South)
                                tmp = v55
                                v55 = v47
                                v47 = tmp
                                pos = 55
                                continue
                        move(West)
                        move(North)
                        move(North)
                        move(North)
                        swap(North)
                        tmp = v39
                        v39 = v47
                        v47 = tmp
                        pos = 39
                    elif v38 > v39:
                        if v47 > v55:
                            if v47 - v55 + 1.67 > v38 - v39:
                                move(West)
                                move(South)
                                move(South)
                                move(South)
                                swap(South)
                                tmp = v55
                                v55 = v47
                                v47 = tmp
                                pos = 55
                                continue
                        move(West)
                        move(North)
                        move(North)
                        move(North)
                        swap(West)
                        tmp = v39
                        v39 = v38
                        v38 = tmp
                        pos = 39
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
                    else:
                        break
                else:
                    if v23 > v31:
                        move(West)
                        swap(North)
                        tmp = v23
                        v23 = v31
                        v31 = tmp
                        pos = 23
                    elif v31 > v39:
                        move(West)
                        move(North)
                        swap(North)
                        tmp = v31
                        v31 = v39
                        v39 = tmp
                        pos = 31
                    elif v39 > v47:
                        if v38 > v39:
                            if v38 - v39 > v39 - v47:
                                move(West)
                                move(North)
                                move(North)
                                swap(West)
                                tmp = v39
                                v39 = v38
                                v38 = tmp
                                pos = 39
                                continue
                        move(West)
                        move(North)
                        move(North)
                        swap(North)
                        tmp = v39
                        v39 = v47
                        v47 = tmp
                        pos = 39
                    elif v38 > v39:
                        move(West)
                        move(North)
                        move(North)
                        swap(West)
                        tmp = v39
                        v39 = v38
                        v38 = tmp
                        pos = 39
                    elif v37 > v38:
                        if v47 > v55:
                            if v47 - v55 > v37 - v38:
                                move(West)
                                move(North)
                                move(North)
                                move(North)
                                swap(North)
                                tmp = v47
                                v47 = v55
                                v55 = tmp
                                pos = 47
                                continue
                        move(West)
                        move(West)
                        move(North)
                        move(North)
                        swap(West)
                        tmp = v38
                        v38 = v37
                        v37 = tmp
                        pos = 38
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
                    else:
                        break
            else:
                if pos < 23:
                    if pos == 17:
                        if v23 > v31:
                            move(West)
                            move(West)
                            swap(North)
                            tmp = v23
                            v23 = v31
                            v31 = tmp
                            pos = 23
                        elif v31 > v39:
                            move(West)
                            move(West)
                            move(North)
                            swap(North)
                            tmp = v31
                            v31 = v39
                            v39 = tmp
                            pos = 31
                        elif v39 > v47:
                            if v38 > v39:
                                if v38 - v39 > v39 - v47:
                                    move(West)
                                    move(West)
                                    move(North)
                                    move(North)
                                    swap(West)
                                    tmp = v39
                                    v39 = v38
                                    v38 = tmp
                                    pos = 39
                                    continue
                            move(West)
                            move(West)
                            move(North)
                            move(North)
                            swap(North)
                            tmp = v39
                            v39 = v47
                            v47 = tmp
                            pos = 39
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
                        elif v37 > v38:
                            if v47 > v55:
                                if v47 - v55 > v37 - v38:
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
                                    continue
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
                        else:
                            break
                    else:
                        if v23 > v31:
                            move(West)
                            move(West)
                            move(West)
                            swap(North)
                            tmp = v23
                            v23 = v31
                            v31 = tmp
                            pos = 23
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
                        elif v39 > v47:
                            if v37 > v38:
                                best = v39 - v47
                                edge = 0
                                score = v37 - v38 + 1.67
                                if score > best:
                                    best = score
                                    edge = 3
                                if v38 > v39:
                                    if v38 - v39 > best:
                                        edge = 4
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
                                    continue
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
                                    continue
                            elif v38 > v39:
                                if v38 - v39 > v39 - v47:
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
                                    continue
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
                        elif v37 > v38:
                            if v38 > v39:
                                if v38 - v39 - 1.67 > v37 - v38:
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
                                    continue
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
                        else:
                            break
                else:
                    if pos == 23:
                        if v23 > v31:
                            swap(North)
                            tmp = v23
                            v23 = v31
                            v31 = tmp
                        elif v31 > v39:
                            move(North)
                            swap(North)
                            tmp = v31
                            v31 = v39
                            v39 = tmp
                            pos = 31
                        elif v39 > v47:
                            if v38 > v39:
                                if v38 - v39 > v39 - v47:
                                    move(North)
                                    move(North)
                                    swap(West)
                                    tmp = v39
                                    v39 = v38
                                    v38 = tmp
                                    pos = 39
                                    continue
                            move(North)
                            move(North)
                            swap(North)
                            tmp = v39
                            v39 = v47
                            v47 = tmp
                            pos = 39
                        elif v38 > v39:
                            move(North)
                            move(North)
                            swap(West)
                            tmp = v39
                            v39 = v38
                            v38 = tmp
                            pos = 39
                        elif v37 > v38:
                            if v47 > v55:
                                if v47 - v55 > v37 - v38:
                                    move(North)
                                    move(North)
                                    move(North)
                                    swap(North)
                                    tmp = v47
                                    v47 = v55
                                    v55 = tmp
                                    pos = 47
                                    continue
                            move(West)
                            move(North)
                            move(North)
                            swap(West)
                            tmp = v38
                            v38 = v37
                            v37 = tmp
                            pos = 38
                        elif v47 > v55:
                            move(North)
                            move(North)
                            move(North)
                            swap(North)
                            tmp = v47
                            v47 = v55
                            v55 = tmp
                            pos = 47
                        else:
                            break
                    else:
                        if v31 > v39:
                            if v23 > v31:
                                if v23 - v31 > v31 - v39:
                                    move(West)
                                    swap(South)
                                    tmp = v31
                                    v31 = v23
                                    v23 = tmp
                                    pos = 31
                                    continue
                            move(West)
                            swap(North)
                            tmp = v31
                            v31 = v39
                            v39 = tmp
                            pos = 31
                        elif v23 > v31:
                            move(West)
                            swap(South)
                            tmp = v31
                            v31 = v23
                            v23 = tmp
                            pos = 31
                        elif v39 > v47:
                            if v38 > v39:
                                if v38 - v39 > v39 - v47:
                                    move(West)
                                    move(North)
                                    swap(West)
                                    tmp = v39
                                    v39 = v38
                                    v38 = tmp
                                    pos = 39
                                    continue
                            move(West)
                            move(North)
                            swap(North)
                            tmp = v39
                            v39 = v47
                            v47 = tmp
                            pos = 39
                        elif v38 > v39:
                            move(West)
                            move(North)
                            swap(West)
                            tmp = v39
                            v39 = v38
                            v38 = tmp
                            pos = 39
                        elif v37 > v38:
                            if v47 > v55:
                                if v47 - v55 > v37 - v38:
                                    move(West)
                                    move(North)
                                    move(North)
                                    swap(North)
                                    tmp = v47
                                    v47 = v55
                                    v55 = tmp
                                    pos = 47
                                    continue
                            move(West)
                            move(West)
                            move(North)
                            swap(West)
                            tmp = v38
                            v38 = v37
                            v37 = tmp
                            pos = 38
                        elif v47 > v55:
                            move(West)
                            move(North)
                            move(North)
                            swap(North)
                            tmp = v47
                            v47 = v55
                            v55 = tmp
                            pos = 47
                        else:
                            break
        else:
            if pos < 38:
                if pos < 32:
                    if pos == 25:
                        if v31 > v39:
                            if v23 > v31:
                                if v23 - v31 > v31 - v39:
                                    move(West)
                                    move(West)
                                    swap(South)
                                    tmp = v31
                                    v31 = v23
                                    v23 = tmp
                                    pos = 31
                                    continue
                            move(West)
                            move(West)
                            swap(North)
                            tmp = v31
                            v31 = v39
                            v39 = tmp
                            pos = 31
                        elif v23 > v31:
                            move(West)
                            move(West)
                            swap(South)
                            tmp = v31
                            v31 = v23
                            v23 = tmp
                            pos = 31
                        elif v39 > v47:
                            if v38 > v39:
                                if v38 - v39 > v39 - v47:
                                    move(West)
                                    move(West)
                                    move(North)
                                    swap(West)
                                    tmp = v39
                                    v39 = v38
                                    v38 = tmp
                                    pos = 39
                                    continue
                            move(West)
                            move(West)
                            move(North)
                            swap(North)
                            tmp = v39
                            v39 = v47
                            v47 = tmp
                            pos = 39
                        elif v38 > v39:
                            move(West)
                            move(West)
                            move(North)
                            swap(West)
                            tmp = v39
                            v39 = v38
                            v38 = tmp
                            pos = 39
                        elif v37 > v38:
                            if v47 > v55:
                                if v47 - v55 > v37 - v38:
                                    move(West)
                                    move(West)
                                    move(North)
                                    move(North)
                                    swap(North)
                                    tmp = v47
                                    v47 = v55
                                    v55 = tmp
                                    pos = 47
                                    continue
                            move(West)
                            move(West)
                            move(West)
                            move(North)
                            swap(West)
                            tmp = v38
                            v38 = v37
                            v37 = tmp
                            pos = 38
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
                        else:
                            break
                    else:
                        if v31 > v39:
                            if v23 > v31:
                                if v23 - v31 > v31 - v39:
                                    swap(South)
                                    tmp = v31
                                    v31 = v23
                                    v23 = tmp
                                    continue
                            swap(North)
                            tmp = v31
                            v31 = v39
                            v39 = tmp
                        elif v23 > v31:
                            swap(South)
                            tmp = v31
                            v31 = v23
                            v23 = tmp
                        elif v39 > v47:
                            if v38 > v39:
                                if v38 - v39 > v39 - v47:
                                    move(North)
                                    swap(West)
                                    tmp = v39
                                    v39 = v38
                                    v38 = tmp
                                    pos = 39
                                    continue
                            move(North)
                            swap(North)
                            tmp = v39
                            v39 = v47
                            v47 = tmp
                            pos = 39
                        elif v38 > v39:
                            move(North)
                            swap(West)
                            tmp = v39
                            v39 = v38
                            v38 = tmp
                            pos = 39
                        elif v37 > v38:
                            if v47 > v55:
                                if v47 - v55 > v37 - v38:
                                    move(North)
                                    move(North)
                                    swap(North)
                                    tmp = v47
                                    v47 = v55
                                    v55 = tmp
                                    pos = 47
                                    continue
                            move(West)
                            move(North)
                            swap(West)
                            tmp = v38
                            v38 = v37
                            v37 = tmp
                            pos = 38
                        elif v47 > v55:
                            move(North)
                            move(North)
                            swap(North)
                            tmp = v47
                            v47 = v55
                            v55 = tmp
                            pos = 47
                        else:
                            break
                else:
                    if pos == 32:
                        if v39 > v47:
                            if v31 > v39:
                                best = v39 - v47
                                edge = 0
                                score = v31 - v39
                                if score > best:
                                    best = score
                                    edge = 1
                                if v38 > v39:
                                    if v38 - v39 > best:
                                        edge = 4
                                if edge == 1:
                                    move(West)
                                    swap(South)
                                    tmp = v39
                                    v39 = v31
                                    v31 = tmp
                                    pos = 39
                                    continue
                                elif edge == 4:
                                    move(West)
                                    swap(West)
                                    tmp = v39
                                    v39 = v38
                                    v38 = tmp
                                    pos = 39
                                    continue
                            elif v38 > v39:
                                if v38 - v39 > v39 - v47:
                                    move(West)
                                    swap(West)
                                    tmp = v39
                                    v39 = v38
                                    v38 = tmp
                                    pos = 39
                                    continue
                            move(West)
                            swap(North)
                            tmp = v39
                            v39 = v47
                            v47 = tmp
                            pos = 39
                        elif v31 > v39:
                            if v38 > v39:
                                if v38 - v39 > v31 - v39:
                                    move(West)
                                    swap(West)
                                    tmp = v39
                                    v39 = v38
                                    v38 = tmp
                                    pos = 39
                                    continue
                            move(West)
                            swap(South)
                            tmp = v39
                            v39 = v31
                            v31 = tmp
                            pos = 39
                        elif v38 > v39:
                            move(West)
                            swap(West)
                            tmp = v39
                            v39 = v38
                            v38 = tmp
                            pos = 39
                        elif v23 > v31:
                            if v37 > v38:
                                best = v23 - v31
                                edge = 2
                                score = v37 - v38
                                if score > best:
                                    best = score
                                    edge = 3
                                if v47 > v55:
                                    if v47 - v55 > best:
                                        edge = 5
                                if edge == 3:
                                    move(West)
                                    move(West)
                                    swap(West)
                                    tmp = v38
                                    v38 = v37
                                    v37 = tmp
                                    pos = 38
                                    continue
                                elif edge == 5:
                                    move(West)
                                    move(North)
                                    swap(North)
                                    tmp = v47
                                    v47 = v55
                                    v55 = tmp
                                    pos = 47
                                    continue
                            elif v47 > v55:
                                if v47 - v55 > v23 - v31:
                                    move(West)
                                    move(North)
                                    swap(North)
                                    tmp = v47
                                    v47 = v55
                                    v55 = tmp
                                    pos = 47
                                    continue
                            move(West)
                            move(South)
                            swap(South)
                            tmp = v31
                            v31 = v23
                            v23 = tmp
                            pos = 31
                        elif v37 > v38:
                            if v47 > v55:
                                if v47 - v55 > v37 - v38:
                                    move(West)
                                    move(North)
                                    swap(North)
                                    tmp = v47
                                    v47 = v55
                                    v55 = tmp
                                    pos = 47
                                    continue
                            move(West)
                            move(West)
                            swap(West)
                            tmp = v38
                            v38 = v37
                            v37 = tmp
                            pos = 38
                        elif v47 > v55:
                            move(West)
                            move(North)
                            swap(North)
                            tmp = v47
                            v47 = v55
                            v55 = tmp
                            pos = 47
                        else:
                            break
                    else:
                        if v37 > v38:
                            swap(East)
                            tmp = v37
                            v37 = v38
                            v38 = tmp
                        elif v38 > v39:
                            move(East)
                            swap(East)
                            tmp = v38
                            v38 = v39
                            v39 = tmp
                            pos = 38
                        elif v39 > v47:
                            if v31 > v39:
                                if v31 - v39 > v39 - v47:
                                    move(East)
                                    move(East)
                                    swap(South)
                                    tmp = v39
                                    v39 = v31
                                    v31 = tmp
                                    pos = 39
                                    continue
                            move(East)
                            move(East)
                            swap(North)
                            tmp = v39
                            v39 = v47
                            v47 = tmp
                            pos = 39
                        elif v31 > v39:
                            move(East)
                            move(East)
                            swap(South)
                            tmp = v39
                            v39 = v31
                            v31 = tmp
                            pos = 39
                        elif v23 > v31:
                            if v47 > v55:
                                if v47 - v55 > v23 - v31:
                                    move(East)
                                    move(East)
                                    move(North)
                                    swap(North)
                                    tmp = v47
                                    v47 = v55
                                    v55 = tmp
                                    pos = 47
                                    continue
                            move(East)
                            move(East)
                            move(South)
                            swap(South)
                            tmp = v31
                            v31 = v23
                            v23 = tmp
                            pos = 31
                        elif v47 > v55:
                            move(East)
                            move(East)
                            move(North)
                            swap(North)
                            tmp = v47
                            v47 = v55
                            v55 = tmp
                            pos = 47
                        else:
                            break
            else:
                if pos < 47:
                    if pos == 38:
                        if v37 > v38:
                            if v38 > v39:
                                if v38 - v39 > v37 - v38:
                                    swap(East)
                                    tmp = v38
                                    v38 = v39
                                    v39 = tmp
                                    continue
                            swap(West)
                            tmp = v38
                            v38 = v37
                            v37 = tmp
                        elif v38 > v39:
                            swap(East)
                            tmp = v38
                            v38 = v39
                            v39 = tmp
                        elif v39 > v47:
                            if v31 > v39:
                                if v31 - v39 > v39 - v47:
                                    move(East)
                                    swap(South)
                                    tmp = v39
                                    v39 = v31
                                    v31 = tmp
                                    pos = 39
                                    continue
                            move(East)
                            swap(North)
                            tmp = v39
                            v39 = v47
                            v47 = tmp
                            pos = 39
                        elif v31 > v39:
                            move(East)
                            swap(South)
                            tmp = v39
                            v39 = v31
                            v31 = tmp
                            pos = 39
                        elif v23 > v31:
                            if v47 > v55:
                                if v47 - v55 > v23 - v31:
                                    move(East)
                                    move(North)
                                    swap(North)
                                    tmp = v47
                                    v47 = v55
                                    v55 = tmp
                                    pos = 47
                                    continue
                            move(East)
                            move(South)
                            swap(South)
                            tmp = v31
                            v31 = v23
                            v23 = tmp
                            pos = 31
                        elif v47 > v55:
                            move(East)
                            move(North)
                            swap(North)
                            tmp = v47
                            v47 = v55
                            v55 = tmp
                            pos = 47
                        else:
                            break
                    else:
                        if v39 > v47:
                            if v31 > v39:
                                best = v39 - v47
                                edge = 0
                                score = v31 - v39
                                if score > best:
                                    best = score
                                    edge = 1
                                if v38 > v39:
                                    if v38 - v39 > best:
                                        edge = 4
                                if edge == 1:
                                    swap(South)
                                    tmp = v39
                                    v39 = v31
                                    v31 = tmp
                                    continue
                                elif edge == 4:
                                    swap(West)
                                    tmp = v39
                                    v39 = v38
                                    v38 = tmp
                                    continue
                            elif v38 > v39:
                                if v38 - v39 > v39 - v47:
                                    swap(West)
                                    tmp = v39
                                    v39 = v38
                                    v38 = tmp
                                    continue
                            swap(North)
                            tmp = v39
                            v39 = v47
                            v47 = tmp
                        elif v31 > v39:
                            if v38 > v39:
                                if v38 - v39 > v31 - v39:
                                    swap(West)
                                    tmp = v39
                                    v39 = v38
                                    v38 = tmp
                                    continue
                            swap(South)
                            tmp = v39
                            v39 = v31
                            v31 = tmp
                        elif v38 > v39:
                            swap(West)
                            tmp = v39
                            v39 = v38
                            v38 = tmp
                        elif v23 > v31:
                            if v37 > v38:
                                best = v23 - v31
                                edge = 2
                                score = v37 - v38
                                if score > best:
                                    best = score
                                    edge = 3
                                if v47 > v55:
                                    if v47 - v55 > best:
                                        edge = 5
                                if edge == 3:
                                    move(West)
                                    swap(West)
                                    tmp = v38
                                    v38 = v37
                                    v37 = tmp
                                    pos = 38
                                    continue
                                elif edge == 5:
                                    move(North)
                                    swap(North)
                                    tmp = v47
                                    v47 = v55
                                    v55 = tmp
                                    pos = 47
                                    continue
                            elif v47 > v55:
                                if v47 - v55 > v23 - v31:
                                    move(North)
                                    swap(North)
                                    tmp = v47
                                    v47 = v55
                                    v55 = tmp
                                    pos = 47
                                    continue
                            move(South)
                            swap(South)
                            tmp = v31
                            v31 = v23
                            v23 = tmp
                            pos = 31
                        elif v37 > v38:
                            if v47 > v55:
                                if v47 - v55 > v37 - v38:
                                    move(North)
                                    swap(North)
                                    tmp = v47
                                    v47 = v55
                                    v55 = tmp
                                    pos = 47
                                    continue
                            move(West)
                            swap(West)
                            tmp = v38
                            v38 = v37
                            v37 = tmp
                            pos = 38
                        elif v47 > v55:
                            move(North)
                            swap(North)
                            tmp = v47
                            v47 = v55
                            v55 = tmp
                            pos = 47
                        else:
                            break
                else:
                    if pos == 47:
                        if v39 > v47:
                            if v47 > v55:
                                if v47 - v55 > v39 - v47:
                                    swap(North)
                                    tmp = v47
                                    v47 = v55
                                    v55 = tmp
                                    continue
                            swap(South)
                            tmp = v47
                            v47 = v39
                            v39 = tmp
                        elif v47 > v55:
                            swap(North)
                            tmp = v47
                            v47 = v55
                            v55 = tmp
                        elif v31 > v39:
                            if v38 > v39:
                                if v38 - v39 > v31 - v39:
                                    move(South)
                                    swap(West)
                                    tmp = v39
                                    v39 = v38
                                    v38 = tmp
                                    pos = 39
                                    continue
                            move(South)
                            swap(South)
                            tmp = v39
                            v39 = v31
                            v31 = tmp
                            pos = 39
                        elif v38 > v39:
                            move(South)
                            swap(West)
                            tmp = v39
                            v39 = v38
                            v38 = tmp
                            pos = 39
                        elif v23 > v31:
                            if v37 > v38:
                                if v37 - v38 > v23 - v31:
                                    move(West)
                                    move(South)
                                    swap(West)
                                    tmp = v38
                                    v38 = v37
                                    v37 = tmp
                                    pos = 38
                                    continue
                            move(South)
                            move(South)
                            swap(South)
                            tmp = v31
                            v31 = v23
                            v23 = tmp
                            pos = 31
                        elif v37 > v38:
                            move(West)
                            move(South)
                            swap(West)
                            tmp = v38
                            v38 = v37
                            v37 = tmp
                            pos = 38
                        else:
                            break
                    else:
                        if v47 > v55:
                            swap(South)
                            tmp = v55
                            v55 = v47
                            v47 = tmp
                        elif v39 > v47:
                            move(South)
                            swap(South)
                            tmp = v47
                            v47 = v39
                            v39 = tmp
                            pos = 47
                        elif v31 > v39:
                            if v38 > v39:
                                if v38 - v39 > v31 - v39:
                                    move(South)
                                    move(South)
                                    swap(West)
                                    tmp = v39
                                    v39 = v38
                                    v38 = tmp
                                    pos = 39
                                    continue
                            move(South)
                            move(South)
                            swap(South)
                            tmp = v39
                            v39 = v31
                            v31 = tmp
                            pos = 39
                        elif v38 > v39:
                            move(South)
                            move(South)
                            swap(West)
                            tmp = v39
                            v39 = v38
                            v38 = tmp
                            pos = 39
                        elif v23 > v31:
                            if v37 > v38:
                                if v37 - v38 > v23 - v31:
                                    move(West)
                                    move(South)
                                    move(South)
                                    swap(West)
                                    tmp = v38
                                    v38 = v37
                                    v37 = tmp
                                    pos = 38
                                    continue
                            move(South)
                            move(South)
                            move(South)
                            swap(South)
                            tmp = v31
                            v31 = v23
                            v23 = tmp
                            pos = 31
                        elif v37 > v38:
                            move(West)
                            move(South)
                            move(South)
                            swap(West)
                            tmp = v38
                            v38 = v37
                            v37 = tmp
                            pos = 38
                        else:
                            break
    if pos < 25:
        if pos < 17:
            if not pos:
                move(East)
                move(East)
                move(East)
                move(East)
            elif pos == 8:
                move(East)
                move(East)
                move(East)
                move(East)
                move(South)
            elif pos == 16:
                move(East)
                move(East)
                move(East)
                move(East)
                move(South)
                move(South)
        else:
            if pos < 23:
                if pos == 17:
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
            else:
                if pos == 23:
                    move(West)
                    move(West)
                    move(West)
                    move(South)
                    move(South)
                elif pos == 24:
                    move(East)
                    move(East)
                    move(East)
                    move(East)
                    move(South)
                    move(South)
                    move(South)
    else:
        if pos < 38:
            if pos < 32:
                if pos == 25:
                    move(East)
                    move(East)
                    move(East)
                    move(South)
                    move(South)
                    move(South)
                elif pos == 31:
                    move(West)
                    move(West)
                    move(West)
                    move(South)
                    move(South)
                    move(South)
            else:
                if pos == 32:
                    move(East)
                    move(East)
                    move(East)
                    move(East)
                    move(North)
                    move(North)
                    move(North)
                    move(North)
                elif pos == 37:
                    move(West)
                    move(North)
                    move(North)
                    move(North)
                    move(North)
        else:
            if pos < 47:
                if pos == 38:
                    move(West)
                    move(West)
                    move(North)
                    move(North)
                    move(North)
                    move(North)
                elif pos == 39:
                    move(West)
                    move(West)
                    move(West)
                    move(North)
                    move(North)
                    move(North)
                    move(North)
            else:
                if pos == 47:
                    move(West)
                    move(West)
                    move(West)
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
    if v3 > v4:
        edge = 0
        if v4 > v5:
            if v4 - v5 > v3 - v4:
                edge = 1
        if edge:
            swap(East)
            tmp = v4
            v4 = v5
            v5 = tmp
            if v3 > v4:
                swap(West)
                tmp = v4
                v4 = v3
                v3 = tmp
                if v4 > v5:
                    swap(East)
                    tmp = v4
                    v4 = v5
                    v5 = tmp
        else:
            swap(West)
            tmp = v4
            v4 = v3
            v3 = tmp
            if v4 > v5:
                swap(East)
                tmp = v4
                v4 = v5
                v5 = tmp
                if v3 > v4:
                    swap(West)
                    tmp = v4
                    v4 = v3
                    v3 = tmp
    elif v4 > v5:
        swap(East)
        tmp = v4
        v4 = v5
        v5 = tmp
        if v3 > v4:
            swap(West)
            tmp = v4
            v4 = v3
            v3 = tmp
            if v4 > v5:
                swap(East)
                tmp = v4
                v4 = v5
                v5 = tmp
    if v3 > v4:
        edge = 0
        if v4 > v5:
            if v4 - v5 > v3 - v4:
                edge = 1
        if edge:
            swap(East)
            tmp = v4
            v4 = v5
            v5 = tmp
            pos = 4
            more = True
        else:
            swap(West)
            tmp = v4
            v4 = v3
            v3 = tmp
            pos = 4
            more = True
    elif v4 > v5:
        swap(East)
        tmp = v4
        v4 = v5
        v5 = tmp
        pos = 4
        more = True
    elif v5 > v6:
        edge = 0
        if v5 > v13:
            if v5 - v13 > v5 - v6:
                edge = 1
        if edge:
            move(East)
            swap(North)
            tmp = v5
            v5 = v13
            v13 = tmp
            pos = 5
            more = True
        else:
            move(East)
            swap(East)
            tmp = v5
            v5 = v6
            v6 = tmp
            pos = 5
            more = True
    elif v5 > v13:
        move(East)
        swap(North)
        tmp = v5
        v5 = v13
        v13 = tmp
        pos = 5
        more = True
    elif v6 > v14:
        best = v6 - v14
        edge = 3
        if v13 > v14:
            score = v13 - v14
            if score > best:
                best = score
                edge = 4
        if v13 > v21:
            if v13 - v21 > best:
                edge = 5
        if edge == 3:
            move(East)
            move(East)
            swap(North)
            tmp = v6
            v6 = v14
            v14 = tmp
            pos = 6
            more = True
        elif edge == 4:
            move(East)
            move(North)
            swap(East)
            tmp = v13
            v13 = v14
            v14 = tmp
            pos = 13
            more = True
        else:
            move(East)
            move(North)
            swap(North)
            tmp = v13
            v13 = v21
            v21 = tmp
            pos = 13
            more = True
    elif v13 > v14:
        edge = 0
        if v13 > v21:
            if v13 - v21 > v13 - v14:
                edge = 1
        if edge:
            move(East)
            move(North)
            swap(North)
            tmp = v13
            v13 = v21
            v21 = tmp
            pos = 13
            more = True
        else:
            move(East)
            move(North)
            swap(East)
            tmp = v13
            v13 = v14
            v14 = tmp
            pos = 13
            more = True
    elif v13 > v21:
        move(East)
        move(North)
        swap(North)
        tmp = v13
        v13 = v21
        v21 = tmp
        pos = 13
        more = True
    else:
        pos = 4
        more = False
    if more:
        while True:
            if pos < 6:
                if pos == 3:
                    if v3 > v4:
                        swap(East)
                        tmp = v3
                        v3 = v4
                        v4 = tmp
                    elif v4 > v5:
                        move(East)
                        swap(East)
                        tmp = v4
                        v4 = v5
                        v5 = tmp
                        pos = 4
                    elif v5 > v6:
                        if v5 > v13:
                            if v5 - v13 > v5 - v6:
                                move(East)
                                move(East)
                                swap(North)
                                tmp = v5
                                v5 = v13
                                v13 = tmp
                                pos = 5
                                continue
                        move(East)
                        move(East)
                        swap(East)
                        tmp = v5
                        v5 = v6
                        v6 = tmp
                        pos = 5
                    elif v5 > v13:
                        move(East)
                        move(East)
                        swap(North)
                        tmp = v5
                        v5 = v13
                        v13 = tmp
                        pos = 5
                    elif v6 > v14:
                        if v13 > v14:
                            best = v6 - v14
                            edge = 3
                            score = v13 - v14
                            if score > best:
                                best = score
                                edge = 4
                            if v13 > v21:
                                if v13 - v21 > best:
                                    edge = 5
                            if edge == 4:
                                move(East)
                                move(East)
                                move(North)
                                swap(East)
                                tmp = v13
                                v13 = v14
                                v14 = tmp
                                pos = 13
                                continue
                            elif edge == 5:
                                move(East)
                                move(East)
                                move(North)
                                swap(North)
                                tmp = v13
                                v13 = v21
                                v21 = tmp
                                pos = 13
                                continue
                        elif v13 > v21:
                            if v13 - v21 > v6 - v14:
                                move(East)
                                move(East)
                                move(North)
                                swap(North)
                                tmp = v13
                                v13 = v21
                                v21 = tmp
                                pos = 13
                                continue
                        move(East)
                        move(East)
                        move(East)
                        swap(North)
                        tmp = v6
                        v6 = v14
                        v14 = tmp
                        pos = 6
                    elif v13 > v14:
                        if v13 > v21:
                            if v13 - v21 > v13 - v14:
                                move(East)
                                move(East)
                                move(North)
                                swap(North)
                                tmp = v13
                                v13 = v21
                                v21 = tmp
                                pos = 13
                                continue
                        move(East)
                        move(East)
                        move(North)
                        swap(East)
                        tmp = v13
                        v13 = v14
                        v14 = tmp
                        pos = 13
                    elif v13 > v21:
                        move(East)
                        move(East)
                        move(North)
                        swap(North)
                        tmp = v13
                        v13 = v21
                        v21 = tmp
                        pos = 13
                    else:
                        break
                elif pos == 4:
                    if v3 > v4:
                        if v4 > v5:
                            if v4 - v5 > v3 - v4:
                                swap(East)
                                tmp = v4
                                v4 = v5
                                v5 = tmp
                                continue
                        swap(West)
                        tmp = v4
                        v4 = v3
                        v3 = tmp
                    elif v4 > v5:
                        swap(East)
                        tmp = v4
                        v4 = v5
                        v5 = tmp
                    elif v5 > v6:
                        if v5 > v13:
                            if v5 - v13 > v5 - v6:
                                move(East)
                                swap(North)
                                tmp = v5
                                v5 = v13
                                v13 = tmp
                                pos = 5
                                continue
                        move(East)
                        swap(East)
                        tmp = v5
                        v5 = v6
                        v6 = tmp
                        pos = 5
                    elif v5 > v13:
                        move(East)
                        swap(North)
                        tmp = v5
                        v5 = v13
                        v13 = tmp
                        pos = 5
                    elif v6 > v14:
                        if v13 > v14:
                            best = v6 - v14
                            edge = 3
                            score = v13 - v14
                            if score > best:
                                best = score
                                edge = 4
                            if v13 > v21:
                                if v13 - v21 > best:
                                    edge = 5
                            if edge == 4:
                                move(East)
                                move(North)
                                swap(East)
                                tmp = v13
                                v13 = v14
                                v14 = tmp
                                pos = 13
                                continue
                            elif edge == 5:
                                move(East)
                                move(North)
                                swap(North)
                                tmp = v13
                                v13 = v21
                                v21 = tmp
                                pos = 13
                                continue
                        elif v13 > v21:
                            if v13 - v21 > v6 - v14:
                                move(East)
                                move(North)
                                swap(North)
                                tmp = v13
                                v13 = v21
                                v21 = tmp
                                pos = 13
                                continue
                        move(East)
                        move(East)
                        swap(North)
                        tmp = v6
                        v6 = v14
                        v14 = tmp
                        pos = 6
                    elif v13 > v14:
                        if v13 > v21:
                            if v13 - v21 > v13 - v14:
                                move(East)
                                move(North)
                                swap(North)
                                tmp = v13
                                v13 = v21
                                v21 = tmp
                                pos = 13
                                continue
                        move(East)
                        move(North)
                        swap(East)
                        tmp = v13
                        v13 = v14
                        v14 = tmp
                        pos = 13
                    elif v13 > v21:
                        move(East)
                        move(North)
                        swap(North)
                        tmp = v13
                        v13 = v21
                        v21 = tmp
                        pos = 13
                    else:
                        break
                else:
                    if v5 > v6:
                        if v5 > v13:
                            best = v5 - v6
                            edge = 1
                            score = v5 - v13
                            if score > best:
                                best = score
                                edge = 2
                            if v4 > v5:
                                if v4 - v5 > best:
                                    edge = 6
                            if edge == 2:
                                swap(North)
                                tmp = v5
                                v5 = v13
                                v13 = tmp
                                continue
                            elif edge == 6:
                                swap(West)
                                tmp = v5
                                v5 = v4
                                v4 = tmp
                                continue
                        elif v4 > v5:
                            if v4 - v5 > v5 - v6:
                                swap(West)
                                tmp = v5
                                v5 = v4
                                v4 = tmp
                                continue
                        swap(East)
                        tmp = v5
                        v5 = v6
                        v6 = tmp
                    elif v5 > v13:
                        if v4 > v5:
                            if v4 - v5 > v5 - v13:
                                swap(West)
                                tmp = v5
                                v5 = v4
                                v4 = tmp
                                continue
                        swap(North)
                        tmp = v5
                        v5 = v13
                        v13 = tmp
                    elif v4 > v5:
                        swap(West)
                        tmp = v5
                        v5 = v4
                        v4 = tmp
                    elif v3 > v4:
                        best = v3 - v4
                        edge = 0
                        if v6 > v14:
                            score = v6 - v14
                            if score > best:
                                edge = 3
                                best = score
                        if v13 > v14:
                            score = v13 - v14
                            if score > best:
                                edge = 4
                                best = score
                        if v13 > v21:
                            score = v13 - v21
                            if score > best:
                                edge = 5
                                best = score
                        if not edge:
                            move(West)
                            swap(West)
                            tmp = v4
                            v4 = v3
                            v3 = tmp
                            pos = 4
                        elif edge == 3:
                            move(East)
                            swap(North)
                            tmp = v6
                            v6 = v14
                            v14 = tmp
                            pos = 6
                        elif edge == 4:
                            move(North)
                            swap(East)
                            tmp = v13
                            v13 = v14
                            v14 = tmp
                            pos = 13
                        else:
                            move(North)
                            swap(North)
                            tmp = v13
                            v13 = v21
                            v21 = tmp
                            pos = 13
                    elif v6 > v14:
                        if v13 > v14:
                            best = v6 - v14
                            edge = 3
                            score = v13 - v14
                            if score > best:
                                best = score
                                edge = 4
                            if v13 > v21:
                                if v13 - v21 > best:
                                    edge = 5
                            if edge == 4:
                                move(North)
                                swap(East)
                                tmp = v13
                                v13 = v14
                                v14 = tmp
                                pos = 13
                                continue
                            elif edge == 5:
                                move(North)
                                swap(North)
                                tmp = v13
                                v13 = v21
                                v21 = tmp
                                pos = 13
                                continue
                        elif v13 > v21:
                            if v13 - v21 > v6 - v14:
                                move(North)
                                swap(North)
                                tmp = v13
                                v13 = v21
                                v21 = tmp
                                pos = 13
                                continue
                        move(East)
                        swap(North)
                        tmp = v6
                        v6 = v14
                        v14 = tmp
                        pos = 6
                    elif v13 > v14:
                        if v13 > v21:
                            if v13 - v21 > v13 - v14:
                                move(North)
                                swap(North)
                                tmp = v13
                                v13 = v21
                                v21 = tmp
                                pos = 13
                                continue
                        move(North)
                        swap(East)
                        tmp = v13
                        v13 = v14
                        v14 = tmp
                        pos = 13
                    elif v13 > v21:
                        move(North)
                        swap(North)
                        tmp = v13
                        v13 = v21
                        v21 = tmp
                        pos = 13
                    else:
                        break
            else:
                if pos < 14:
                    if pos == 6:
                        if v5 > v6:
                            if v6 > v14:
                                if v6 - v14 > v5 - v6:
                                    swap(North)
                                    tmp = v6
                                    v6 = v14
                                    v14 = tmp
                                    continue
                            swap(West)
                            tmp = v6
                            v6 = v5
                            v5 = tmp
                        elif v6 > v14:
                            swap(North)
                            tmp = v6
                            v6 = v14
                            v14 = tmp
                        elif v5 > v13:
                            if v13 > v14:
                                best = v5 - v13
                                edge = 2
                                score = v13 - v14
                                if score > best:
                                    best = score
                                    edge = 4
                                if v4 > v5:
                                    if v4 - v5 > best:
                                        edge = 6
                                if edge == 4:
                                    move(North)
                                    swap(West)
                                    tmp = v14
                                    v14 = v13
                                    v13 = tmp
                                    pos = 14
                                    continue
                                elif edge == 6:
                                    move(West)
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    pos = 5
                                    continue
                            elif v4 > v5:
                                if v4 - v5 > v5 - v13:
                                    move(West)
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    pos = 5
                                    continue
                            move(West)
                            swap(North)
                            tmp = v5
                            v5 = v13
                            v13 = tmp
                            pos = 5
                        elif v13 > v14:
                            if v4 > v5:
                                if v4 - v5 > v13 - v14:
                                    move(West)
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    pos = 5
                                    continue
                            move(North)
                            swap(West)
                            tmp = v14
                            v14 = v13
                            v13 = tmp
                            pos = 14
                        elif v4 > v5:
                            move(West)
                            swap(West)
                            tmp = v5
                            v5 = v4
                            v4 = tmp
                            pos = 5
                        elif v3 > v4:
                            if v13 > v21:
                                if v13 - v21 > v3 - v4:
                                    move(West)
                                    move(North)
                                    swap(North)
                                    tmp = v13
                                    v13 = v21
                                    v21 = tmp
                                    pos = 13
                                    continue
                            move(West)
                            move(West)
                            swap(West)
                            tmp = v4
                            v4 = v3
                            v3 = tmp
                            pos = 4
                        elif v13 > v21:
                            move(West)
                            move(North)
                            swap(North)
                            tmp = v13
                            v13 = v21
                            v21 = tmp
                            pos = 13
                        else:
                            break
                    else:
                        if v5 > v13:
                            if v13 > v14:
                                best = v5 - v13
                                edge = 2
                                score = v13 - v14
                                if score > best:
                                    best = score
                                    edge = 4
                                if v13 > v21:
                                    if v13 - v21 > best:
                                        edge = 5
                                if edge == 4:
                                    swap(East)
                                    tmp = v13
                                    v13 = v14
                                    v14 = tmp
                                    continue
                                elif edge == 5:
                                    swap(North)
                                    tmp = v13
                                    v13 = v21
                                    v21 = tmp
                                    continue
                            elif v13 > v21:
                                if v13 - v21 > v5 - v13:
                                    swap(North)
                                    tmp = v13
                                    v13 = v21
                                    v21 = tmp
                                    continue
                            swap(South)
                            tmp = v13
                            v13 = v5
                            v5 = tmp
                        elif v13 > v14:
                            if v13 > v21:
                                if v13 - v21 > v13 - v14:
                                    swap(North)
                                    tmp = v13
                                    v13 = v21
                                    v21 = tmp
                                    continue
                            swap(East)
                            tmp = v13
                            v13 = v14
                            v14 = tmp
                        elif v13 > v21:
                            swap(North)
                            tmp = v13
                            v13 = v21
                            v21 = tmp
                        elif v5 > v6:
                            if v6 > v14:
                                best = v5 - v6
                                edge = 1
                                score = v6 - v14
                                if score > best:
                                    best = score
                                    edge = 3
                                if v4 > v5:
                                    if v4 - v5 > best:
                                        edge = 6
                                if edge == 3:
                                    move(East)
                                    swap(South)
                                    tmp = v14
                                    v14 = v6
                                    v6 = tmp
                                    pos = 14
                                    continue
                                elif edge == 6:
                                    move(South)
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    pos = 5
                                    continue
                            elif v4 > v5:
                                if v4 - v5 > v5 - v6:
                                    move(South)
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    pos = 5
                                    continue
                            move(South)
                            swap(East)
                            tmp = v5
                            v5 = v6
                            v6 = tmp
                            pos = 5
                        elif v6 > v14:
                            if v4 > v5:
                                if v4 - v5 > v6 - v14:
                                    move(South)
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    pos = 5
                                    continue
                            move(East)
                            swap(South)
                            tmp = v14
                            v14 = v6
                            v6 = tmp
                            pos = 14
                        elif v4 > v5:
                            move(South)
                            swap(West)
                            tmp = v5
                            v5 = v4
                            v4 = tmp
                            pos = 5
                        elif v3 > v4:
                            move(West)
                            move(South)
                            swap(West)
                            tmp = v4
                            v4 = v3
                            v3 = tmp
                            pos = 4
                        else:
                            break
                else:
                    if pos == 14:
                        if v6 > v14:
                            if v13 > v14:
                                if v13 - v14 > v6 - v14:
                                    swap(West)
                                    tmp = v14
                                    v14 = v13
                                    v13 = tmp
                                    continue
                            swap(South)
                            tmp = v14
                            v14 = v6
                            v6 = tmp
                        elif v13 > v14:
                            swap(West)
                            tmp = v14
                            v14 = v13
                            v13 = tmp
                        elif v5 > v6:
                            if v5 > v13:
                                best = v5 - v6
                                edge = 1
                                score = v5 - v13
                                if score > best:
                                    best = score
                                    edge = 2
                                if v13 > v21:
                                    if v13 - v21 > best:
                                        edge = 5
                                if edge == 2:
                                    move(West)
                                    swap(South)
                                    tmp = v13
                                    v13 = v5
                                    v5 = tmp
                                    pos = 13
                                    continue
                                elif edge == 5:
                                    move(West)
                                    swap(North)
                                    tmp = v13
                                    v13 = v21
                                    v21 = tmp
                                    pos = 13
                                    continue
                            elif v13 > v21:
                                if v13 - v21 > v5 - v6:
                                    move(West)
                                    swap(North)
                                    tmp = v13
                                    v13 = v21
                                    v21 = tmp
                                    pos = 13
                                    continue
                            move(South)
                            swap(West)
                            tmp = v6
                            v6 = v5
                            v5 = tmp
                            pos = 6
                        elif v5 > v13:
                            if v13 > v21:
                                if v13 - v21 > v5 - v13:
                                    move(West)
                                    swap(North)
                                    tmp = v13
                                    v13 = v21
                                    v21 = tmp
                                    pos = 13
                                    continue
                            move(West)
                            swap(South)
                            tmp = v13
                            v13 = v5
                            v5 = tmp
                            pos = 13
                        elif v13 > v21:
                            move(West)
                            swap(North)
                            tmp = v13
                            v13 = v21
                            v21 = tmp
                            pos = 13
                        elif v4 > v5:
                            move(West)
                            move(South)
                            swap(West)
                            tmp = v5
                            v5 = v4
                            v4 = tmp
                            pos = 5
                        elif v3 > v4:
                            move(West)
                            move(West)
                            move(South)
                            swap(West)
                            tmp = v4
                            v4 = v3
                            v3 = tmp
                            pos = 4
                        else:
                            break
                    else:
                        if v13 > v21:
                            swap(South)
                            tmp = v21
                            v21 = v13
                            v13 = tmp
                        elif v5 > v13:
                            if v13 > v14:
                                if v13 - v14 > v5 - v13:
                                    move(South)
                                    swap(East)
                                    tmp = v13
                                    v13 = v14
                                    v14 = tmp
                                    pos = 13
                                    continue
                            move(South)
                            swap(South)
                            tmp = v13
                            v13 = v5
                            v5 = tmp
                            pos = 13
                        elif v13 > v14:
                            move(South)
                            swap(East)
                            tmp = v13
                            v13 = v14
                            v14 = tmp
                            pos = 13
                        elif v5 > v6:
                            if v6 > v14:
                                best = v5 - v6
                                edge = 1
                                score = v6 - v14
                                if score > best:
                                    best = score
                                    edge = 3
                                if v4 > v5:
                                    if v4 - v5 > best:
                                        edge = 6
                                if edge == 3:
                                    move(East)
                                    move(South)
                                    swap(South)
                                    tmp = v14
                                    v14 = v6
                                    v6 = tmp
                                    pos = 14
                                    continue
                                elif edge == 6:
                                    move(South)
                                    move(South)
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    pos = 5
                                    continue
                            elif v4 > v5:
                                if v4 - v5 > v5 - v6:
                                    move(South)
                                    move(South)
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    pos = 5
                                    continue
                            move(South)
                            move(South)
                            swap(East)
                            tmp = v5
                            v5 = v6
                            v6 = tmp
                            pos = 5
                        elif v6 > v14:
                            if v4 > v5:
                                if v4 - v5 > v6 - v14:
                                    move(South)
                                    move(South)
                                    swap(West)
                                    tmp = v5
                                    v5 = v4
                                    v4 = tmp
                                    pos = 5
                                    continue
                            move(East)
                            move(South)
                            swap(South)
                            tmp = v14
                            v14 = v6
                            v6 = tmp
                            pos = 14
                        elif v4 > v5:
                            move(South)
                            move(South)
                            swap(West)
                            tmp = v5
                            v5 = v4
                            v4 = tmp
                            pos = 5
                        elif v3 > v4:
                            move(West)
                            move(South)
                            move(South)
                            swap(West)
                            tmp = v4
                            v4 = v3
                            v3 = tmp
                            pos = 4
                        else:
                            break
    while get_time() < deadline:
        q = 0
    harvest()

if __name__ == "__main__":
    lb_cactus_single()
