from __builtins__ import *
# 完整轮时间：2:45.599（原版干草单机场景游戏随机 200/200 轮，95% CI ±0.292 秒，实机待验证）。
# 生成自：simulator/optimizer/hay_single_gen.py
# 生成配置：scripts/templates/leaderboard/lb_hay_single.codegen.json
# 修改策略请编辑生成器或配方并重新生成，勿直接修改本文件。


def lb_hay_single():
    global plan
    set_world_size(3)
    # 活动区外铺五株灌木，其他三个活动格从原生草开始。
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(East)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(North)
    plant(Entities.Bush)
    move(West)
    global h_dir
    global h_back
    global v_dir
    global v_back
    h_dir = West
    h_back = East
    v_dir = South
    v_back = North
    global decode
    decode = {(Entities.Bush, (0, 0)): 0, (Entities.Bush, (0, 1)): 6, (Entities.Bush, (0, 2)): 2, (Entities.Bush, (1, 0)): 0, (Entities.Bush, (1, 1)): 4, (Entities.Bush, (2, 0)): 0, (Entities.Bush, (2, 1)): 0, (Entities.Bush, (2, 2)): 0, (Entities.Tree, (0, 0)): 1, (Entities.Tree, (0, 1)): 7, (Entities.Tree, (0, 2)): 3, (Entities.Tree, (1, 0)): 1, (Entities.Tree, (1, 1)): 5, (Entities.Tree, (2, 0)): 1, (Entities.Tree, (2, 1)): 1, (Entities.Tree, (2, 2)): 1, (Entities.Carrot, (0, 0)): 1, (Entities.Carrot, (0, 1)): 1, (Entities.Carrot, (0, 2)): 1, (Entities.Carrot, (1, 0)): 1, (Entities.Carrot, (1, 1)): 1, (Entities.Carrot, (2, 0)): 1, (Entities.Carrot, (2, 1)): 1, (Entities.Carrot, (2, 2)): 1}
    global decode_h
    decode_h = {(Entities.Bush, (0, 0)): 0, (Entities.Bush, (0, 1)): 4, (Entities.Bush, (1, 0)): 0, (Entities.Bush, (1, 1)): 6, (Entities.Bush, (1, 2)): 2, (Entities.Bush, (2, 0)): 0, (Entities.Bush, (2, 1)): 0, (Entities.Bush, (2, 2)): 0, (Entities.Tree, (0, 0)): 1, (Entities.Tree, (0, 1)): 5, (Entities.Tree, (1, 0)): 1, (Entities.Tree, (1, 1)): 7, (Entities.Tree, (1, 2)): 3, (Entities.Tree, (2, 0)): 1, (Entities.Tree, (2, 1)): 1, (Entities.Tree, (2, 2)): 1, (Entities.Carrot, (0, 0)): 1, (Entities.Carrot, (0, 1)): 1, (Entities.Carrot, (1, 0)): 1, (Entities.Carrot, (1, 1)): 1, (Entities.Carrot, (1, 2)): 1, (Entities.Carrot, (2, 0)): 1, (Entities.Carrot, (2, 1)): 1, (Entities.Carrot, (2, 2)): 1}
    global decode_v
    decode_v = {(Entities.Bush, (0, 0)): 0, (Entities.Bush, (0, 1)): 2, (Entities.Bush, (0, 2)): 6, (Entities.Bush, (1, 0)): 0, (Entities.Bush, (1, 2)): 4, (Entities.Bush, (2, 0)): 0, (Entities.Bush, (2, 1)): 0, (Entities.Bush, (2, 2)): 0, (Entities.Tree, (0, 0)): 1, (Entities.Tree, (0, 1)): 3, (Entities.Tree, (0, 2)): 7, (Entities.Tree, (1, 0)): 1, (Entities.Tree, (1, 2)): 5, (Entities.Tree, (2, 0)): 1, (Entities.Tree, (2, 1)): 1, (Entities.Tree, (2, 2)): 1, (Entities.Carrot, (0, 0)): 1, (Entities.Carrot, (0, 1)): 1, (Entities.Carrot, (0, 2)): 1, (Entities.Carrot, (1, 0)): 1, (Entities.Carrot, (1, 2)): 1, (Entities.Carrot, (2, 0)): 1, (Entities.Carrot, (2, 1)): 1, (Entities.Carrot, (2, 2)): 1}
    global decode_both
    decode_both = {(Entities.Bush, (0, 0)): 0, (Entities.Bush, (0, 2)): 4, (Entities.Bush, (1, 0)): 0, (Entities.Bush, (1, 1)): 2, (Entities.Bush, (1, 2)): 6, (Entities.Bush, (2, 0)): 0, (Entities.Bush, (2, 1)): 0, (Entities.Bush, (2, 2)): 0, (Entities.Tree, (0, 0)): 1, (Entities.Tree, (0, 2)): 5, (Entities.Tree, (1, 0)): 1, (Entities.Tree, (1, 1)): 3, (Entities.Tree, (1, 2)): 7, (Entities.Tree, (2, 0)): 1, (Entities.Tree, (2, 1)): 1, (Entities.Tree, (2, 2)): 1, (Entities.Carrot, (0, 0)): 1, (Entities.Carrot, (0, 2)): 1, (Entities.Carrot, (1, 0)): 1, (Entities.Carrot, (1, 1)): 1, (Entities.Carrot, (1, 2)): 1, (Entities.Carrot, (2, 0)): 1, (Entities.Carrot, (2, 1)): 1, (Entities.Carrot, (2, 2)): 1}
    harvest()
    plan = plans[0]
    # 每次跳出内循环都已兑现一次满伴生收获。
    for _ in range(1221):
        while plan[decode[get_companion()]]():
            continue


def harvest_full():
    if not can_harvest():
        if get_water() < 0.88:
            if num_items(Items.Water) >= 4:
                use_item(Items.Water, 4)
        while not can_harvest():
            pass
    harvest()


def reroll():
    harvest()
    return True


def horizontal():
    global h_dir
    global h_back
    global decode
    global decode_h
    global decode_v
    global decode_both
    move(h_dir)
    previous = h_dir
    h_dir = h_back
    h_back = previous
    previous = decode
    decode = decode_h
    decode_h = previous
    previous = decode_v
    decode_v = decode_both
    decode_both = previous


def vertical():
    global v_dir
    global v_back
    global decode
    global decode_v
    global decode_h
    global decode_both
    move(v_dir)
    previous = v_dir
    v_dir = v_back
    v_back = previous
    previous = decode
    decode = decode_v
    decode_v = previous
    previous = decode_h
    decode_h = decode_both
    decode_both = previous


def harvest_wait():
    # 这株草刚重抽，灌水动作计入本来就要等的成熟时间。
    if num_items(Items.Water) >= 4:
        use_item(Items.Water, 4)
    while not can_harvest():
        continue
    harvest()


def step_0(target):
    global plan
    horizontal()
    harvest()
    plan = plans[target]
    return True


def step_1(target):
    global plan
    vertical()
    plant(Entities.Bush)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_2(target):
    global plan
    horizontal()
    plant(Entities.Bush)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_3(target):
    global plan
    vertical()
    plant(Entities.Tree)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_4(target):
    global plan
    horizontal()
    plant(Entities.Tree)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_5(target):
    global plan
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_6(target):
    global plan
    vertical()
    harvest()
    plan = plans[target]
    return True


def step_7(target):
    global plan
    vertical()
    plant(Entities.Bush)
    horizontal()
    harvest()
    plan = plans[target]
    return True


def step_8(target):
    global plan
    vertical()
    plant(Entities.Bush)
    horizontal()
    plant(Entities.Bush)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_9(target):
    global plan
    vertical()
    plant(Entities.Bush)
    horizontal()
    plant(Entities.Tree)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_10(target):
    global plan
    vertical()
    plant(Entities.Tree)
    horizontal()
    harvest()
    plan = plans[target]
    return True


def step_11(target):
    global plan
    vertical()
    plant(Entities.Tree)
    horizontal()
    plant(Entities.Bush)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_12(target):
    global plan
    vertical()
    plant(Entities.Tree)
    horizontal()
    plant(Entities.Tree)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_13(target):
    global plan
    plant(Entities.Bush)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_14(target):
    global plan
    plant(Entities.Tree)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_15(target):
    global plan
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_16(target):
    global plan
    horizontal()
    plant(Entities.Bush)
    vertical()
    harvest()
    plan = plans[target]
    return True


def step_17(target):
    global plan
    horizontal()
    plant(Entities.Tree)
    vertical()
    harvest()
    plan = plans[target]
    return True


def step_18(target):
    global plan
    harvest_wait()
    plan = plans[target]
    return False


def step_19(target):
    global plan
    horizontal()
    plant(Entities.Bush)
    horizontal()
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_20(target):
    global plan
    horizontal()
    plant(Entities.Tree)
    horizontal()
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_21(target):
    global plan
    plant(Entities.Bush)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_22(target):
    global plan
    plant(Entities.Tree)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_23(target):
    global plan
    horizontal()
    vertical()
    harvest()
    plan = plans[target]
    return True


def step_24(target):
    global plan
    plant(Entities.Bush)
    horizontal()
    harvest()
    plan = plans[target]
    return True


def step_25(target):
    global plan
    plant(Entities.Bush)
    horizontal()
    plant(Entities.Bush)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_26(target):
    global plan
    plant(Entities.Bush)
    horizontal()
    plant(Entities.Tree)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_27(target):
    global plan
    plant(Entities.Tree)
    horizontal()
    harvest()
    plan = plans[target]
    return True


def step_28(target):
    global plan
    plant(Entities.Tree)
    horizontal()
    plant(Entities.Bush)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_29(target):
    global plan
    plant(Entities.Tree)
    horizontal()
    plant(Entities.Tree)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_30(target):
    global plan
    vertical()
    plant(Entities.Bush)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_31(target):
    global plan
    vertical()
    plant(Entities.Tree)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_32(target):
    global plan
    plant(Entities.Tree)
    vertical()
    harvest()
    plan = plans[target]
    return True


def step_33(target):
    global plan
    plant(Entities.Tree)
    vertical()
    plant(Entities.Bush)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_34(target):
    global plan
    plant(Entities.Tree)
    vertical()
    plant(Entities.Tree)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_35(target):
    global plan
    horizontal()
    plant(Entities.Bush)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_36(target):
    global plan
    horizontal()
    plant(Entities.Tree)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_37(target):
    global plan
    plant(Entities.Bush)
    vertical()
    harvest()
    plan = plans[target]
    return True


def step_38(target):
    global plan
    plant(Entities.Bush)
    vertical()
    plant(Entities.Bush)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_39(target):
    global plan
    plant(Entities.Bush)
    vertical()
    plant(Entities.Tree)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_40(target):
    global plan
    plant(Entities.Bush)
    horizontal()
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_41(target):
    global plan
    horizontal()
    vertical()
    plant(Entities.Bush)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_42(target):
    global plan
    plant(Entities.Tree)
    horizontal()
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_43(target):
    global plan
    horizontal()
    vertical()
    plant(Entities.Tree)
    horizontal()
    harvest_full()
    plan = plans[target]
    return False


def step_44(target):
    global plan
    horizontal()
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_45(target):
    global plan
    vertical()
    plant(Entities.Bush)
    horizontal()
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_46(target):
    global plan
    vertical()
    plant(Entities.Tree)
    horizontal()
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_47(target):
    global plan
    horizontal()
    vertical()
    plant(Entities.Bush)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


def step_48(target):
    global plan
    horizontal()
    vertical()
    plant(Entities.Tree)
    vertical()
    harvest_full()
    plan = plans[target]
    return False


plans = (
    ((1).step_0, reroll, (2).step_2, (3).step_4, (4).step_1, (5).step_3, (6).step_0, (7).step_0),
    ((1).step_5, reroll, (8).step_5, (9).step_5, (10).step_1, (11).step_3, (6).step_5, (7).step_5),
    ((12).step_6, reroll, (13).step_6, (14).step_6, (15).step_1, (16).step_3, (17).step_6, (18).step_6),
    ((19).step_6, reroll, (20).step_6, (21).step_6, (22).step_1, (23).step_3, (24).step_6, (25).step_6),
    ((26).step_0, reroll, (15).step_2, (22).step_4, (27).step_0, (28).step_0, (29).step_0, (30).step_0),
    ((31).step_0, reroll, (16).step_2, (23).step_4, (32).step_0, (33).step_0, (34).step_0, (35).step_0),
    ((10).step_1, reroll, (36).step_7, (37).step_7, (10).step_1, (38).step_3, (39).step_8, (40).step_9),
    ((11).step_3, reroll, (41).step_10, (42).step_10, (43).step_1, (11).step_3, (44).step_11, (45).step_12),
    ((46).step_6, (2).step_13, (2).step_13, (2).step_13, (47).step_1, (48).step_3, (49).step_6, (50).step_6),
    ((51).step_6, (3).step_14, (3).step_14, (3).step_14, (52).step_1, (53).step_3, (54).step_6, (55).step_6),
    ((26).step_5, reroll, (56).step_5, (57).step_5, (27).step_5, (28).step_5, (29).step_5, (30).step_5),
    ((31).step_5, reroll, (58).step_5, (59).step_5, (32).step_5, (33).step_5, (34).step_5, (35).step_5),
    ((60).step_15, reroll, (61).step_2, (62).step_4, (63).step_15, (64).step_15, (60).step_15, (65).step_15),
    ((60).step_15, reroll, (66).step_2, (67).step_4, (63).step_15, (64).step_15, (60).step_15, (65).step_15),
    ((68).step_0, reroll, (69).step_16, (70).step_17, (71).step_0, (72).step_0, (73).step_0, (74).step_0),
    ((26).step_0, reroll, (13).step_6, (57).step_0, (27).step_0, (75).step_6, (29).step_0, (30).step_0),
    ((31).step_0, reroll, (13).step_6, (59).step_0, (76).step_6, (33).step_0, (34).step_0, (35).step_0),
    ((77).step_2, reroll, (77).step_2, (78).step_4, (79).step_16, (80).step_16, (77).step_2, (81).step_16),
    ((82).step_4, reroll, (83).step_2, (82).step_4, (84).step_17, (85).step_17, (82).step_4, (86).step_17),
    ((87).step_15, reroll, (88).step_2, (89).step_4, (90).step_15, (91).step_15, (92).step_15, (87).step_15),
    ((93).step_0, reroll, (94).step_16, (95).step_17, (96).step_0, (97).step_0, (98).step_0, (99).step_0),
    ((87).step_15, reroll, (100).step_2, (101).step_4, (90).step_15, (91).step_15, (92).step_15, (87).step_15),
    ((26).step_0, reroll, (56).step_0, (21).step_6, (27).step_0, (102).step_6, (29).step_0, (30).step_0),
    ((31).step_0, reroll, (58).step_0, (21).step_6, (103).step_6, (33).step_0, (34).step_0, (35).step_0),
    ((104).step_2, reroll, (104).step_2, (105).step_4, (79).step_16, (80).step_16, (106).step_16, (104).step_2),
    ((107).step_4, reroll, (108).step_2, (107).step_4, (84).step_17, (85).step_17, (109).step_17, (107).step_4),
    ((10).step_5, reroll, (47).step_5, (52).step_5, (110).step_1, (111).step_3, (10).step_5, (43).step_5),
    ((10).step_5, reroll, (47).step_5, (52).step_5, (112).step_1, (113).step_3, (10).step_5, (43).step_5),
    ((114).step_6, reroll, (115).step_6, (116).step_6, (117).step_7, (118).step_10, (119).step_6, (120).step_6),
    ((39).step_1, reroll, (36).step_7, (37).step_7, (39).step_1, (121).step_3, (39).step_1, (122).step_7),
    ((40).step_3, reroll, (41).step_10, (42).step_10, (123).step_1, (40).step_3, (40).step_3, (124).step_10),
    ((11).step_5, reroll, (48).step_5, (53).step_5, (125).step_1, (126).step_3, (38).step_5, (11).step_5),
    ((127).step_6, reroll, (128).step_6, (129).step_6, (130).step_7, (131).step_10, (132).step_6, (133).step_6),
    ((11).step_5, reroll, (48).step_5, (53).step_5, (134).step_1, (135).step_3, (38).step_5, (11).step_5),
    ((44).step_1, reroll, (36).step_7, (37).step_7, (44).step_1, (136).step_3, (137).step_7, (44).step_1),
    ((45).step_3, reroll, (41).step_10, (42).step_10, (138).step_1, (45).step_3, (139).step_10, (45).step_3),
    ((140).step_15, reroll, (141).step_15, (142).step_15, (143).step_15, (144).step_15, (145).step_15, (146).step_15),
    ((147).step_15, reroll, (148).step_15, (149).step_15, (150).step_15, (151).step_15, (152).step_15, (153).step_15),
    ((154).step_6, reroll, (155).step_6, (156).step_6, (157).step_6, (38).step_18, (158).step_6, (159).step_6),
    ((110).step_5, reroll, (160).step_5, (161).step_5, (112).step_5, (162).step_5, (39).step_5, (123).step_5),
    ((125).step_5, reroll, (163).step_5, (164).step_5, (165).step_5, (134).step_5, (44).step_5, (138).step_5),
    ((166).step_15, reroll, (167).step_15, (168).step_15, (169).step_15, (170).step_15, (171).step_15, (172).step_15),
    ((173).step_15, reroll, (174).step_15, (175).step_15, (176).step_15, (177).step_15, (178).step_15, (179).step_15),
    ((180).step_6, reroll, (181).step_6, (182).step_6, (43).step_18, (183).step_6, (184).step_6, (185).step_6),
    ((111).step_5, reroll, (186).step_5, (187).step_5, (113).step_5, (188).step_5, (121).step_5, (40).step_5),
    ((126).step_5, reroll, (189).step_5, (190).step_5, (191).step_5, (135).step_5, (136).step_5, (45).step_5),
    ((192).step_15, reroll, (36).step_2, (41).step_4, (193).step_15, (194).step_15, (195).step_15, (196).step_15),
    ((46).step_6, (197).step_13, (197).step_13, (197).step_13, (47).step_18, (198).step_6, (197).step_13, (197).step_13),
    ((46).step_6, (199).step_13, (199).step_13, (199).step_13, (200).step_6, (48).step_18, (199).step_13, (199).step_13),
    ((36).step_2, reroll, (36).step_2, (201).step_4, (143).step_19, (144).step_19, (145).step_19, (146).step_19),
    ((41).step_4, reroll, (202).step_2, (41).step_4, (169).step_20, (170).step_20, (171).step_20, (172).step_20),
    ((203).step_15, reroll, (37).step_2, (42).step_4, (204).step_15, (205).step_15, (206).step_15, (207).step_15),
    ((51).step_6, (208).step_14, (208).step_14, (208).step_14, (52).step_18, (209).step_6, (208).step_14, (208).step_14),
    ((51).step_6, (210).step_14, (210).step_14, (210).step_14, (211).step_6, (53).step_18, (210).step_14, (210).step_14),
    ((37).step_2, reroll, (37).step_2, (212).step_4, (150).step_19, (151).step_19, (152).step_19, (153).step_19),
    ((42).step_4, reroll, (213).step_2, (42).step_4, (176).step_20, (177).step_20, (178).step_20, (179).step_20),
    ((36).step_6, (15).step_13, (15).step_13, (15).step_13, (160).step_1, (186).step_3, (36).step_6, (15).step_13),
    ((37).step_6, (22).step_14, (22).step_14, (22).step_14, (161).step_1, (187).step_3, (37).step_6, (22).step_14),
    ((41).step_6, (16).step_13, (16).step_13, (16).step_13, (163).step_1, (189).step_3, (16).step_13, (41).step_6),
    ((42).step_6, (23).step_14, (23).step_14, (23).step_14, (164).step_1, (190).step_3, (23).step_14, (42).step_6),
    ((12).step_15, reroll, (13).step_15, (14).step_15, (76).step_15, (75).step_15, (17).step_15, (18).step_15),
    ((61).step_15, reroll, (66).step_15, (214).step_0, (215).step_15, (216).step_15, (77).step_15, (83).step_15),
    ((88).step_15, reroll, (217).step_0, (100).step_15, (218).step_15, (219).step_15, (104).step_15, (108).step_15),
    ((220).step_0, (221).step_21, (63).step_18, (222).step_0, (221).step_21, (221).step_21, (221).step_21, (221).step_21),
    ((223).step_0, (224).step_22, (64).step_18, (225).step_0, (224).step_22, (224).step_22, (224).step_22, (224).step_22),
    ((226).step_0, reroll, (65).step_18, (227).step_0, (228).step_0, (229).step_0, (230).step_0, (231).step_0),
    ((61).step_15, reroll, (66).step_15, (69).step_0, (215).step_15, (216).step_15, (77).step_15, (83).step_15),
    ((88).step_15, reroll, (94).step_0, (100).step_15, (218).step_15, (219).step_15, (104).step_15, (108).step_15),
    ((232).step_5, reroll, (142).step_5, (149).step_5, (232).step_5, (233).step_6, (234).step_6, (235).step_6),
    ((69).step_18, (67).step_14, (67).step_14, (67).step_14, (69).step_18, (67).step_14, (67).step_14, (67).step_14),
    ((70).step_18, (101).step_14, (101).step_14, (101).step_14, (101).step_14, (70).step_18, (101).step_14, (101).step_14),
    ((236).step_6, reroll, (237).step_6, (238).step_6, (71).step_18, (239).step_6, (240).step_6, (241).step_6),
    ((242).step_6, reroll, (243).step_6, (244).step_6, (72).step_18, (245).step_6, (246).step_6, (247).step_6),
    ((232).step_5, reroll, (142).step_5, (149).step_5, (232).step_5, (248).step_5, (249).step_5, (250).step_5),
    ((251).step_6, reroll, (252).step_6, (253).step_6, (74).step_18, (233).step_6, (254).step_6, (255).step_6),
    ((80).step_0, (16).step_22, (216).step_2, (256).step_4, (16).step_22, (16).step_22, (80).step_0, (16).step_22),
    ((79).step_0, (15).step_21, (215).step_2, (257).step_4, (15).step_21, (15).step_21, (79).step_0, (15).step_21),
    ((61).step_15, reroll, (66).step_15, (258).step_15, (215).step_15, (216).step_15, (77).step_15, (83).step_15),
    ((106).step_0, reroll, (259).step_0, (78).step_18, (260).step_0, (261).step_0, (106).step_0, (262).step_0),
    ((263).step_5, reroll, (143).step_5, (150).step_5, (264).step_5, (265).step_5, (266).step_5, (267).step_5),
    ((268).step_5, reroll, (144).step_5, (151).step_5, (269).step_5, (270).step_5, (271).step_5, (272).step_5),
    ((273).step_5, (82).step_14, (146).step_5, (153).step_5, (273).step_5, (82).step_14, (82).step_14, (82).step_14),
    ((88).step_15, reroll, (274).step_15, (100).step_15, (218).step_15, (219).step_15, (104).step_15, (108).step_15),
    ((81).step_0, reroll, (83).step_18, (275).step_0, (276).step_0, (277).step_0, (81).step_0, (278).step_0),
    ((279).step_5, reroll, (169).step_5, (176).step_5, (280).step_5, (281).step_5, (282).step_5, (283).step_5),
    ((284).step_5, reroll, (170).step_5, (177).step_5, (285).step_5, (286).step_5, (287).step_5, (288).step_5),
    ((289).step_5, (107).step_14, (172).step_5, (179).step_5, (107).step_14, (289).step_5, (107).step_14, (107).step_14),
    ((19).step_15, reroll, (20).step_15, (21).step_15, (103).step_15, (102).step_15, (24).step_15, (25).step_15),
    ((62).step_15, reroll, (67).step_15, (290).step_0, (257).step_15, (256).step_15, (78).step_15, (82).step_15),
    ((89).step_15, reroll, (291).step_0, (101).step_15, (292).step_15, (293).step_15, (105).step_15, (107).step_15),
    ((220).step_0, (294).step_21, (295).step_0, (90).step_18, (294).step_21, (294).step_21, (294).step_21, (294).step_21),
    ((223).step_0, (296).step_22, (297).step_0, (91).step_18, (296).step_22, (296).step_22, (296).step_22, (296).step_22),
    ((298).step_0, reroll, (299).step_0, (92).step_18, (300).step_0, (301).step_0, (302).step_0, (303).step_0),
    ((304).step_5, reroll, (167).step_5, (174).step_5, (305).step_6, (304).step_5, (306).step_6, (307).step_6),
    ((94).step_18, (66).step_13, (66).step_13, (66).step_13, (94).step_18, (66).step_13, (66).step_13, (66).step_13),
    ((95).step_18, (100).step_13, (100).step_13, (100).step_13, (100).step_13, (95).step_18, (100).step_13, (100).step_13),
    ((308).step_6, reroll, (309).step_6, (310).step_6, (311).step_6, (96).step_18, (312).step_6, (313).step_6),
    ((314).step_6, reroll, (315).step_6, (316).step_6, (317).step_6, (97).step_18, (318).step_6, (319).step_6),
    ((320).step_6, reroll, (321).step_6, (322).step_6, (305).step_6, (98).step_18, (323).step_6, (324).step_6),
    ((304).step_5, reroll, (167).step_5, (174).step_5, (325).step_5, (304).step_5, (326).step_5, (327).step_5),
    ((62).step_15, reroll, (67).step_15, (70).step_0, (257).step_15, (256).step_15, (78).step_15, (82).step_15),
    ((89).step_15, reroll, (95).step_0, (101).step_15, (292).step_15, (293).step_15, (105).step_15, (107).step_15),
    ((85).step_0, (23).step_22, (219).step_2, (293).step_4, (23).step_22, (23).step_22, (23).step_22, (85).step_0),
    ((84).step_0, (22).step_21, (218).step_2, (292).step_4, (22).step_21, (22).step_21, (22).step_21, (84).step_0),
    ((62).step_15, reroll, (67).step_15, (328).step_15, (257).step_15, (256).step_15, (78).step_15, (82).step_15),
    ((109).step_0, reroll, (329).step_0, (105).step_18, (330).step_0, (331).step_0, (332).step_0, (109).step_0),
    ((333).step_5, (77).step_13, (145).step_5, (152).step_5, (333).step_5, (77).step_13, (77).step_13, (77).step_13),
    ((89).step_15, reroll, (334).step_15, (101).step_15, (292).step_15, (293).step_15, (105).step_15, (107).step_15),
    ((86).step_0, reroll, (108).step_18, (335).step_0, (336).step_0, (337).step_0, (338).step_0, (86).step_0),
    ((339).step_5, (104).step_13, (171).step_5, (178).step_5, (104).step_13, (339).step_5, (104).step_13, (104).step_13),
    ((110).step_5, reroll, (160).step_5, (161).step_5, (112).step_5, (340).step_6, (39).step_5, (123).step_5),
    ((125).step_5, reroll, (163).step_5, (164).step_5, (341).step_6, (134).step_5, (44).step_5, (138).step_5),
    ((110).step_5, reroll, (160).step_5, (161).step_5, (112).step_5, (117).step_6, (39).step_5, (123).step_5),
    ((125).step_5, reroll, (163).step_5, (164).step_5, (130).step_6, (134).step_5, (44).step_5, (138).step_5),
    ((342).step_15, reroll, (342).step_15, (233).step_0, (265).step_15, (270).step_15, (343).step_0, (344).step_0),
    ((345).step_0, reroll, (115).step_18, (346).step_0, (347).step_0, (348).step_0, (349).step_0, (350).step_0),
    ((351).step_0, reroll, (116).step_18, (352).step_0, (353).step_0, (354).step_0, (355).step_0, (356).step_0),
    ((117).step_18, (113).step_22, (117).step_18, (113).step_22, (113).step_22, (113).step_22, (113).step_22, (113).step_22),
    ((118).step_18, (135).step_22, (135).step_22, (118).step_18, (135).step_22, (135).step_22, (135).step_22, (135).step_22),
    ((342).step_15, reroll, (342).step_15, (248).step_15, (265).step_15, (270).step_15, (357).step_15, (358).step_15),
    ((359).step_0, reroll, (120).step_18, (233).step_0, (360).step_0, (361).step_0, (362).step_0, (363).step_0),
    ((137).step_6, reroll, (364).step_6, (365).step_6, (366).step_6, (121).step_18, (137).step_6, (367).step_6),
    ((368).step_15, (40).step_22, (368).step_15, (40).step_22, (267).step_15, (272).step_15, (40).step_22, (40).step_22),
    ((122).step_6, reroll, (369).step_6, (370).step_6, (123).step_18, (371).step_6, (122).step_6, (372).step_6),
    ((373).step_15, (45).step_22, (45).step_22, (373).step_15, (283).step_15, (288).step_15, (45).step_22, (45).step_22),
    ((111).step_5, reroll, (186).step_5, (187).step_5, (113).step_5, (374).step_6, (121).step_5, (40).step_5),
    ((126).step_5, reroll, (189).step_5, (190).step_5, (375).step_6, (135).step_5, (136).step_5, (45).step_5),
    ((376).step_15, reroll, (305).step_0, (376).step_15, (280).step_15, (285).step_15, (377).step_0, (378).step_0),
    ((379).step_0, reroll, (380).step_0, (128).step_18, (381).step_0, (382).step_0, (383).step_0, (384).step_0),
    ((385).step_0, reroll, (386).step_0, (129).step_18, (387).step_0, (388).step_0, (389).step_0, (390).step_0),
    ((130).step_18, (112).step_21, (130).step_18, (112).step_21, (112).step_21, (112).step_21, (112).step_21, (112).step_21),
    ((131).step_18, (134).step_21, (134).step_21, (131).step_18, (134).step_21, (134).step_21, (134).step_21, (134).step_21),
    ((391).step_0, reroll, (305).step_0, (132).step_18, (392).step_0, (393).step_0, (394).step_0, (395).step_0),
    ((376).step_15, reroll, (325).step_15, (376).step_15, (280).step_15, (285).step_15, (396).step_15, (397).step_15),
    ((111).step_5, reroll, (186).step_5, (187).step_5, (113).step_5, (118).step_6, (121).step_5, (40).step_5),
    ((126).step_5, reroll, (189).step_5, (190).step_5, (131).step_6, (135).step_5, (136).step_5, (45).step_5),
    ((139).step_6, reroll, (398).step_6, (399).step_6, (400).step_6, (136).step_18, (401).step_6, (139).step_6),
    ((402).step_15, (39).step_21, (402).step_15, (39).step_21, (266).step_15, (271).step_15, (39).step_21, (39).step_21),
    ((124).step_6, reroll, (403).step_6, (404).step_6, (138).step_18, (405).step_6, (406).step_6, (124).step_6),
    ((407).step_15, (44).step_21, (44).step_21, (407).step_15, (282).step_15, (287).step_15, (44).step_21, (44).step_21),
    ((36).step_15, (408).step_13, (408).step_13, (408).step_13, (409).step_15, (410).step_15, (36).step_15, (202).step_15),
    ((36).step_15, (411).step_13, (411).step_13, (411).step_13, (409).step_15, (410).step_15, (36).step_15, (202).step_15),
    ((142).step_18, (412).step_13, (412).step_13, (412).step_13, (412).step_13, (412).step_13, (142).step_18, (252).step_23),
    ((143).step_18, (413).step_13, (413).step_13, (413).step_13, (413).step_13, (413).step_13, (143).step_18, (413).step_13),
    ((144).step_18, (414).step_13, (414).step_13, (414).step_13, (414).step_13, (414).step_13, (144).step_18, (414).step_13),
    ((145).step_18, (415).step_13, (77).step_2, (415).step_13, (415).step_13, (415).step_13, (145).step_18, (415).step_13),
    ((146).step_18, (416).step_13, (416).step_13, (82).step_4, (416).step_13, (416).step_13, (146).step_18, (416).step_13),
    ((37).step_15, (417).step_14, (417).step_14, (417).step_14, (418).step_15, (419).step_15, (37).step_15, (213).step_15),
    ((37).step_15, (420).step_14, (420).step_14, (420).step_14, (418).step_15, (419).step_15, (37).step_15, (213).step_15),
    ((149).step_18, (421).step_14, (421).step_14, (421).step_14, (421).step_14, (421).step_14, (149).step_18, (253).step_23),
    ((150).step_18, (412).step_21, (412).step_21, (412).step_21, (412).step_21, (412).step_21, (150).step_18, (412).step_21),
    ((151).step_18, (422).step_14, (422).step_14, (422).step_14, (422).step_14, (422).step_14, (151).step_18, (422).step_14),
    ((152).step_18, (423).step_14, (77).step_2, (423).step_14, (423).step_14, (423).step_14, (152).step_18, (423).step_14),
    ((153).step_18, (424).step_14, (424).step_14, (82).step_4, (424).step_14, (424).step_14, (153).step_18, (424).step_14),
    ((425).step_15, (10).step_21, (137).step_2, (139).step_4, (426).step_15, (427).step_15, (10).step_21, (10).step_21),
    ((428).step_0, (36).step_24, (364).step_2, (398).step_4, (36).step_24, (36).step_24, (429).step_0, (36).step_24),
    ((430).step_0, (37).step_24, (365).step_2, (399).step_4, (37).step_24, (37).step_24, (37).step_24, (431).step_0),
    ((432).step_0, (10).step_21, (366).step_2, (400).step_4, (10).step_21, (10).step_21, (10).step_21, (10).step_21),
    ((137).step_2, (39).step_25, (137).step_2, (401).step_4, (39).step_25, (39).step_25, (39).step_25, (39).step_25),
    ((139).step_4, (40).step_26, (367).step_2, (139).step_4, (40).step_26, (40).step_26, (40).step_26, (40).step_26),
    ((36).step_6, (433).step_13, (433).step_13, (433).step_13, (160).step_18, (410).step_6, (36).step_6, (433).step_13),
    ((37).step_6, (434).step_14, (434).step_14, (434).step_14, (161).step_18, (419).step_6, (37).step_6, (434).step_14),
    ((114).step_6, reroll, (115).step_6, (116).step_6, (117).step_23, (435).step_6, (119).step_6, (120).step_6),
    ((41).step_6, (436).step_13, (436).step_13, (436).step_13, (163).step_18, (437).step_6, (436).step_13, (41).step_6),
    ((42).step_6, (438).step_14, (438).step_14, (438).step_14, (164).step_18, (439).step_6, (438).step_14, (42).step_6),
    ((127).step_6, reroll, (128).step_6, (129).step_6, (130).step_23, (440).step_6, (132).step_6, (133).step_6),
    ((41).step_15, (441).step_13, (441).step_13, (441).step_13, (442).step_15, (437).step_15, (201).step_15, (41).step_15),
    ((167).step_18, (443).step_13, (443).step_13, (443).step_13, (443).step_13, (443).step_13, (321).step_23, (167).step_18),
    ((41).step_15, (444).step_13, (444).step_13, (444).step_13, (442).step_15, (437).step_15, (201).step_15, (41).step_15),
    ((169).step_18, (445).step_13, (445).step_13, (445).step_13, (445).step_13, (445).step_13, (445).step_13, (169).step_18),
    ((170).step_18, (446).step_13, (446).step_13, (446).step_13, (446).step_13, (446).step_13, (446).step_13, (170).step_18),
    ((171).step_18, (447).step_13, (104).step_2, (447).step_13, (447).step_13, (447).step_13, (447).step_13, (171).step_18),
    ((172).step_18, (448).step_13, (448).step_13, (107).step_4, (448).step_13, (448).step_13, (448).step_13, (172).step_18),
    ((42).step_15, (449).step_14, (449).step_14, (449).step_14, (450).step_15, (439).step_15, (212).step_15, (42).step_15),
    ((174).step_18, (451).step_14, (451).step_14, (451).step_14, (451).step_14, (451).step_14, (322).step_23, (174).step_18),
    ((42).step_15, (452).step_14, (452).step_14, (452).step_14, (450).step_15, (439).step_15, (212).step_15, (42).step_15),
    ((176).step_18, (421).step_21, (421).step_21, (421).step_21, (421).step_21, (421).step_21, (421).step_21, (176).step_18),
    ((177).step_18, (453).step_14, (453).step_14, (453).step_14, (453).step_14, (453).step_14, (453).step_14, (177).step_18),
    ((178).step_18, (454).step_14, (104).step_2, (454).step_14, (454).step_14, (454).step_14, (454).step_14, (178).step_18),
    ((179).step_18, (455).step_14, (455).step_14, (107).step_4, (455).step_14, (455).step_14, (455).step_14, (179).step_18),
    ((456).step_15, (11).step_22, (122).step_2, (124).step_4, (457).step_15, (458).step_15, (11).step_22, (11).step_22),
    ((459).step_0, (41).step_27, (369).step_2, (403).step_4, (41).step_27, (41).step_27, (460).step_0, (41).step_27),
    ((461).step_0, (42).step_27, (370).step_2, (404).step_4, (42).step_27, (42).step_27, (42).step_27, (462).step_0),
    ((463).step_0, (11).step_22, (371).step_2, (405).step_4, (11).step_22, (11).step_22, (11).step_22, (11).step_22),
    ((122).step_2, (44).step_28, (122).step_2, (406).step_4, (44).step_28, (44).step_28, (44).step_28, (44).step_28),
    ((124).step_4, (45).step_29, (372).step_2, (124).step_4, (45).step_29, (45).step_29, (45).step_29, (45).step_29),
    ((36).step_6, (464).step_13, (464).step_13, (464).step_13, (409).step_6, (186).step_18, (36).step_6, (464).step_13),
    ((37).step_6, (465).step_14, (465).step_14, (465).step_14, (418).step_6, (187).step_18, (37).step_6, (465).step_14),
    ((114).step_6, reroll, (115).step_6, (116).step_6, (466).step_6, (118).step_23, (119).step_6, (120).step_6),
    ((41).step_6, (467).step_13, (467).step_13, (467).step_13, (442).step_6, (189).step_18, (467).step_13, (41).step_6),
    ((42).step_6, (468).step_14, (468).step_14, (468).step_14, (450).step_6, (190).step_18, (468).step_14, (42).step_6),
    ((127).step_6, reroll, (128).step_6, (129).step_6, (469).step_6, (131).step_23, (132).step_6, (133).step_6),
    ((46).step_15, (470).step_13, (470).step_13, (470).step_13, (200).step_15, (198).step_15, (49).step_15, (50).step_15),
    ((193).step_18, (471).step_13, (471).step_13, (471).step_13, (471).step_13, (471).step_13, (471).step_13, (471).step_13),
    ((194).step_18, (472).step_13, (472).step_13, (472).step_13, (472).step_13, (472).step_13, (472).step_13, (472).step_13),
    ((195).step_18, (473).step_13, (60).step_2, (473).step_13, (473).step_13, (473).step_13, (473).step_13, (473).step_13),
    ((196).step_18, (474).step_13, (474).step_13, (87).step_4, (474).step_13, (474).step_13, (474).step_13, (474).step_13),
    ((61).step_6, reroll, (66).step_6, (52).step_0, (433).step_1, (436).step_3, (77).step_6, (83).step_6),
    ((475).step_0, (48).step_22, (410).step_2, (437).step_4, (471).step_30, (48).step_22, (48).step_22, (48).step_22),
    ((62).step_6, reroll, (67).step_6, (53).step_0, (464).step_1, (467).step_3, (78).step_6, (82).step_6),
    ((476).step_0, (47).step_21, (409).step_2, (442).step_4, (471).step_30, (47).step_21, (47).step_21, (47).step_21),
    ((477).step_0, reroll, (321).step_0, (201).step_18, (445).step_30, reroll, (478).step_0, (479).step_0),
    ((480).step_0, reroll, (202).step_18, (252).step_0, (413).step_30, reroll, (481).step_0, (482).step_0),
    ((51).step_15, (483).step_14, (483).step_14, (483).step_14, (211).step_15, (209).step_15, (54).step_15, (55).step_15),
    ((204).step_18, (484).step_21, (484).step_21, (484).step_21, (484).step_21, (484).step_21, (484).step_21, (484).step_21),
    ((205).step_18, (485).step_14, (485).step_14, (485).step_14, (485).step_14, (485).step_14, (485).step_14, (485).step_14),
    ((206).step_18, (486).step_14, (60).step_2, (486).step_14, (486).step_14, (486).step_14, (486).step_14, (486).step_14),
    ((207).step_18, (487).step_14, (487).step_14, (87).step_4, (487).step_14, (487).step_14, (487).step_14, (487).step_14),
    ((88).step_6, reroll, (47).step_0, (100).step_6, (434).step_1, (438).step_3, (104).step_6, (108).step_6),
    ((488).step_0, (53).step_22, (419).step_2, (439).step_4, (53).step_22, (485).step_31, (53).step_22, (53).step_22),
    ((89).step_6, reroll, (48).step_0, (101).step_6, (465).step_1, (468).step_3, (105).step_6, (107).step_6),
    ((489).step_0, (52).step_21, (418).step_2, (450).step_4, (52).step_21, (485).step_31, (52).step_21, (52).step_21),
    ((490).step_0, reroll, (322).step_0, (212).step_18, reroll, (453).step_31, (491).step_0, (492).step_0),
    ((493).step_0, reroll, (213).step_18, (253).step_0, reroll, (422).step_31, (494).step_0, (495).step_0),
    ((496).step_6, (62).step_14, (62).step_14, (62).step_14, (214).step_18, (351).step_6, (62).step_14, (62).step_14),
    ((79).step_0, (433).step_21, (215).step_18, (497).step_0, (433).step_21, (433).step_21, (79).step_0, (433).step_21),
    ((80).step_0, (436).step_22, (216).step_18, (498).step_0, (436).step_22, (436).step_22, (80).step_0, (436).step_22),
    ((499).step_6, (61).step_13, (61).step_13, (61).step_13, (217).step_18, (345).step_6, (61).step_13, (61).step_13),
    ((84).step_0, (434).step_21, (218).step_18, (500).step_0, (434).step_21, (434).step_21, (434).step_21, (84).step_0),
    ((85).step_0, (438).step_22, (219).step_18, (501).step_0, (438).step_22, (438).step_22, (438).step_22, (85).step_0),
    ((502).step_5, reroll, (193).step_5, (204).step_5, (79).step_1, (84).step_3, (426).step_5, (457).step_5),
    ((110).step_0, reroll, (433).step_2, (434).step_4, (112).step_0, (64).step_6, (39).step_0, (123).step_0),
    ((503).step_6, (90).step_14, (471).step_2, (90).step_14, (497).step_1, (500).step_3, (90).step_14, (90).step_14),
    ((504).step_5, reroll, (194).step_5, (205).step_5, (80).step_1, (85).step_3, (427).step_5, (458).step_5),
    ((125).step_0, reroll, (436).step_2, (438).step_4, (63).step_6, (134).step_0, (44).step_0, (138).step_0),
    ((505).step_6, (91).step_14, (91).step_14, (485).step_4, (498).step_1, (501).step_3, (91).step_14, (91).step_14),
    ((506).step_5, (87).step_14, (196).step_5, (207).step_5, (81).step_1, (86).step_3, (87).step_14, (87).step_14),
    ((507).step_6, (87).step_14, (87).step_14, (87).step_14, (275).step_1, (335).step_3, (87).step_14, (87).step_14),
    ((508).step_6, (84).step_32, (84).step_32, (84).step_32, (276).step_1, (336).step_3, (509).step_6, (84).step_32),
    ((510).step_6, (85).step_32, (85).step_32, (85).step_32, (277).step_1, (337).step_3, (85).step_32, (511).step_6),
    ((81).step_1, (104).step_33, (104).step_33, (104).step_33, (81).step_1, (338).step_3, (104).step_33, (104).step_33),
    ((86).step_3, (107).step_34, (107).step_34, (107).step_34, (278).step_1, (86).step_3, (107).step_34, (107).step_34),
    ((68).step_5, reroll, (512).step_5, (513).step_5, (71).step_5, (72).step_5, (73).step_5, (74).step_5),
    ((233).step_18, (514).step_14, (514).step_14, (514).step_14, (514).step_14, (514).step_14, (514).step_14, (514).step_14),
    ((234).step_18, (139).step_14, (515).step_2, (139).step_14, (139).step_14, (139).step_14, (139).step_14, (139).step_14),
    ((235).step_18, (124).step_14, (124).step_14, (516).step_4, (124).step_14, (124).step_14, (124).step_14, (124).step_14),
    ((503).step_15, (375).step_14, (517).step_2, (375).step_14, (387).step_15, (353).step_15, (375).step_14, (375).step_14),
    ((237).step_18, (442).step_14, (94).step_35, (442).step_14, (442).step_14, (442).step_14, (259).step_35, (442).step_14),
    ((238).step_18, (450).step_14, (69).step_35, (450).step_14, (450).step_14, (450).step_14, (450).step_14, (275).step_35),
    ((239).step_18, (131).step_14, (131).step_14, (131).step_14, (131).step_14, (131).step_14, (131).step_14, (131).step_14),
    ((240).step_18, (400).step_14, (517).step_2, (400).step_14, (400).step_14, (400).step_14, (400).step_14, (400).step_14),
    ((241).step_18, (518).step_14, (518).step_14, (133).step_4, (518).step_14, (518).step_14, (518).step_14, (518).step_14),
    ((505).step_15, (374).step_14, (374).step_14, (514).step_4, (388).step_15, (354).step_15, (374).step_14, (374).step_14),
    ((243).step_18, (437).step_14, (437).step_14, (95).step_36, (437).step_14, (437).step_14, (329).step_36, (437).step_14),
    ((244).step_18, (439).step_14, (439).step_14, (70).step_36, (439).step_14, (439).step_14, (439).step_14, (335).step_36),
    ((245).step_18, (118).step_14, (118).step_14, (118).step_14, (118).step_14, (118).step_14, (118).step_14, (118).step_14),
    ((246).step_18, (519).step_14, (119).step_2, (519).step_14, (519).step_14, (519).step_14, (519).step_14, (519).step_14),
    ((247).step_18, (405).step_14, (405).step_14, (514).step_4, (405).step_14, (405).step_14, (405).step_14, (405).step_14),
    ((233).step_23, reroll, (346).step_23, (352).step_23, (239).step_23, (245).step_23, (248).step_18, (233).step_23),
    ((39).step_1, reroll, (69).step_16, (70).step_17, (39).step_1, (121).step_3, (39).step_1, (254).step_23),
    ((40).step_3, reroll, (69).step_16, (70).step_17, (123).step_1, (40).step_3, (40).step_3, (255).step_23),
    ((507).step_15, (516).step_14, (516).step_14, (516).step_14, (390).step_15, (356).step_15, (516).step_14, (516).step_14),
    ((252).step_18, (41).step_14, (41).step_14, (41).step_14, (41).step_14, (41).step_14, (41).step_14, (41).step_14),
    ((253).step_18, (42).step_14, (42).step_14, (42).step_14, (42).step_14, (42).step_14, (42).step_14, (42).step_14),
    ((254).step_18, (139).step_14, (139).step_14, (139).step_14, (139).step_14, (139).step_14, (139).step_14, (139).step_14),
    ((255).step_18, (124).step_14, (124).step_14, (124).step_14, (124).step_14, (124).step_14, (124).step_14, (124).step_14),
    ((80).step_0, (467).step_22, (520).step_0, (256).step_18, (467).step_22, (467).step_22, (80).step_0, (467).step_22),
    ((79).step_0, (464).step_21, (521).step_0, (257).step_18, (464).step_21, (464).step_21, (79).step_0, (464).step_21),
    ((68).step_0, reroll, (69).step_23, (513).step_0, (71).step_0, (72).step_0, (73).step_0, (74).step_0),
    ((522).step_6, (77).step_13, (77).step_13, (77).step_13, (259).step_18, (77).step_13, (77).step_13, (77).step_13),
    ((523).step_6, (79).step_37, (79).step_37, (79).step_37, (260).step_18, (524).step_6, (509).step_6, (79).step_37),
    ((525).step_6, (80).step_37, (80).step_37, (80).step_37, (261).step_18, (526).step_6, (80).step_37, (511).step_6),
    ((527).step_6, (81).step_37, (81).step_37, (81).step_37, (262).step_18, (362).step_6, (81).step_37, (81).step_37),
    ((79).step_5, (408).step_21, (521).step_5, (497).step_5, (408).step_21, (408).step_21, (79).step_5, (528).step_5),
    ((79).step_5, (413).step_13, (521).step_5, (497).step_5, (413).step_13, (413).step_13, (79).step_5, (528).step_5),
    ((265).step_18, (414).step_21, (414).step_21, (414).step_21, (414).step_21, (414).step_21, (265).step_18, (360).step_23),
    ((266).step_18, (415).step_21, (415).step_21, (415).step_21, (39).step_1, (415).step_21, (266).step_18, (415).step_21),
    ((267).step_18, (416).step_21, (416).step_21, (416).step_21, (416).step_21, (40).step_3, (267).step_18, (416).step_21),
    ((80).step_5, (441).step_22, (520).step_5, (498).step_5, (441).step_22, (441).step_22, (80).step_5, (529).step_5),
    ((80).step_5, (422).step_14, (520).step_5, (498).step_5, (422).step_14, (422).step_14, (80).step_5, (529).step_5),
    ((270).step_18, (446).step_22, (446).step_22, (446).step_22, (446).step_22, (446).step_22, (270).step_18, (361).step_23),
    ((271).step_18, (447).step_22, (447).step_22, (447).step_22, (39).step_1, (447).step_22, (271).step_18, (447).step_22),
    ((272).step_18, (448).step_22, (448).step_22, (448).step_22, (448).step_22, (40).step_3, (272).step_18, (448).step_22),
    ((81).step_5, reroll, (530).step_5, (275).step_5, (276).step_5, (277).step_5, (81).step_5, (278).step_5),
    ((93).step_0, reroll, (94).step_23, (531).step_0, (96).step_0, (97).step_0, (98).step_0, (99).step_0),
    ((507).step_6, (82).step_14, (82).step_14, (82).step_14, (275).step_18, (82).step_14, (82).step_14, (82).step_14),
    ((508).step_6, (84).step_32, (84).step_32, (84).step_32, (276).step_18, (532).step_6, (509).step_6, (84).step_32),
    ((510).step_6, (85).step_32, (85).step_32, (85).step_32, (277).step_18, (533).step_6, (85).step_32, (511).step_6),
    ((534).step_6, (86).step_32, (86).step_32, (86).step_32, (278).step_18, (363).step_6, (86).step_32, (86).step_32),
    ((84).step_5, (417).step_21, (535).step_5, (500).step_5, (417).step_21, (417).step_21, (536).step_5, (84).step_5),
    ((280).step_18, (537).step_21, (537).step_21, (537).step_21, (537).step_21, (537).step_21, (392).step_23, (280).step_18),
    ((84).step_5, (445).step_13, (535).step_5, (500).step_5, (445).step_13, (445).step_13, (536).step_5, (84).step_5),
    ((282).step_18, (423).step_21, (423).step_21, (423).step_21, (44).step_1, (423).step_21, (423).step_21, (282).step_18),
    ((283).step_18, (424).step_21, (424).step_21, (424).step_21, (424).step_21, (45).step_3, (424).step_21, (283).step_18),
    ((85).step_5, (449).step_22, (538).step_5, (501).step_5, (449).step_22, (449).step_22, (539).step_5, (85).step_5),
    ((285).step_18, (540).step_22, (540).step_22, (540).step_22, (540).step_22, (540).step_22, (393).step_23, (285).step_18),
    ((85).step_5, (453).step_14, (538).step_5, (501).step_5, (453).step_14, (453).step_14, (539).step_5, (85).step_5),
    ((287).step_18, (454).step_22, (454).step_22, (454).step_22, (44).step_1, (454).step_22, (454).step_22, (287).step_18),
    ((288).step_18, (455).step_22, (455).step_22, (455).step_22, (455).step_22, (45).step_3, (455).step_22, (288).step_18),
    ((86).step_5, reroll, (541).step_5, (335).step_5, (336).step_5, (337).step_5, (338).step_5, (86).step_5),
    ((496).step_6, (89).step_14, (89).step_14, (89).step_14, (385).step_6, (290).step_18, (89).step_14, (89).step_14),
    ((499).step_6, (88).step_13, (88).step_13, (88).step_13, (379).step_6, (291).step_18, (88).step_13, (88).step_13),
    ((84).step_0, (465).step_21, (535).step_0, (292).step_18, (465).step_21, (465).step_21, (465).step_21, (84).step_0),
    ((85).step_0, (468).step_22, (538).step_0, (293).step_18, (468).step_22, (468).step_22, (468).step_22, (85).step_0),
    ((111).step_0, reroll, (464).step_2, (465).step_4, (113).step_0, (91).step_6, (121).step_0, (40).step_0),
    ((542).step_6, (63).step_13, (471).step_2, (63).step_13, (521).step_1, (535).step_3, (63).step_13, (63).step_13),
    ((126).step_0, reroll, (467).step_2, (468).step_4, (90).step_6, (135).step_0, (136).step_0, (45).step_0),
    ((543).step_6, (64).step_13, (64).step_13, (485).step_4, (520).step_1, (538).step_3, (64).step_13, (64).step_13),
    ((544).step_5, (60).step_13, (195).step_5, (206).step_5, (106).step_1, (109).step_3, (60).step_13, (60).step_13),
    ((522).step_6, (60).step_13, (60).step_13, (60).step_13, (259).step_1, (329).step_3, (60).step_13, (60).step_13),
    ((523).step_6, (79).step_37, (79).step_37, (79).step_37, (260).step_1, (330).step_3, (509).step_6, (79).step_37),
    ((525).step_6, (80).step_37, (80).step_37, (80).step_37, (261).step_1, (331).step_3, (80).step_37, (511).step_6),
    ((106).step_1, (77).step_38, (77).step_38, (77).step_38, (106).step_1, (332).step_3, (77).step_38, (77).step_38),
    ((109).step_3, (82).step_39, (82).step_39, (82).step_39, (262).step_1, (109).step_3, (82).step_39, (82).step_39),
    ((93).step_5, reroll, (545).step_5, (531).step_5, (96).step_5, (97).step_5, (98).step_5, (99).step_5),
    ((305).step_18, (517).step_13, (517).step_13, (517).step_13, (517).step_13, (517).step_13, (517).step_13, (517).step_13),
    ((306).step_18, (137).step_13, (515).step_2, (137).step_13, (137).step_13, (137).step_13, (137).step_13, (137).step_13),
    ((307).step_18, (122).step_13, (122).step_13, (516).step_4, (122).step_13, (122).step_13, (122).step_13, (122).step_13),
    ((542).step_15, (341).step_13, (517).step_2, (341).step_13, (381).step_15, (347).step_15, (341).step_13, (341).step_13),
    ((309).step_18, (409).step_13, (94).step_35, (409).step_13, (409).step_13, (409).step_13, (259).step_35, (409).step_13),
    ((310).step_18, (418).step_13, (69).step_35, (418).step_13, (418).step_13, (418).step_13, (418).step_13, (275).step_35),
    ((311).step_18, (130).step_13, (130).step_13, (130).step_13, (130).step_13, (130).step_13, (130).step_13, (130).step_13),
    ((312).step_18, (366).step_13, (517).step_2, (366).step_13, (366).step_13, (366).step_13, (366).step_13, (366).step_13),
    ((313).step_18, (546).step_13, (546).step_13, (133).step_4, (546).step_13, (546).step_13, (546).step_13, (546).step_13),
    ((543).step_15, (340).step_13, (340).step_13, (514).step_4, (382).step_15, (348).step_15, (340).step_13, (340).step_13),
    ((315).step_18, (410).step_13, (410).step_13, (95).step_36, (410).step_13, (410).step_13, (329).step_36, (410).step_13),
    ((316).step_18, (419).step_13, (419).step_13, (70).step_36, (419).step_13, (419).step_13, (419).step_13, (335).step_36),
    ((317).step_18, (117).step_13, (117).step_13, (117).step_13, (117).step_13, (117).step_13, (117).step_13, (117).step_13),
    ((318).step_18, (547).step_13, (119).step_2, (547).step_13, (547).step_13, (547).step_13, (547).step_13, (547).step_13),
    ((319).step_18, (371).step_13, (371).step_13, (514).step_4, (371).step_13, (371).step_13, (371).step_13, (371).step_13),
    ((522).step_15, (515).step_13, (515).step_13, (515).step_13, (383).step_15, (349).step_15, (515).step_13, (515).step_13),
    ((321).step_18, (36).step_13, (36).step_13, (36).step_13, (36).step_13, (36).step_13, (36).step_13, (36).step_13),
    ((322).step_18, (37).step_13, (37).step_13, (37).step_13, (37).step_13, (37).step_13, (37).step_13, (37).step_13),
    ((323).step_18, (137).step_13, (137).step_13, (137).step_13, (137).step_13, (137).step_13, (137).step_13, (137).step_13),
    ((324).step_18, (122).step_13, (122).step_13, (122).step_13, (122).step_13, (122).step_13, (122).step_13, (122).step_13),
    ((305).step_23, reroll, (380).step_23, (386).step_23, (311).step_23, (317).step_23, (305).step_23, (325).step_18),
    ((44).step_1, reroll, (94).step_16, (95).step_17, (44).step_1, (136).step_3, (323).step_23, (44).step_1),
    ((45).step_3, reroll, (94).step_16, (95).step_17, (138).step_1, (45).step_3, (324).step_23, (45).step_3),
    ((68).step_0, reroll, (512).step_0, (70).step_23, (71).step_0, (72).step_0, (73).step_0, (74).step_0),
    ((522).step_6, (104).step_13, (104).step_13, (104).step_13, (104).step_13, (329).step_18, (104).step_13, (104).step_13),
    ((523).step_6, (79).step_37, (79).step_37, (79).step_37, (548).step_6, (330).step_18, (509).step_6, (79).step_37),
    ((525).step_6, (80).step_37, (80).step_37, (80).step_37, (549).step_6, (331).step_18, (80).step_37, (511).step_6),
    ((550).step_6, (106).step_37, (106).step_37, (106).step_37, (394).step_6, (332).step_18, (106).step_37, (106).step_37),
    ((106).step_5, reroll, (259).step_5, (551).step_5, (260).step_5, (261).step_5, (106).step_5, (262).step_5),
    ((93).step_0, reroll, (545).step_0, (95).step_23, (96).step_0, (97).step_0, (98).step_0, (99).step_0),
    ((507).step_6, (107).step_14, (107).step_14, (107).step_14, (107).step_14, (335).step_18, (107).step_14, (107).step_14),
    ((508).step_6, (84).step_32, (84).step_32, (84).step_32, (552).step_6, (336).step_18, (509).step_6, (84).step_32),
    ((510).step_6, (85).step_32, (85).step_32, (85).step_32, (553).step_6, (337).step_18, (85).step_32, (511).step_6),
    ((554).step_6, (109).step_32, (109).step_32, (109).step_32, (395).step_6, (338).step_18, (109).step_32, (109).step_32),
    ((109).step_5, reroll, (329).step_5, (555).step_5, (330).step_5, (331).step_5, (332).step_5, (109).step_5),
    ((556).step_0, (111).step_22, (340).step_18, (242).step_0, (111).step_22, (111).step_22, (111).step_22, (111).step_22),
    ((557).step_0, (110).step_21, (341).step_18, (236).step_0, (110).step_21, (110).step_21, (110).step_21, (110).step_21),
    ((114).step_15, reroll, (115).step_15, (116).step_15, (466).step_15, (435).step_15, (119).step_15, (120).step_15),
    ((343).step_18, (109).step_22, (109).step_22, (109).step_22, (558).step_1, (109).step_22, (109).step_22, (109).step_22),
    ((344).step_18, (86).step_22, (86).step_22, (86).step_22, (86).step_22, (559).step_3, (86).step_22, (86).step_22),
    ((475).step_5, (291).step_22, (315).step_5, (243).step_5, (517).step_30, (291).step_22, (291).step_22, (291).step_22),
    ((346).step_18, (95).step_22, (95).step_22, (95).step_22, (95).step_22, (95).step_22, (95).step_22, (95).step_22),
    ((347).step_18, (535).step_22, (535).step_22, (535).step_22, (130).step_30, (535).step_22, (366).step_30, (535).step_22),
    ((348).step_18, (538).step_22, (538).step_22, (538).step_22, (117).step_30, (538).step_22, (538).step_22, (371).step_30),
    ((349).step_18, (329).step_22, (329).step_22, (329).step_22, (517).step_30, (329).step_22, (329).step_22, (329).step_22),
    ((350).step_18, (541).step_22, (541).step_22, (541).step_22, (541).step_22, (99).step_3, (541).step_22, (541).step_22),
    ((488).step_5, (290).step_22, (316).step_5, (244).step_5, (290).step_22, (514).step_31, (290).step_22, (290).step_22),
    ((352).step_18, (70).step_22, (70).step_22, (70).step_22, (70).step_22, (70).step_22, (70).step_22, (70).step_22),
    ((353).step_18, (500).step_22, (500).step_22, (500).step_22, (500).step_22, (131).step_31, (400).step_31, (500).step_22),
    ((354).step_18, (501).step_22, (501).step_22, (501).step_22, (501).step_22, (118).step_31, (501).step_22, (405).step_31),
    ((355).step_18, (555).step_22, (555).step_22, (555).step_22, (73).step_1, (555).step_22, (555).step_22, (555).step_22),
    ((356).step_18, (335).step_22, (335).step_22, (335).step_22, (335).step_22, (514).step_31, (335).step_22, (335).step_22),
    ((77).step_2, reroll, (77).step_2, (78).step_4, (117).step_7, (118).step_10, (77).step_2, (362).step_23),
    ((82).step_4, reroll, (83).step_2, (82).step_4, (117).step_7, (118).step_10, (82).step_4, (363).step_23),
    ((463).step_5, (559).step_22, (319).step_5, (247).step_5, (559).step_22, (559).step_22, (559).step_22, (559).step_22),
    ((360).step_18, (84).step_22, (84).step_22, (84).step_22, (84).step_22, (84).step_22, (84).step_22, (84).step_22),
    ((361).step_18, (85).step_22, (85).step_22, (85).step_22, (85).step_22, (85).step_22, (85).step_22, (85).step_22),
    ((362).step_18, (109).step_22, (109).step_22, (109).step_22, (109).step_22, (109).step_22, (109).step_22, (109).step_22),
    ((363).step_18, (86).step_22, (86).step_22, (86).step_22, (86).step_22, (86).step_22, (86).step_22, (86).step_22),
    ((428).step_0, (36).step_24, (364).step_18, (560).step_0, (36).step_24, (36).step_24, (429).step_0, (36).step_24),
    ((430).step_0, (37).step_24, (365).step_18, (561).step_0, (37).step_24, (37).step_24, (37).step_24, (431).step_0),
    ((432).step_0, (39).step_21, (366).step_18, (39).step_21, (39).step_21, (39).step_21, (39).step_21, (39).step_21),
    ((562).step_0, (122).step_24, (367).step_18, (254).step_0, (122).step_24, (122).step_24, (122).step_24, (122).step_24),
    ((122).step_15, reroll, (369).step_15, (370).step_15, (546).step_15, (371).step_15, (122).step_15, (372).step_15),
    ((459).step_0, (41).step_27, (369).step_18, (563).step_0, (41).step_27, (41).step_27, (460).step_0, (41).step_27),
    ((461).step_0, (42).step_27, (370).step_18, (564).step_0, (42).step_27, (42).step_27, (42).step_27, (462).step_0),
    ((463).step_0, (40).step_22, (371).step_18, (40).step_22, (40).step_22, (40).step_22, (40).step_22, (40).step_22),
    ((565).step_0, (124).step_27, (372).step_18, (255).step_0, (124).step_27, (124).step_27, (124).step_27, (124).step_27),
    ((124).step_15, reroll, (403).step_15, (404).step_15, (518).step_15, (405).step_15, (406).step_15, (124).step_15),
    ((556).step_0, (126).step_22, (314).step_0, (374).step_18, (126).step_22, (126).step_22, (126).step_22, (126).step_22),
    ((557).step_0, (125).step_21, (308).step_0, (375).step_18, (125).step_21, (125).step_21, (125).step_21, (125).step_21),
    ((127).step_15, reroll, (128).step_15, (129).step_15, (469).step_15, (440).step_15, (132).step_15, (133).step_15),
    ((377).step_18, (106).step_21, (106).step_21, (106).step_21, (558).step_1, (106).step_21, (106).step_21, (106).step_21),
    ((378).step_18, (81).step_21, (81).step_21, (81).step_21, (81).step_21, (559).step_3, (81).step_21, (81).step_21),
    ((476).step_5, (217).step_21, (309).step_5, (237).step_5, (517).step_30, (217).step_21, (217).step_21, (217).step_21),
    ((380).step_18, (94).step_21, (94).step_21, (94).step_21, (94).step_21, (94).step_21, (94).step_21, (94).step_21),
    ((381).step_18, (521).step_21, (521).step_21, (521).step_21, (130).step_30, (521).step_21, (366).step_30, (521).step_21),
    ((382).step_18, (520).step_21, (520).step_21, (520).step_21, (117).step_30, (520).step_21, (520).step_21, (371).step_30),
    ((383).step_18, (259).step_21, (259).step_21, (259).step_21, (517).step_30, (259).step_21, (259).step_21, (259).step_21),
    ((384).step_18, (530).step_21, (530).step_21, (530).step_21, (530).step_21, (99).step_3, (530).step_21, (530).step_21),
    ((489).step_5, (214).step_21, (310).step_5, (238).step_5, (214).step_21, (514).step_31, (214).step_21, (214).step_21),
    ((386).step_18, (69).step_21, (69).step_21, (69).step_21, (69).step_21, (69).step_21, (69).step_21, (69).step_21),
    ((387).step_18, (497).step_21, (497).step_21, (497).step_21, (497).step_21, (131).step_31, (400).step_31, (497).step_21),
    ((388).step_18, (498).step_21, (498).step_21, (498).step_21, (498).step_21, (118).step_31, (498).step_21, (405).step_31),
    ((389).step_18, (551).step_21, (551).step_21, (551).step_21, (73).step_1, (551).step_21, (551).step_21, (551).step_21),
    ((390).step_18, (275).step_21, (275).step_21, (275).step_21, (275).step_21, (514).step_31, (275).step_21, (275).step_21),
    ((432).step_5, (558).step_21, (312).step_5, (240).step_5, (558).step_21, (558).step_21, (558).step_21, (558).step_21),
    ((392).step_18, (79).step_21, (79).step_21, (79).step_21, (79).step_21, (79).step_21, (79).step_21, (79).step_21),
    ((393).step_18, (80).step_21, (80).step_21, (80).step_21, (80).step_21, (80).step_21, (80).step_21, (80).step_21),
    ((394).step_18, (106).step_21, (106).step_21, (106).step_21, (106).step_21, (106).step_21, (106).step_21, (106).step_21),
    ((395).step_18, (81).step_21, (81).step_21, (81).step_21, (81).step_21, (81).step_21, (81).step_21, (81).step_21),
    ((104).step_2, reroll, (104).step_2, (105).step_4, (130).step_7, (131).step_10, (394).step_23, (104).step_2),
    ((107).step_4, reroll, (108).step_2, (107).step_4, (130).step_7, (131).step_10, (395).step_23, (107).step_4),
    ((428).step_0, (36).step_24, (566).step_0, (398).step_18, (36).step_24, (36).step_24, (429).step_0, (36).step_24),
    ((430).step_0, (37).step_24, (567).step_0, (399).step_18, (37).step_24, (37).step_24, (37).step_24, (431).step_0),
    ((432).step_0, (44).step_21, (44).step_21, (400).step_18, (44).step_21, (44).step_21, (44).step_21, (44).step_21),
    ((568).step_0, (137).step_24, (323).step_0, (401).step_18, (137).step_24, (137).step_24, (137).step_24, (137).step_24),
    ((137).step_15, reroll, (364).step_15, (365).step_15, (366).step_15, (547).step_15, (137).step_15, (367).step_15),
    ((459).step_0, (41).step_27, (569).step_0, (403).step_18, (41).step_27, (41).step_27, (460).step_0, (41).step_27),
    ((461).step_0, (42).step_27, (570).step_0, (404).step_18, (42).step_27, (42).step_27, (42).step_27, (462).step_0),
    ((463).step_0, (45).step_22, (45).step_22, (405).step_18, (45).step_22, (45).step_22, (45).step_22, (45).step_22),
    ((571).step_0, (139).step_27, (324).step_0, (406).step_18, (139).step_27, (139).step_27, (139).step_27, (139).step_27),
    ((139).step_15, reroll, (398).step_15, (399).step_15, (400).step_15, (519).step_15, (401).step_15, (139).step_15),
    ((572).step_0, reroll, (573).step_6, (232).step_6, (574).step_0, (342).step_0, (402).step_0, (368).step_0),
    ((476).step_0, (160).step_21, (409).step_18, (160).step_21, (413).step_30, (160).step_21, (160).step_21, (160).step_21),
    ((475).step_0, (186).step_22, (410).step_18, (186).step_22, (413).step_30, (186).step_22, (186).step_22, (186).step_22),
    ((573).step_0, reroll, (411).step_18, (148).step_0, (575).step_0, (342).step_0, (402).step_0, (368).step_0),
    ((232).step_0, reroll, (148).step_6, (149).step_0, (232).step_0, (151).step_6, (152).step_6, (153).step_6),
    ((574).step_6, reroll, (575).step_6, (232).step_6, (413).step_18, (269).step_6, (333).step_6, (273).step_6),
    ((342).step_6, reroll, (342).step_6, (151).step_0, (269).step_0, (270).step_0, (271).step_0, (272).step_0),
    ((333).step_0, (77).step_24, (402).step_6, (152).step_0, (333).step_0, (271).step_6, (77).step_24, (77).step_24),
    ((273).step_0, (82).step_27, (368).step_6, (153).step_0, (273).step_0, (272).step_6, (82).step_27, (82).step_27),
    ((572).step_0, reroll, (304).step_6, (576).step_6, (574).step_0, (342).step_0, (402).step_0, (368).step_0),
    ((489).step_0, (161).step_21, (418).step_18, (161).step_21, (161).step_21, (422).step_31, (161).step_21, (161).step_21),
    ((488).step_0, (187).step_22, (419).step_18, (187).step_22, (187).step_22, (422).step_31, (187).step_22, (187).step_22),
    ((573).step_0, reroll, (141).step_0, (420).step_18, (575).step_0, (342).step_0, (402).step_0, (368).step_0),
    ((232).step_0, reroll, (142).step_0, (175).step_6, (232).step_0, (177).step_6, (178).step_6, (179).step_6),
    ((577).step_6, reroll, (304).step_6, (578).step_6, (422).step_18, (286).step_6, (339).step_6, (289).step_6),
    ((333).step_0, (77).step_24, (145).step_0, (407).step_6, (333).step_0, (287).step_6, (77).step_24, (77).step_24),
    ((273).step_0, (82).step_27, (146).step_0, (373).step_6, (273).step_0, (288).step_6, (82).step_27, (82).step_27),
    ((154).step_15, reroll, (155).step_15, (156).step_15, (157).step_15, (579).step_15, (158).step_15, (159).step_15),
    ((426).step_18, (580).step_21, (580).step_21, (580).step_21, (10).step_1, (580).step_21, (580).step_21, (580).step_21),
    ((427).step_18, (581).step_22, (581).step_22, (581).step_22, (10).step_1, (581).step_22, (581).step_22, (581).step_22),
    ((477).step_5, reroll, (321).step_5, (582).step_5, (517).step_30, reroll, (478).step_5, (479).step_5),
    ((515).step_30, reroll, (36).step_2, (37).step_30, (517).step_30, (119).step_30, (137).step_30, (122).step_30),
    ((490).step_5, reroll, (322).step_5, (583).step_5, reroll, (514).step_31, (491).step_5, (492).step_5),
    ((516).step_31, reroll, (37).step_2, (42).step_31, (133).step_31, (514).step_31, (139).step_31, (124).step_31),
    ((391).step_5, reroll, (305).step_5, (584).step_5, (392).step_5, (393).step_5, (394).step_5, (395).step_5),
    ((110).step_0, reroll, (66).step_6, (161).step_0, (112).step_0, (216).step_6, (39).step_0, (123).step_0),
    ((110).step_0, reroll, (160).step_0, (100).step_6, (112).step_0, (219).step_6, (39).step_0, (123).step_0),
    ((585).step_0, (118).step_27, (435).step_18, (245).step_0, (118).step_27, (118).step_27, (118).step_27, (118).step_27),
    ((125).step_0, reroll, (66).step_6, (164).step_0, (215).step_6, (134).step_0, (44).step_0, (138).step_0),
    ((475).step_0, (189).step_22, (189).step_22, (437).step_18, (445).step_30, (189).step_22, (189).step_22, (189).step_22),
    ((125).step_0, reroll, (163).step_0, (100).step_6, (218).step_6, (134).step_0, (44).step_0, (138).step_0),
    ((488).step_0, (190).step_22, (190).step_22, (439).step_18, (190).step_22, (453).step_31, (190).step_22, (190).step_22),
    ((586).step_0, (131).step_27, (317).step_0, (440).step_18, (131).step_27, (131).step_27, (131).step_27, (131).step_27),
    ((587).step_0, reroll, (573).step_6, (232).step_6, (376).step_0, (577).step_0, (407).step_0, (373).step_0),
    ((476).step_0, (163).step_21, (163).step_21, (442).step_18, (445).step_30, (163).step_21, (163).step_21, (163).step_21),
    ((304).step_0, reroll, (141).step_6, (174).step_0, (143).step_6, (304).step_0, (145).step_6, (146).step_6),
    ((576).step_0, reroll, (444).step_18, (175).step_0, (376).step_0, (578).step_0, (407).step_0, (373).step_0),
    ((574).step_6, reroll, (575).step_6, (232).step_6, (264).step_6, (445).step_18, (333).step_6, (273).step_6),
    ((342).step_6, reroll, (342).step_6, (177).step_0, (285).step_0, (286).step_0, (287).step_0, (288).step_0),
    ((339).step_0, (104).step_24, (402).step_6, (178).step_0, (266).step_6, (339).step_0, (104).step_24, (104).step_24),
    ((289).step_0, (107).step_27, (368).step_6, (179).step_0, (267).step_6, (289).step_0, (107).step_27, (107).step_27),
    ((587).step_0, reroll, (304).step_6, (576).step_6, (376).step_0, (577).step_0, (407).step_0, (373).step_0),
    ((489).step_0, (164).step_21, (164).step_21, (450).step_18, (164).step_21, (453).step_31, (164).step_21, (164).step_21),
    ((304).step_0, reroll, (167).step_0, (168).step_6, (169).step_6, (304).step_0, (171).step_6, (172).step_6),
    ((576).step_0, reroll, (168).step_0, (452).step_18, (376).step_0, (578).step_0, (407).step_0, (373).step_0),
    ((577).step_6, reroll, (304).step_6, (578).step_6, (281).step_6, (453).step_18, (339).step_6, (289).step_6),
    ((339).step_0, (104).step_24, (171).step_0, (407).step_6, (282).step_6, (339).step_0, (104).step_24, (104).step_24),
    ((289).step_0, (107).step_27, (172).step_0, (373).step_6, (283).step_6, (289).step_0, (107).step_27, (107).step_27),
    ((180).step_15, reroll, (181).step_15, (182).step_15, (588).step_15, (183).step_15, (184).step_15, (185).step_15),
    ((457).step_18, (589).step_21, (589).step_21, (589).step_21, (589).step_21, (11).step_3, (589).step_21, (589).step_21),
    ((458).step_18, (590).step_22, (590).step_22, (590).step_22, (590).step_22, (11).step_3, (590).step_22, (590).step_22),
    ((480).step_5, reroll, (591).step_5, (252).step_5, (517).step_30, reroll, (481).step_5, (482).step_5),
    ((515).step_30, reroll, (36).step_30, (41).step_4, (517).step_30, (119).step_30, (137).step_30, (122).step_30),
    ((493).step_5, reroll, (592).step_5, (253).step_5, reroll, (514).step_31, (494).step_5, (495).step_5),
    ((516).step_31, reroll, (41).step_31, (42).step_4, (133).step_31, (514).step_31, (139).step_31, (124).step_31),
    ((359).step_5, reroll, (593).step_5, (233).step_5, (360).step_5, (361).step_5, (362).step_5, (363).step_5),
    ((111).step_0, reroll, (67).step_6, (187).step_0, (113).step_0, (256).step_6, (121).step_0, (40).step_0),
    ((111).step_0, reroll, (186).step_0, (101).step_6, (113).step_0, (293).step_6, (121).step_0, (40).step_0),
    ((594).step_0, (117).step_24, (466).step_18, (239).step_0, (117).step_24, (117).step_24, (117).step_24, (117).step_24),
    ((126).step_0, reroll, (67).step_6, (190).step_0, (257).step_6, (135).step_0, (136).step_0, (45).step_0),
    ((126).step_0, reroll, (189).step_0, (101).step_6, (292).step_6, (135).step_0, (136).step_0, (45).step_0),
    ((595).step_0, (130).step_24, (311).step_0, (469).step_18, (130).step_24, (130).step_24, (130).step_24, (130).step_24),
    ((572).step_6, reroll, (573).step_6, (232).step_6, (408).step_1, (441).step_3, (333).step_6, (273).step_6),
    ((574).step_6, reroll, (575).step_6, (232).step_6, (413).step_30, (422).step_31, (333).step_6, (273).step_6),
    ((342).step_6, reroll, (342).step_6, (205).step_0, (414).step_1, (446).step_3, (427).step_0, (458).step_0),
    ((402).step_6, (39).step_37, (402).step_6, (206).step_0, (415).step_1, (447).step_3, (39).step_37, (39).step_37),
    ((368).step_6, (40).step_32, (368).step_6, (207).step_0, (416).step_1, (448).step_3, (40).step_32, (40).step_32),
    ((345).step_5, reroll, (596).step_5, (346).step_5, (347).step_5, (348).step_5, (349).step_5, (350).step_5),
    ((379).step_5, reroll, (380).step_5, (597).step_5, (381).step_5, (382).step_5, (383).step_5, (384).step_5),
    ((428).step_5, (36).step_13, (566).step_5, (560).step_5, (36).step_13, (36).step_13, (429).step_5, (36).step_13),
    ((106).step_1, (145).step_40, (145).step_40, (145).step_40, (106).step_1, (332).step_3, (137).step_41, (145).step_40),
    ((109).step_3, (146).step_40, (146).step_40, (146).step_40, (262).step_1, (109).step_3, (122).step_41, (146).step_40),
    ((459).step_5, (41).step_14, (569).step_5, (563).step_5, (41).step_14, (41).step_14, (460).step_5, (41).step_14),
    ((81).step_1, (171).step_42, (171).step_42, (171).step_42, (81).step_1, (338).step_3, (137).step_41, (171).step_42),
    ((86).step_3, (172).step_42, (172).step_42, (172).step_42, (278).step_1, (86).step_3, (122).step_41, (172).step_42),
    ((587).step_6, reroll, (304).step_6, (576).step_6, (417).step_1, (449).step_3, (339).step_6, (289).step_6),
    ((232).step_0, reroll, (412).step_2, (421).step_4, (232).step_0, (205).step_6, (206).step_6, (207).step_6),
    ((577).step_6, reroll, (304).step_6, (578).step_6, (445).step_30, (453).step_31, (339).step_6, (289).step_6),
    ((407).step_6, (44).step_37, (195).step_0, (407).step_6, (423).step_1, (454).step_3, (44).step_37, (44).step_37),
    ((373).step_6, (45).step_32, (196).step_0, (373).step_6, (424).step_1, (455).step_3, (45).step_32, (45).step_32),
    ((351).step_5, reroll, (598).step_5, (352).step_5, (353).step_5, (354).step_5, (355).step_5, (356).step_5),
    ((385).step_5, reroll, (386).step_5, (599).step_5, (387).step_5, (388).step_5, (389).step_5, (390).step_5),
    ((430).step_5, (37).step_13, (567).step_5, (561).step_5, (37).step_13, (37).step_13, (37).step_13, (431).step_5),
    ((106).step_1, (152).step_40, (152).step_40, (152).step_40, (106).step_1, (332).step_3, (152).step_40, (139).step_43),
    ((109).step_3, (153).step_40, (153).step_40, (153).step_40, (262).step_1, (109).step_3, (153).step_40, (124).step_43),
    ((461).step_5, (42).step_14, (570).step_5, (564).step_5, (42).step_14, (42).step_14, (42).step_14, (462).step_5),
    ((81).step_1, (178).step_42, (178).step_42, (178).step_42, (81).step_1, (338).step_3, (178).step_42, (139).step_43),
    ((86).step_3, (179).step_42, (179).step_42, (179).step_42, (278).step_1, (86).step_3, (179).step_42, (124).step_43),
    ((600).step_15, reroll, (601).step_5, (602).step_5, (603).step_15, (233).step_15, (234).step_15, (235).step_15),
    ((503).step_6, (257).step_14, (413).step_2, (257).step_14, (497).step_18, (257).step_14, (257).step_14, (257).step_14),
    ((505).step_6, (256).step_14, (256).step_14, (422).step_4, (498).step_18, (256).step_14, (256).step_14, (256).step_14),
    ((604).step_15, reroll, (605).step_5, (606).step_5, (305).step_15, (607).step_15, (306).step_15, (307).step_15),
    ((503).step_6, (292).step_14, (445).step_2, (292).step_14, (292).step_14, (500).step_18, (292).step_14, (292).step_14),
    ((505).step_6, (293).step_14, (293).step_14, (453).step_4, (293).step_14, (501).step_18, (293).step_14, (293).step_14),
    ((220).step_5, (608).step_21, (295).step_5, (222).step_5, (608).step_21, (608).step_21, (609).step_5, (610).step_5),
    ((236).step_15, reroll, (237).step_15, (238).step_15, (611).step_15, (239).step_15, (240).step_15, (241).step_15),
    ((223).step_5, (612).step_22, (297).step_5, (225).step_5, (612).step_22, (612).step_22, (613).step_5, (614).step_5),
    ((242).step_15, reroll, (243).step_15, (244).step_15, (615).step_15, (245).step_15, (246).step_15, (247).step_15),
    ((226).step_5, reroll, (616).step_5, (227).step_5, (228).step_5, (229).step_5, (230).step_5, (231).step_5),
    ((251).step_15, reroll, (252).step_15, (253).step_15, (617).step_15, (233).step_15, (254).step_15, (255).step_15),
    ((618).step_15, reroll, (517).step_2, reroll, (619).step_15, (360).step_15, (620).step_15, (621).step_15),
    ((558).step_35, reroll, (517).step_2, (73).step_35, (79).step_35, (80).step_35, (106).step_35, (81).step_35),
    ((622).step_15, reroll, reroll, (514).step_4, (623).step_15, (361).step_15, (624).step_15, (625).step_15),
    ((559).step_36, reroll, (99).step_36, (514).step_4, (84).step_36, (85).step_36, (109).step_36, (86).step_36),
    ((626).step_6, (69).step_37, (69).step_37, (69).step_37, (512).step_18, (346).step_6, (69).step_37, (69).step_37),
    ((627).step_6, (70).step_32, (70).step_32, (70).step_32, (513).step_18, (352).step_6, (70).step_32, (70).step_32),
    ((577).step_15, reroll, (304).step_15, (578).step_15, (281).step_15, (286).step_15, (339).step_15, (289).step_15),
    ((572).step_15, reroll, (573).step_15, (232).step_15, (263).step_15, (268).step_15, (333).step_15, (273).step_15),
    ((587).step_15, reroll, (304).step_15, (576).step_15, (279).step_15, (284).step_15, (339).step_15, (289).step_15),
    ((574).step_15, reroll, (575).step_15, (232).step_15, (264).step_15, (269).step_15, (333).step_15, (273).step_15),
    ((628).step_0, (138).step_21, (138).step_21, (518).step_18, (138).step_21, (138).step_21, (138).step_21, (138).step_21),
    ((629).step_0, (136).step_22, (136).step_22, (519).step_18, (136).step_22, (136).step_22, (136).step_22, (136).step_22),
    ((543).step_6, (216).step_13, (216).step_13, (422).step_4, (520).step_18, (216).step_13, (216).step_13, (216).step_13),
    ((542).step_6, (215).step_13, (413).step_2, (215).step_13, (521).step_18, (215).step_13, (215).step_13, (215).step_13),
    ((320).step_15, reroll, (321).step_15, (322).step_15, (305).step_15, (630).step_15, (323).step_15, (324).step_15),
    ((631).step_15, reroll, (517).step_2, reroll, (392).step_15, (632).step_15, (633).step_15, (634).step_15),
    ((117).step_2, (330).step_22, (117).step_2, (330).step_22, (79).step_1, (330).step_22, (330).step_22, (330).step_22),
    ((635).step_15, reroll, reroll, (514).step_4, (393).step_15, (636).step_15, (637).step_15, (638).step_15),
    ((118).step_4, (331).step_22, (331).step_22, (118).step_4, (80).step_1, (331).step_22, (331).step_22, (331).step_22),
    ((554).step_15, (109).step_22, (109).step_22, (109).step_22, (395).step_15, (639).step_15, (109).step_22, (109).step_22),
    ((618).step_6, reroll, (413).step_2, reroll, (528).step_18, (360).step_6, (620).step_6, (621).step_6),
    ((622).step_6, reroll, reroll, (422).step_4, (529).step_18, (361).step_6, (624).step_6, (625).step_6),
    ((640).step_6, (83).step_13, (83).step_13, (83).step_13, (530).step_18, (83).step_13, (83).step_13, (83).step_13),
    ((641).step_6, (95).step_32, (95).step_32, (95).step_32, (386).step_6, (531).step_18, (95).step_32, (95).step_32),
    ((117).step_2, (336).step_22, (117).step_2, (336).step_22, (336).step_22, (84).step_3, (336).step_22, (336).step_22),
    ((118).step_4, (337).step_22, (337).step_22, (118).step_4, (337).step_22, (85).step_3, (337).step_22, (337).step_22),
    ((534).step_15, (86).step_22, (86).step_22, (86).step_22, (642).step_15, (363).step_15, (86).step_22, (86).step_22),
    ((542).step_6, (218).step_13, (445).step_2, (218).step_13, (218).step_13, (535).step_18, (218).step_13, (218).step_13),
    ((631).step_6, reroll, (445).step_2, reroll, (392).step_6, (536).step_18, (633).step_6, (634).step_6),
    ((376).step_6, reroll, (143).step_0, (376).step_6, (264).step_0, (265).step_0, (266).step_0, (267).step_0),
    ((543).step_6, (219).step_13, (219).step_13, (453).step_4, (219).step_13, (538).step_18, (219).step_13, (219).step_13),
    ((635).step_6, reroll, reroll, (453).step_4, (393).step_6, (539).step_18, (637).step_6, (638).step_6),
    ((376).step_6, reroll, (169).step_0, (376).step_6, (280).step_0, (281).step_0, (282).step_0, (283).step_0),
    ((640).step_6, (108).step_13, (108).step_13, (108).step_13, (108).step_13, (541).step_18, (108).step_13, (108).step_13),
    ((308).step_15, reroll, (309).step_15, (310).step_15, (311).step_15, (643).step_15, (312).step_15, (313).step_15),
    ((314).step_15, reroll, (315).step_15, (316).step_15, (317).step_15, (644).step_15, (318).step_15, (319).step_15),
    ((298).step_5, reroll, (299).step_5, (645).step_5, (300).step_5, (301).step_5, (302).step_5, (303).step_5),
    ((646).step_6, (94).step_37, (94).step_37, (94).step_37, (380).step_6, (545).step_18, (94).step_37, (94).step_37),
    ((628).step_0, (123).step_21, (546).step_18, (123).step_21, (123).step_21, (123).step_21, (123).step_21, (123).step_21),
    ((629).step_0, (121).step_22, (547).step_18, (121).step_22, (121).step_22, (121).step_22, (121).step_22, (121).step_22),
    ((130).step_2, (260).step_21, (130).step_2, (260).step_21, (79).step_1, (260).step_21, (260).step_21, (260).step_21),
    ((131).step_4, (261).step_21, (261).step_21, (131).step_4, (80).step_1, (261).step_21, (261).step_21, (261).step_21),
    ((550).step_15, (106).step_21, (106).step_21, (106).step_21, (394).step_15, (647).step_15, (106).step_21, (106).step_21),
    ((648).step_6, (78).step_14, (78).step_14, (78).step_14, (551).step_18, (78).step_14, (78).step_14, (78).step_14),
    ((130).step_2, (276).step_21, (130).step_2, (276).step_21, (276).step_21, (84).step_3, (276).step_21, (276).step_21),
    ((131).step_4, (277).step_21, (277).step_21, (131).step_4, (277).step_21, (85).step_3, (277).step_21, (277).step_21),
    ((527).step_15, (81).step_21, (81).step_21, (81).step_21, (649).step_15, (362).step_15, (81).step_21, (81).step_21),
    ((648).step_6, (105).step_14, (105).step_14, (105).step_14, (105).step_14, (555).step_18, (105).step_14, (105).step_14),
    ((650).step_5, reroll, (607).step_5, (233).step_5, (651).step_5, (652).step_5, (343).step_5, (344).step_5),
    ((653).step_5, reroll, (305).step_5, (603).step_5, (654).step_5, (655).step_5, (377).step_5, (378).step_5),
    ((572).step_5, reroll, (140).step_5, (147).step_5, (574).step_5, (342).step_5, (402).step_5, (368).step_5),
    ((587).step_5, reroll, (166).step_5, (173).step_5, (376).step_5, (577).step_5, (407).step_5, (373).step_5),
    ((69).step_1, (398).step_14, (36).step_2, (398).step_14, (69).step_1, (398).step_14, (398).step_14, (398).step_14),
    ((70).step_3, (399).step_14, (37).step_2, (399).step_14, (399).step_14, (70).step_3, (399).step_14, (399).step_14),
    ((571).step_5, (139).step_14, (324).step_5, (656).step_5, (139).step_14, (139).step_14, (139).step_14, (139).step_14),
    ((69).step_1, (403).step_14, (403).step_14, (41).step_4, (69).step_1, (403).step_14, (403).step_14, (403).step_14),
    ((70).step_3, (404).step_14, (404).step_14, (42).step_4, (404).step_14, (70).step_3, (404).step_14, (404).step_14),
    ((565).step_5, (124).step_14, (657).step_5, (255).step_5, (124).step_14, (124).step_14, (124).step_14, (124).step_14),
    ((94).step_1, (364).step_13, (36).step_2, (364).step_13, (94).step_1, (364).step_13, (364).step_13, (364).step_13),
    ((95).step_3, (365).step_13, (37).step_2, (365).step_13, (365).step_13, (95).step_3, (365).step_13, (365).step_13),
    ((568).step_5, (137).step_13, (323).step_5, (658).step_5, (137).step_13, (137).step_13, (137).step_13, (137).step_13),
    ((94).step_1, (369).step_13, (369).step_13, (41).step_4, (94).step_1, (369).step_13, (369).step_13, (369).step_13),
    ((95).step_3, (370).step_13, (370).step_13, (42).step_4, (370).step_13, (95).step_3, (370).step_13, (370).step_13),
    ((562).step_5, (122).step_13, (659).step_5, (254).step_5, (122).step_13, (122).step_13, (122).step_13, (122).step_13),
    ((558).step_5, reroll, (217).step_5, (214).step_5, (341).step_15, (340).step_15, (558).step_5, (660).step_5),
    ((515).step_15, reroll, (94).step_5, (69).step_5, (341).step_15, (340).step_15, (515).step_15, (661).step_15),
    ((558).step_5, reroll, (217).step_5, (214).step_5, (130).step_15, (117).step_15, (558).step_5, (660).step_5),
    ((662).step_5, reroll, (94).step_5, (69).step_5, (130).step_15, (117).step_15, (662).step_5, reroll),
    ((516).step_15, reroll, (95).step_5, (70).step_5, (375).step_15, (374).step_15, (663).step_15, (516).step_15),
    ((559).step_5, reroll, (291).step_5, (290).step_5, (131).step_15, (118).step_15, (664).step_5, (559).step_5),
    ((665).step_5, reroll, (95).step_5, (70).step_5, (131).step_15, (118).step_15, reroll, (665).step_5),
    ((629).step_0, (38).step_22, (547).step_2, (519).step_4, (38).step_22, (38).step_22, (38).step_22, (38).step_22),
    ((333).step_0, (77).step_24, (415).step_2, (423).step_4, (333).step_0, (427).step_6, (77).step_24, (77).step_24),
    ((339).step_0, (104).step_24, (447).step_2, (454).step_4, (426).step_6, (339).step_0, (104).step_24, (104).step_24),
    ((582).step_18, (201).step_14, (201).step_14, (201).step_14, (201).step_14, (201).step_14, (37).step_41, (201).step_14),
    ((583).step_18, (212).step_14, (212).step_14, (212).step_14, (212).step_14, (212).step_14, (212).step_14, (42).step_43),
    ((584).step_18, (73).step_21, (73).step_21, (73).step_21, (73).step_21, (73).step_21, (73).step_21, (73).step_21),
    ((585).step_5, (118).step_14, (644).step_5, (245).step_5, (118).step_14, (118).step_14, (118).step_14, (118).step_14),
    ((594).step_5, (117).step_13, (643).step_5, (239).step_5, (117).step_13, (117).step_13, (117).step_13, (117).step_13),
    ((559).step_5, reroll, (291).step_5, (290).step_5, (375).step_15, (374).step_15, (664).step_5, (559).step_5),
    ((628).step_0, (43).step_21, (546).step_2, (518).step_4, (43).step_21, (43).step_21, (43).step_21, (43).step_21),
    ((273).step_0, (82).step_27, (416).step_2, (424).step_4, (273).step_0, (458).step_6, (82).step_27, (82).step_27),
    ((289).step_0, (107).step_27, (448).step_2, (455).step_4, (457).step_6, (289).step_0, (107).step_27, (107).step_27),
    ((591).step_18, (202).step_13, (202).step_13, (202).step_13, (202).step_13, (202).step_13, (36).step_41, (202).step_13),
    ((592).step_18, (213).step_13, (213).step_13, (213).step_13, (213).step_13, (213).step_13, (213).step_13, (41).step_43),
    ((593).step_18, (99).step_22, (99).step_22, (99).step_22, (99).step_22, (99).step_22, (99).step_22, (99).step_22),
    ((586).step_5, (131).step_14, (317).step_5, (615).step_5, (131).step_14, (131).step_14, (131).step_14, (131).step_14),
    ((595).step_5, (130).step_13, (311).step_5, (611).step_5, (130).step_13, (130).step_13, (130).step_13, (130).step_13),
    ((596).step_18, (545).step_22, (545).step_22, (545).step_22, (94).step_1, (545).step_22, (545).step_22, (545).step_22),
    ((597).step_18, (512).step_21, (512).step_21, (512).step_21, (69).step_1, (512).step_21, (512).step_21, (512).step_21),
    ((598).step_18, (531).step_22, (531).step_22, (531).step_22, (531).step_22, (95).step_3, (531).step_22, (531).step_22),
    ((599).step_18, (513).step_21, (513).step_21, (513).step_21, (513).step_21, (70).step_3, (513).step_21, (513).step_21),
    ((496).step_15, (516).step_14, (516).step_14, (516).step_14, (385).step_15, (351).step_15, (430).step_15, (461).step_15),
    ((601).step_18, (37).step_13, (37).step_13, (37).step_13, (37).step_13, (37).step_13, (37).step_13, (252).step_44),
    ((602).step_18, (42).step_14, (42).step_14, (42).step_14, (42).step_14, (42).step_14, (42).step_14, (253).step_44),
    ((603).step_18, (68).step_21, (68).step_21, (68).step_21, (68).step_21, (68).step_21, (68).step_21, (68).step_21),
    ((499).step_15, (515).step_13, (515).step_13, (515).step_13, (379).step_15, (345).step_15, (428).step_15, (459).step_15),
    ((605).step_18, (36).step_13, (36).step_13, (36).step_13, (36).step_13, (36).step_13, (321).step_44, (36).step_13),
    ((606).step_18, (41).step_14, (41).step_14, (41).step_14, (41).step_14, (41).step_14, (322).step_44, (41).step_14),
    ((607).step_18, (114).step_13, (114).step_13, (114).step_13, (114).step_13, (114).step_13, (114).step_13, (114).step_13),
    ((572).step_0, reroll, (408).step_2, (417).step_4, (574).step_0, (342).step_0, (402).step_0, (368).step_0),
    ((79).step_1, reroll, (143).step_45, (150).step_45, (79).step_1, (536).step_3, (266).step_45, (267).step_45),
    ((84).step_3, reroll, (169).step_46, (176).step_46, (528).step_1, (84).step_3, (282).step_46, (283).step_46),
    ((611).step_18, (469).step_14, (130).step_2, (469).step_14, (469).step_14, (469).step_14, (469).step_14, (469).step_14),
    ((587).step_0, reroll, (441).step_2, (449).step_4, (376).step_0, (577).step_0, (407).step_0, (373).step_0),
    ((80).step_1, reroll, (144).step_45, (151).step_45, (80).step_1, (539).step_3, (271).step_45, (272).step_45),
    ((85).step_3, reroll, (170).step_46, (177).step_46, (529).step_1, (85).step_3, (287).step_46, (288).step_46),
    ((615).step_18, (440).step_14, (440).step_14, (131).step_4, (440).step_14, (440).step_14, (440).step_14, (440).step_14),
    ((640).step_6, (65).step_13, (65).step_13, (65).step_13, (530).step_1, (541).step_3, (65).step_13, (65).step_13),
    ((617).step_18, (133).step_14, (133).step_14, (133).step_14, (133).step_14, (133).step_14, (133).step_14, (133).step_14),
    ((508).step_15, (84).step_22, (84).step_22, (84).step_22, (552).step_15, (532).step_15, (509).step_15, (84).step_22),
    ((619).step_18, (528).step_21, (528).step_21, (528).step_21, (528).step_21, (528).step_21, (79).step_47, (528).step_21),
    ((122).step_2, (282).step_42, (122).step_2, (406).step_4, (282).step_42, (282).step_42, (106).step_47, (282).step_42),
    ((124).step_4, (283).step_42, (372).step_2, (124).step_4, (283).step_42, (283).step_42, (81).step_47, (283).step_42),
    ((510).step_15, (85).step_22, (85).step_22, (85).step_22, (553).step_15, (533).step_15, (85).step_22, (511).step_15),
    ((623).step_18, (529).step_21, (529).step_21, (529).step_21, (529).step_21, (529).step_21, (529).step_21, (84).step_48),
    ((122).step_2, (287).step_42, (122).step_2, (406).step_4, (287).step_42, (287).step_42, (287).step_42, (109).step_48),
    ((124).step_4, (288).step_42, (372).step_2, (124).step_4, (288).step_42, (288).step_42, (288).step_42, (86).step_48),
    ((641).step_15, (95).step_22, (95).step_22, (95).step_22, (386).step_15, (598).step_15, (95).step_22, (95).step_22),
    ((627).step_15, (70).step_22, (70).step_22, (70).step_22, (599).step_15, (352).step_15, (70).step_22, (70).step_22),
    ((666).step_5, reroll, (667).step_5, (617).step_5, (619).step_5, (623).step_5, (649).step_5, (642).step_5),
    ((668).step_5, reroll, (630).step_5, (669).step_5, (632).step_5, (636).step_5, (647).step_5, (639).step_5),
    ((630).step_18, (119).step_13, (119).step_13, (119).step_13, (119).step_13, (119).step_13, (119).step_13, (119).step_13),
    ((523).step_15, (79).step_21, (79).step_21, (79).step_21, (548).step_15, (524).step_15, (509).step_15, (79).step_21),
    ((632).step_18, (536).step_22, (536).step_22, (536).step_22, (536).step_22, (536).step_22, (80).step_47, (536).step_22),
    ((137).step_2, (266).step_40, (137).step_2, (401).step_4, (266).step_40, (266).step_40, (106).step_47, (266).step_40),
    ((139).step_4, (267).step_40, (367).step_2, (139).step_4, (267).step_40, (267).step_40, (81).step_47, (267).step_40),
    ((525).step_15, (80).step_21, (80).step_21, (80).step_21, (549).step_15, (526).step_15, (80).step_21, (511).step_15),
    ((636).step_18, (539).step_22, (539).step_22, (539).step_22, (539).step_22, (539).step_22, (539).step_22, (85).step_48),
    ((137).step_2, (271).step_40, (137).step_2, (401).step_4, (271).step_40, (271).step_40, (271).step_40, (109).step_48),
    ((139).step_4, (272).step_40, (367).step_2, (139).step_4, (272).step_40, (272).step_40, (272).step_40, (86).step_48),
    ((639).step_18, (338).step_22, (338).step_22, (338).step_22, (338).step_22, (109).step_3, (338).step_22, (338).step_22),
    ((670).step_15, reroll, (591).step_15, (592).step_15, (667).step_15, (593).step_15, (659).step_15, (657).step_15),
    ((626).step_15, (69).step_21, (69).step_21, (69).step_21, (597).step_15, (346).step_15, (69).step_21, (69).step_21),
    ((642).step_18, (278).step_21, (278).step_21, (278).step_21, (278).step_21, (86).step_3, (278).step_21, (278).step_21),
    ((643).step_18, (466).step_13, (117).step_2, (466).step_13, (466).step_13, (466).step_13, (466).step_13, (466).step_13),
    ((644).step_18, (435).step_13, (435).step_13, (118).step_4, (435).step_13, (435).step_13, (435).step_13, (435).step_13),
    ((648).step_6, (92).step_14, (92).step_14, (92).step_14, (551).step_1, (555).step_3, (92).step_14, (92).step_14),
    ((646).step_15, (94).step_21, (94).step_21, (94).step_21, (380).step_15, (596).step_15, (94).step_21, (94).step_21),
    ((647).step_18, (332).step_22, (332).step_22, (332).step_22, (106).step_1, (332).step_22, (332).step_22, (332).step_22),
    ((671).step_15, reroll, (582).step_15, (583).step_15, (584).step_15, (669).step_15, (658).step_15, (656).step_15),
    ((649).step_18, (262).step_21, (262).step_21, (262).step_21, (81).step_1, (262).step_21, (262).step_21, (262).step_21),
    ((556).step_5, (559).step_22, (314).step_5, (242).step_5, (559).step_22, (559).step_22, (525).step_5, (510).step_5),
    ((651).step_18, (84).step_22, (84).step_22, (84).step_22, (84).step_22, (84).step_22, (393).step_44, (84).step_22),
    ((652).step_18, (85).step_22, (85).step_22, (85).step_22, (85).step_22, (85).step_22, (85).step_22, (361).step_44),
    ((557).step_5, (558).step_21, (308).step_5, (236).step_5, (558).step_21, (558).step_21, (523).step_5, (508).step_5),
    ((654).step_18, (79).step_21, (79).step_21, (79).step_21, (79).step_21, (79).step_21, (392).step_44, (79).step_21),
    ((655).step_18, (80).step_21, (80).step_21, (80).step_21, (80).step_21, (80).step_21, (80).step_21, (360).step_44),
    ((656).step_18, (406).step_14, (406).step_14, (139).step_4, (406).step_14, (406).step_14, (406).step_14, (406).step_14),
    ((657).step_18, (372).step_13, (372).step_13, (124).step_4, (372).step_13, (372).step_13, (372).step_13, (372).step_13),
    ((658).step_18, (401).step_14, (137).step_2, (401).step_14, (401).step_14, (401).step_14, (401).step_14, (401).step_14),
    ((659).step_18, (367).step_13, (122).step_2, (367).step_13, (367).step_13, (367).step_13, (367).step_13, (367).step_13),
    ((672).step_6, reroll, (480).step_6, (493).step_6, (660).step_18, (359).step_6, (562).step_6, (565).step_6),
    ((672).step_0, reroll, (661).step_18, (251).step_0, (618).step_0, (622).step_0, (527).step_0, (534).step_0),
    ((573).step_5, reroll, (141).step_5, (148).step_5, (575).step_5, (342).step_5, (402).step_5, (368).step_5),
    ((673).step_0, reroll, (320).step_0, (663).step_18, (631).step_0, (635).step_0, (550).step_0, (554).step_0),
    ((673).step_6, reroll, (477).step_6, (490).step_6, (391).step_6, (664).step_18, (568).step_6, (571).step_6),
    ((576).step_5, reroll, (168).step_5, (175).step_5, (376).step_5, (578).step_5, (407).step_5, (373).step_5),
    ((628).step_5, (660).step_21, (313).step_5, (241).step_5, (660).step_21, (660).step_21, (660).step_21, (660).step_21),
    ((667).step_18, (674).step_13, (674).step_13, (674).step_13, (674).step_13, (674).step_13, (674).step_13, (674).step_13),
    ((629).step_5, (664).step_22, (318).step_5, (246).step_5, (664).step_22, (664).step_22, (664).step_22, (664).step_22),
    ((669).step_18, (675).step_14, (675).step_14, (675).step_14, (675).step_14, (675).step_14, (675).step_14, (675).step_14),
    ((640).step_15, (661).step_13, (661).step_13, (661).step_13, (384).step_15, (350).step_15, (661).step_13, (661).step_13),
    ((648).step_15, (663).step_14, (663).step_14, (663).step_14, (389).step_15, (355).step_15, (663).step_14, (663).step_14),
    ((676).step_5, (516).step_14, (307).step_5, (235).step_5, (378).step_15, (344).step_15, (516).step_14, (516).step_14),
    ((677).step_5, (515).step_13, (306).step_5, (234).step_5, (377).step_15, (343).step_15, (515).step_13, (515).step_13),
    ((660).step_44, reroll, (575).step_6, (74).step_44, (528).step_44, (529).step_44, (262).step_44, (278).step_44),
    ((664).step_44, reroll, (98).step_44, (578).step_6, (536).step_44, (539).step_44, (332).step_44, (338).step_44),
    ((672).step_5, reroll, (670).step_5, (251).step_5, (618).step_5, (622).step_5, (527).step_5, (534).step_5),
    ((673).step_5, reroll, (320).step_5, (671).step_5, (631).step_5, (635).step_5, (550).step_5, (554).step_5),
)


if __name__ == "__main__":
    lb_hay_single()
