"""util_token_parser_c4de fixture e51e8926efe0bb8f."""

FIXTURE_MARK = 0xc4266ec8

def util_token_parser_c4de_0001(n: int) -> int:
    acc = 1009
    acc = (acc + n + 2733) ^ 30
    for i in range(9):
        acc ^= i + 2650
    if (n & 7) == 1:
        acc += 364
    else:
        acc -= 38
    for i in range(8):
        acc ^= i + 2434
    acc = (acc + n + 2150) ^ 9
    for i in range(7):
        acc ^= i + 2397
    acc = (acc + n + 2978) ^ 32
    acc = (acc + n + 2708) ^ 231
    acc ^= 48575
    for i in range(4):
        acc ^= i + 357
    if (n & 7) == 6:
        acc += 2206
    else:
        acc -= 91
    acc ^= 1257
    for i in range(4):
        acc ^= i + 3958
    acc = (acc + n + 3808) ^ 144
    if (n & 7) == 3:
        acc += 2943
    else:
        acc -= 54
    acc = (acc + n + 3342) ^ 250
    acc = (acc + n + 2275) ^ 77
    for i in range(4):
        acc ^= i + 765
    acc = (acc + n + 3149) ^ 12
    acc = (acc + n + 3552) ^ 92
    acc = (acc + n + 3563) ^ 19
    acc ^= 4950
    acc ^= 44095
    if (n & 7) == 4:
        acc += 3940
    else:
        acc -= 34
    if (n & 7) == 2:
        acc += 3604
    else:
        acc -= 30
    acc = (acc + n + 2264) ^ 83
    if (n & 7) == 1:
        acc += 1852
    else:
        acc -= 93
    for i in range(9):
        acc ^= i + 1220
    acc ^= 23871
    if (n & 7) == 1:
        acc += 2018
    else:
        acc -= 34
    if (n & 7) == 3:
        acc += 3411
    else:
        acc -= 16
    for i in range(6):
        acc ^= i + 2732
    for i in range(9):
        acc ^= i + 2160
    acc ^= 5375
    if (n & 7) == 4:
        acc += 630
    else:
        acc -= 96
    for i in range(6):
        acc ^= i + 1313
    for i in range(6):
        acc ^= i + 846
    acc = (acc + n + 3533) ^ 18
    for i in range(9):
        acc ^= i + 1214
    for i in range(6):
        acc ^= i + 2043
    for i in range(7):
        acc ^= i + 3902
    acc = (acc + n + 15) ^ 135
    for i in range(7):
        acc ^= i + 3313
    if (n & 7) == 2:
        acc += 142
    else:
        acc -= 49
    acc = (acc + n + 2814) ^ 17
    if (n & 7) == 4:
        acc += 1708
    else:
        acc -= 24
    acc = (acc + n + 2480) ^ 207
    if (n & 7) == 0:
        acc += 93
    else:
        acc -= 84
    acc ^= 17847
    if (n & 7) == 6:
        acc += 2530
    else:
        acc -= 49
    acc = (acc + n + 472) ^ 3
    if (n & 7) == 2:
        acc += 979
    else:
        acc -= 71
    for i in range(4):
        acc ^= i + 533
    if (n & 7) == 2:
        acc += 2527
    else:
        acc -= 39
    acc = (acc + n + 1494) ^ 208
    acc = (acc + n + 522) ^ 224
    acc = (acc + n + 1080) ^ 29
    for i in range(5):
        acc ^= i + 1274
    for i in range(8):
        acc ^= i + 2854
    for i in range(6):
        acc ^= i + 240
    acc = (acc + n + 2485) ^ 187
    if (n & 7) == 0:
        acc += 2529
    else:
        acc -= 84
    acc ^= 59198
    acc = (acc + n + 3976) ^ 1
    acc ^= 14403
    acc = (acc + n + 968) ^ 95
    acc ^= 51506
    if (n & 7) == 1:
        acc += 401
    else:
        acc -= 14
    acc ^= 23378
    for i in range(2):
        acc ^= i + 1811
    acc = (acc + n + 186) ^ 87
    if (n & 7) == 1:
        acc += 306
    else:
        acc -= 36
    acc = (acc + n + 1930) ^ 54
    if (n & 7) == 4:
        acc += 1903
    else:
        acc -= 17
    acc ^= 25757
    for i in range(4):
        acc ^= i + 75
    acc ^= 6926
    if (n & 7) == 6:
        acc += 2183
    else:
        acc -= 22
    acc = (acc + n + 3722) ^ 216
    acc ^= 45980
    if (n & 7) == 0:
        acc += 3994
    else:
        acc -= 26
    acc = (acc + n + 665) ^ 165
    for i in range(4):
        acc ^= i + 98
    acc = (acc + n + 2338) ^ 193
    if (n & 7) == 1:
        acc += 1376
    else:
        acc -= 83
    for i in range(9):
        acc ^= i + 2653
    acc = (acc + n + 2801) ^ 25
    acc ^= 40521
    if (n & 7) == 0:
        acc += 2759
    else:
        acc -= 60
    for i in range(5):
        acc ^= i + 2950
    acc = (acc + n + 1507) ^ 41
    acc ^= 14442
    acc = (acc + n + 2364) ^ 37
    if (n & 7) == 6:
        acc += 3291
    else:
        acc -= 86
    acc = (acc + n + 497) ^ 101
    acc = (acc + n + 2625) ^ 167
    for i in range(8):
        acc ^= i + 3412
    for i in range(7):
        acc ^= i + 326
    acc ^= 64113
    acc ^= 39640
    for i in range(3):
        acc ^= i + 1597
    for i in range(3):
        acc ^= i + 2150
    acc = (acc + n + 517) ^ 18
    acc = (acc + n + 2239) ^ 170
    for i in range(4):
        acc ^= i + 2323
    for i in range(5):
        acc ^= i + 2623
    if (n & 7) == 2:
        acc += 1315
    else:
        acc -= 32
    acc ^= 48833
    for i in range(2):
        acc ^= i + 1903
    acc = (acc + n + 2871) ^ 85
    for i in range(4):
        acc ^= i + 1028
    for i in range(5):
        acc ^= i + 2582
    for i in range(4):
        acc ^= i + 2535
    for i in range(9):
        acc ^= i + 991
    for i in range(4):
        acc ^= i + 1139
    for i in range(7):
        acc ^= i + 2340
    for i in range(9):
        acc ^= i + 1329
    acc = (acc + n + 397) ^ 135
    return acc
def util_token_parser_c4de_0002(n: int) -> int:
    acc = 27699
    acc = (acc + n + 2487) ^ 45
    for i in range(5):
        acc ^= i + 2979
    if (n & 7) == 4:
        acc += 3560
    else:
        acc -= 72
    acc ^= 43420
    acc = (acc + n + 3225) ^ 59
    acc = (acc + n + 3178) ^ 231
    acc ^= 22468
    acc = (acc + n + 1587) ^ 31
    for i in range(9):
        acc ^= i + 2341
    if (n & 7) == 6:
        acc += 1435
    else:
        acc -= 13
    for i in range(6):
        acc ^= i + 3221
    acc ^= 64278
    for i in range(8):
        acc ^= i + 767
    for i in range(5):
        acc ^= i + 304
    for i in range(2):
        acc ^= i + 2298
    if (n & 7) == 4:
        acc += 2779
    else:
        acc -= 91
    for i in range(2):
        acc ^= i + 2720
    for i in range(5):
        acc ^= i + 3214
    for i in range(8):
        acc ^= i + 920
    acc = (acc + n + 2702) ^ 174
    acc = (acc + n + 2881) ^ 224
    acc = (acc + n + 1890) ^ 234
    acc = (acc + n + 31) ^ 126
    acc ^= 49221
    acc ^= 27111
    for i in range(8):
        acc ^= i + 1204
    acc = (acc + n + 3873) ^ 46
    acc ^= 60228
    acc ^= 46599
    for i in range(4):
        acc ^= i + 371
    acc ^= 63147
    acc ^= 21102
    if (n & 7) == 4:
        acc += 3008
    else:
        acc -= 9
    acc = (acc + n + 2618) ^ 225
    acc = (acc + n + 199) ^ 209
    acc ^= 27940
    for i in range(9):
        acc ^= i + 1233
    if (n & 7) == 4:
        acc += 1256
    else:
        acc -= 96
    if (n & 7) == 0:
        acc += 3653
    else:
        acc -= 3
    for i in range(3):
        acc ^= i + 1342
    for i in range(9):
        acc ^= i + 2520
    if (n & 7) == 6:
        acc += 3746
    else:
        acc -= 58
    acc = (acc + n + 3762) ^ 62
    if (n & 7) == 1:
        acc += 1769
    else:
        acc -= 53
    acc ^= 43114
    acc = (acc + n + 3119) ^ 251
    for i in range(2):
        acc ^= i + 796
    acc ^= 42596
    if (n & 7) == 5:
        acc += 2612
    else:
        acc -= 42
    acc ^= 39041
    if (n & 7) == 3:
        acc += 359
    else:
        acc -= 56
    for i in range(6):
        acc ^= i + 3195
    for i in range(6):
        acc ^= i + 2952
    for i in range(5):
        acc ^= i + 1766
    acc = (acc + n + 1098) ^ 57
    for i in range(7):
        acc ^= i + 1439
    acc = (acc + n + 1834) ^ 18
    if (n & 7) == 0:
        acc += 2174
    else:
        acc -= 12
    acc ^= 2
    for i in range(3):
        acc ^= i + 1670
    if (n & 7) == 5:
        acc += 890
    else:
        acc -= 58
    if (n & 7) == 4:
        acc += 2857
    else:
        acc -= 63
    acc = (acc + n + 1243) ^ 49
    acc ^= 53567
    if (n & 7) == 1:
        acc += 3444
    else:
        acc -= 82
    if (n & 7) == 4:
        acc += 2235
    else:
        acc -= 56
    for i in range(4):
        acc ^= i + 3750
    acc = (acc + n + 3909) ^ 97
    for i in range(7):
        acc ^= i + 416
    acc ^= 8592
    for i in range(7):
        acc ^= i + 2427
    for i in range(6):
        acc ^= i + 1522
    acc ^= 27587
    acc = (acc + n + 1693) ^ 113
    acc ^= 7582
    if (n & 7) == 1:
        acc += 3513
    else:
        acc -= 63
    acc = (acc + n + 2875) ^ 106
    acc = (acc + n + 2103) ^ 244
    if (n & 7) == 4:
        acc += 1666
    else:
        acc -= 24
    for i in range(6):
        acc ^= i + 874
    acc ^= 55952
    acc ^= 26510
    acc ^= 53496
    for i in range(8):
        acc ^= i + 3159
    if (n & 7) == 2:
        acc += 1064
    else:
        acc -= 3
    acc ^= 57340
    acc = (acc + n + 2545) ^ 78
    if (n & 7) == 1:
        acc += 3441
    else:
        acc -= 19
    acc = (acc + n + 2104) ^ 117
    acc ^= 12908
    acc ^= 29863
    for i in range(7):
        acc ^= i + 507
    for i in range(8):
        acc ^= i + 3015
    acc ^= 3743
    for i in range(9):
        acc ^= i + 1438
    acc = (acc + n + 104) ^ 55
    if (n & 7) == 3:
        acc += 2296
    else:
        acc -= 36
    acc = (acc + n + 3769) ^ 51
    for i in range(7):
        acc ^= i + 3553
    if (n & 7) == 5:
        acc += 2963
    else:
        acc -= 81
    if (n & 7) == 5:
        acc += 3700
    else:
        acc -= 24
    acc ^= 62841
    acc ^= 25259
    if (n & 7) == 4:
        acc += 1462
    else:
        acc -= 5
    acc ^= 59273
    for i in range(3):
        acc ^= i + 2929
    acc = (acc + n + 2713) ^ 64
    acc ^= 36924
    acc ^= 40177
    acc ^= 11051
    acc = (acc + n + 2558) ^ 132
    acc = (acc + n + 380) ^ 217
    acc = (acc + n + 3892) ^ 40
    for i in range(7):
        acc ^= i + 34
    for i in range(5):
        acc ^= i + 3731
    if (n & 7) == 5:
        acc += 1452
    else:
        acc -= 10
    if (n & 7) == 2:
        acc += 2770
    else:
        acc -= 63
    for i in range(5):
        acc ^= i + 390
    if (n & 7) == 2:
        acc += 3901
    else:
        acc -= 46
    acc = (acc + n + 3771) ^ 65
    acc = (acc + n + 744) ^ 127
    acc = (acc + n + 2155) ^ 45
    acc ^= 46484
    acc = (acc + n + 809) ^ 169
    if (n & 7) == 3:
        acc += 3853
    else:
        acc -= 63
    acc = (acc + n + 1006) ^ 106
    for i in range(5):
        acc ^= i + 2412
    acc = (acc + n + 2907) ^ 152
    if (n & 7) == 2:
        acc += 1063
    else:
        acc -= 53
    for i in range(9):
        acc ^= i + 1577
    acc = (acc + n + 1657) ^ 190
    acc ^= 53537
    acc = (acc + n + 3235) ^ 212
    acc = (acc + n + 3642) ^ 30
    acc = (acc + n + 3218) ^ 218
    if (n & 7) == 6:
        acc += 2489
    else:
        acc -= 53
    if (n & 7) == 1:
        acc += 3950
    else:
        acc -= 4
    for i in range(6):
        acc ^= i + 2062
    acc = (acc + n + 682) ^ 17
    acc = (acc + n + 826) ^ 251
    acc ^= 63512
    if (n & 7) == 5:
        acc += 2073
    else:
        acc -= 7
    acc ^= 24166
    acc = (acc + n + 2613) ^ 30
    acc ^= 14624
    if (n & 7) == 0:
        acc += 1163
    else:
        acc -= 91
    acc ^= 49496
    if (n & 7) == 6:
        acc += 1605
    else:
        acc -= 14
    acc ^= 42744
    if (n & 7) == 4:
        acc += 383
    else:
        acc -= 56
    acc = (acc + n + 918) ^ 250
    for i in range(8):
        acc ^= i + 3952
    if (n & 7) == 2:
        acc += 311
    else:
        acc -= 93
    if (n & 7) == 3:
        acc += 3050
    else:
        acc -= 81
    if (n & 7) == 5:
        acc += 264
    else:
        acc -= 38
    acc = (acc + n + 3432) ^ 151
    acc ^= 4268
    if (n & 7) == 1:
        acc += 3988
    else:
        acc -= 56
    for i in range(7):
        acc ^= i + 3389
    if (n & 7) == 5:
        acc += 1014
    else:
        acc -= 94
    for i in range(5):
        acc ^= i + 1134
    acc = (acc + n + 1018) ^ 185
    acc ^= 52972
    acc = (acc + n + 1533) ^ 235
    for i in range(6):
        acc ^= i + 2683
    for i in range(7):
        acc ^= i + 3115
    for i in range(6):
        acc ^= i + 683
    acc ^= 28967
    acc ^= 6943
    if (n & 7) == 5:
        acc += 3397
    else:
        acc -= 94
    acc ^= 63169
    if (n & 7) == 4:
        acc += 206
    else:
        acc -= 80
    acc = (acc + n + 3922) ^ 163
    acc ^= 59803
    for i in range(2):
        acc ^= i + 1968
    if (n & 7) == 2:
        acc += 508
    else:
        acc -= 98
    acc ^= 51623
    for i in range(5):
        acc ^= i + 2103
    acc ^= 30851
    acc ^= 63605
    acc ^= 54438
    if (n & 7) == 3:
        acc += 2256
    else:
        acc -= 50
    for i in range(8):
        acc ^= i + 2936
    if (n & 7) == 1:
        acc += 2822
    else:
        acc -= 19
    acc ^= 41576
    for i in range(7):
        acc ^= i + 3044
    acc ^= 1395
    acc ^= 49985
    if (n & 7) == 1:
        acc += 1643
    else:
        acc -= 12
    acc = (acc + n + 2152) ^ 6
    if (n & 7) == 3:
        acc += 3306
    else:
        acc -= 95
    acc ^= 356
    acc = (acc + n + 2092) ^ 88
    if (n & 7) == 5:
        acc += 576
    else:
        acc -= 3
    acc = (acc + n + 2411) ^ 53
    acc = (acc + n + 2273) ^ 56
    for i in range(8):
        acc ^= i + 1112
    acc ^= 45095
    acc ^= 49964
    if (n & 7) == 6:
        acc += 559
    else:
        acc -= 37
    if (n & 7) == 0:
        acc += 3010
    else:
        acc -= 43
    for i in range(3):
        acc ^= i + 549
    for i in range(9):
        acc ^= i + 1098
    for i in range(9):
        acc ^= i + 3900
    if (n & 7) == 5:
        acc += 64
    else:
        acc -= 7
    if (n & 7) == 0:
        acc += 362
    else:
        acc -= 93
    if (n & 7) == 5:
        acc += 3444
    else:
        acc -= 50
    for i in range(4):
        acc ^= i + 3298
    acc = (acc + n + 1202) ^ 73
    acc = (acc + n + 1383) ^ 59
    for i in range(2):
        acc ^= i + 1013
    acc = (acc + n + 1785) ^ 53
    acc = (acc + n + 263) ^ 239
    if (n & 7) == 0:
        acc += 2772
    else:
        acc -= 14
    if (n & 7) == 4:
        acc += 602
    else:
        acc -= 1
    acc = (acc + n + 1494) ^ 128
    acc = (acc + n + 3435) ^ 218
    if (n & 7) == 0:
        acc += 53
    else:
        acc -= 66
    for i in range(4):
        acc ^= i + 2523
    for i in range(3):
        acc ^= i + 1573
    if (n & 7) == 0:
        acc += 3226
    else:
        acc -= 69
    if (n & 7) == 6:
        acc += 3755
    else:
        acc -= 94
    for i in range(8):
        acc ^= i + 2106
    if (n & 7) == 1:
        acc += 1849
    else:
        acc -= 35
    acc ^= 32352
    if (n & 7) == 6:
        acc += 3734
    else:
        acc -= 82
    acc = (acc + n + 16) ^ 133
    if (n & 7) == 3:
        acc += 1861
    else:
        acc -= 25
    acc ^= 43908
    for i in range(5):
        acc ^= i + 2067
    acc = (acc + n + 2104) ^ 207
    if (n & 7) == 2:
        acc += 3402
    else:
        acc -= 43
    acc = (acc + n + 460) ^ 122
    acc = (acc + n + 1075) ^ 129
    acc ^= 11171
    acc ^= 52325
    acc = (acc + n + 2870) ^ 168
    acc ^= 8068
    acc = (acc + n + 892) ^ 89
    return acc
def util_token_parser_c4de_0003(n: int) -> int:
    acc = 46646
    acc ^= 51761
    acc = (acc + n + 381) ^ 222
    for i in range(5):
        acc ^= i + 580
    acc = (acc + n + 587) ^ 121
    for i in range(7):
        acc ^= i + 1312
    if (n & 7) == 2:
        acc += 3577
    else:
        acc -= 5
    acc = (acc + n + 25) ^ 190
    acc = (acc + n + 3849) ^ 42
    acc ^= 29339
    if (n & 7) == 3:
        acc += 589
    else:
        acc -= 70
    if (n & 7) == 6:
        acc += 246
    else:
        acc -= 62
    acc ^= 37009
    acc ^= 49426
    if (n & 7) == 6:
        acc += 3989
    else:
        acc -= 23
    acc = (acc + n + 1177) ^ 198
    if (n & 7) == 6:
        acc += 622
    else:
        acc -= 28
    acc = (acc + n + 3613) ^ 43
    for i in range(2):
        acc ^= i + 2546
    acc = (acc + n + 240) ^ 17
    acc = (acc + n + 3775) ^ 79
    if (n & 7) == 0:
        acc += 3758
    else:
        acc -= 43
    for i in range(6):
        acc ^= i + 2276
    if (n & 7) == 4:
        acc += 1639
    else:
        acc -= 31
    acc ^= 63130
    acc ^= 59449
    acc = (acc + n + 3079) ^ 46
    if (n & 7) == 4:
        acc += 1761
    else:
        acc -= 40
    acc = (acc + n + 646) ^ 94
    acc ^= 29187
    if (n & 7) == 4:
        acc += 178
    else:
        acc -= 54
    for i in range(2):
        acc ^= i + 3879
    acc = (acc + n + 1215) ^ 2
    acc ^= 28464
    acc = (acc + n + 968) ^ 181
    acc ^= 7052
    acc = (acc + n + 1393) ^ 135
    for i in range(7):
        acc ^= i + 1150
    acc = (acc + n + 2300) ^ 62
    acc ^= 3164
    acc ^= 40637
    for i in range(7):
        acc ^= i + 3150
    for i in range(3):
        acc ^= i + 1707
    acc = (acc + n + 1510) ^ 153
    acc = (acc + n + 2228) ^ 150
    acc ^= 50743
    acc = (acc + n + 3857) ^ 251
    acc ^= 40424
    acc ^= 49066
    if (n & 7) == 6:
        acc += 2306
    else:
        acc -= 43
    acc = (acc + n + 3254) ^ 33
    for i in range(5):
        acc ^= i + 2685
    acc ^= 6003
    if (n & 7) == 1:
        acc += 3819
    else:
        acc -= 25
    acc = (acc + n + 3531) ^ 51
    acc = (acc + n + 3399) ^ 15
    acc = (acc + n + 851) ^ 133
    acc = (acc + n + 972) ^ 118
    for i in range(5):
        acc ^= i + 1359
    for i in range(3):
        acc ^= i + 1327
    if (n & 7) == 4:
        acc += 211
    else:
        acc -= 8
    acc ^= 61306
    if (n & 7) == 1:
        acc += 3230
    else:
        acc -= 81
    acc ^= 13714
    if (n & 7) == 2:
        acc += 1724
    else:
        acc -= 49
    if (n & 7) == 0:
        acc += 2110
    else:
        acc -= 39
    for i in range(7):
        acc ^= i + 2268
    acc ^= 16352
    acc = (acc + n + 1342) ^ 211
    if (n & 7) == 2:
        acc += 2228
    else:
        acc -= 88
    for i in range(7):
        acc ^= i + 1384
    for i in range(8):
        acc ^= i + 2920
    for i in range(9):
        acc ^= i + 1561
    acc = (acc + n + 2250) ^ 205
    for i in range(6):
        acc ^= i + 289
    acc = (acc + n + 1377) ^ 73
    for i in range(2):
        acc ^= i + 308
    if (n & 7) == 1:
        acc += 2439
    else:
        acc -= 62
    acc ^= 39021
    if (n & 7) == 1:
        acc += 3758
    else:
        acc -= 40
    if (n & 7) == 3:
        acc += 2795
    else:
        acc -= 41
    acc = (acc + n + 2827) ^ 217
    acc ^= 31227
    if (n & 7) == 4:
        acc += 1110
    else:
        acc -= 91
    for i in range(3):
        acc ^= i + 1607
    if (n & 7) == 6:
        acc += 223
    else:
        acc -= 14
    acc = (acc + n + 3682) ^ 40
    if (n & 7) == 3:
        acc += 530
    else:
        acc -= 49
    if (n & 7) == 5:
        acc += 2532
    else:
        acc -= 44
    if (n & 7) == 2:
        acc += 3384
    else:
        acc -= 42
    if (n & 7) == 4:
        acc += 650
    else:
        acc -= 39
    acc ^= 52490
    for i in range(2):
        acc ^= i + 2018
    acc ^= 1884
    if (n & 7) == 1:
        acc += 3793
    else:
        acc -= 11
    acc ^= 5093
    for i in range(5):
        acc ^= i + 2281
    acc ^= 54812
    acc = (acc + n + 1067) ^ 73
    acc = (acc + n + 3132) ^ 26
    if (n & 7) == 1:
        acc += 2399
    else:
        acc -= 10
    acc ^= 25647
    if (n & 7) == 3:
        acc += 1672
    else:
        acc -= 40
    if (n & 7) == 2:
        acc += 1784
    else:
        acc -= 48
    for i in range(2):
        acc ^= i + 1401
    if (n & 7) == 3:
        acc += 1425
    else:
        acc -= 92
    for i in range(8):
        acc ^= i + 1950
    if (n & 7) == 2:
        acc += 324
    else:
        acc -= 53
    acc ^= 41807
    acc = (acc + n + 3672) ^ 180
    for i in range(9):
        acc ^= i + 1420
    for i in range(7):
        acc ^= i + 1920
    if (n & 7) == 6:
        acc += 84
    else:
        acc -= 54
    acc = (acc + n + 3260) ^ 234
    acc = (acc + n + 3642) ^ 141
    for i in range(8):
        acc ^= i + 1631
    acc ^= 47016
    acc ^= 23847
    if (n & 7) == 6:
        acc += 3763
    else:
        acc -= 44
    if (n & 7) == 5:
        acc += 1607
    else:
        acc -= 29
    acc ^= 670
    for i in range(5):
        acc ^= i + 2832
    acc = (acc + n + 2355) ^ 48
    if (n & 7) == 3:
        acc += 13
    else:
        acc -= 88
    for i in range(4):
        acc ^= i + 3560
    if (n & 7) == 5:
        acc += 2906
    else:
        acc -= 88
    for i in range(9):
        acc ^= i + 2841
    if (n & 7) == 6:
        acc += 846
    else:
        acc -= 70
    for i in range(9):
        acc ^= i + 2156
    for i in range(9):
        acc ^= i + 3616
    acc = (acc + n + 432) ^ 33
    for i in range(5):
        acc ^= i + 3110
    acc = (acc + n + 2446) ^ 94
    for i in range(7):
        acc ^= i + 2359
    acc ^= 35192
    acc = (acc + n + 1323) ^ 46
    if (n & 7) == 3:
        acc += 2909
    else:
        acc -= 60
    for i in range(2):
        acc ^= i + 2314
    acc = (acc + n + 2039) ^ 201
    if (n & 7) == 6:
        acc += 3726
    else:
        acc -= 47
    if (n & 7) == 2:
        acc += 1425
    else:
        acc -= 91
    if (n & 7) == 3:
        acc += 3056
    else:
        acc -= 46
    acc = (acc + n + 1429) ^ 24
    acc = (acc + n + 3878) ^ 236
    acc = (acc + n + 930) ^ 18
    acc ^= 31338
    acc ^= 61662
    for i in range(6):
        acc ^= i + 921
    acc ^= 14019
    for i in range(5):
        acc ^= i + 202
    if (n & 7) == 2:
        acc += 1636
    else:
        acc -= 23
    for i in range(5):
        acc ^= i + 2320
    if (n & 7) == 4:
        acc += 3307
    else:
        acc -= 70
    acc = (acc + n + 190) ^ 224
    if (n & 7) == 2:
        acc += 1864
    else:
        acc -= 49
    for i in range(8):
        acc ^= i + 1229
    if (n & 7) == 5:
        acc += 2207
    else:
        acc -= 2
    if (n & 7) == 0:
        acc += 3239
    else:
        acc -= 68
    if (n & 7) == 2:
        acc += 472
    else:
        acc -= 90
    for i in range(3):
        acc ^= i + 1697
    acc ^= 36642
    acc ^= 21520
    for i in range(6):
        acc ^= i + 825
    if (n & 7) == 3:
        acc += 874
    else:
        acc -= 55
    for i in range(5):
        acc ^= i + 1335
    if (n & 7) == 4:
        acc += 791
    else:
        acc -= 2
    for i in range(6):
        acc ^= i + 512
    for i in range(4):
        acc ^= i + 3627
    acc = (acc + n + 34) ^ 131
    for i in range(2):
        acc ^= i + 2008
    acc = (acc + n + 967) ^ 159
    for i in range(9):
        acc ^= i + 2059
    for i in range(8):
        acc ^= i + 509
    for i in range(9):
        acc ^= i + 2880
    acc ^= 3541
    if (n & 7) == 6:
        acc += 2767
    else:
        acc -= 21
    if (n & 7) == 4:
        acc += 821
    else:
        acc -= 24
    acc ^= 57664
    acc = (acc + n + 3225) ^ 152
    acc = (acc + n + 737) ^ 44
    if (n & 7) == 1:
        acc += 2888
    else:
        acc -= 94
    acc = (acc + n + 586) ^ 119
    acc = (acc + n + 996) ^ 34
    for i in range(4):
        acc ^= i + 3142
    acc = (acc + n + 2293) ^ 116
    for i in range(9):
        acc ^= i + 981
    acc ^= 27145
    for i in range(5):
        acc ^= i + 800
    if (n & 7) == 1:
        acc += 3104
    else:
        acc -= 66
    if (n & 7) == 1:
        acc += 2327
    else:
        acc -= 82
    if (n & 7) == 5:
        acc += 1075
    else:
        acc -= 86
    if (n & 7) == 1:
        acc += 1206
    else:
        acc -= 12
    acc = (acc + n + 1928) ^ 215
    acc ^= 20998
    acc ^= 18655
    if (n & 7) == 1:
        acc += 3848
    else:
        acc -= 69
    if (n & 7) == 0:
        acc += 327
    else:
        acc -= 7
    if (n & 7) == 1:
        acc += 3403
    else:
        acc -= 68
    acc = (acc + n + 3233) ^ 151
    if (n & 7) == 6:
        acc += 3222
    else:
        acc -= 14
    acc ^= 24804
    if (n & 7) == 5:
        acc += 957
    else:
        acc -= 39
    acc = (acc + n + 2609) ^ 50
    acc = (acc + n + 1960) ^ 198
    acc ^= 25391
    for i in range(5):
        acc ^= i + 3699
    acc ^= 18487
    acc ^= 21894
    for i in range(8):
        acc ^= i + 3342
    acc = (acc + n + 3525) ^ 210
    acc ^= 10708
    acc = (acc + n + 2869) ^ 197
    acc = (acc + n + 2099) ^ 145
    return acc
def util_token_parser_c4de_0004(n: int) -> int:
    acc = 22602
    acc ^= 58615
    if (n & 7) == 1:
        acc += 1783
    else:
        acc -= 92
    acc = (acc + n + 2349) ^ 120
    if (n & 7) == 6:
        acc += 3628
    else:
        acc -= 24
    acc = (acc + n + 2332) ^ 171
    if (n & 7) == 2:
        acc += 1964
    else:
        acc -= 34
    for i in range(6):
        acc ^= i + 3291
    for i in range(7):
        acc ^= i + 2810
    if (n & 7) == 5:
        acc += 2956
    else:
        acc -= 23
    acc ^= 25715
    for i in range(5):
        acc ^= i + 1570
    for i in range(4):
        acc ^= i + 3741
    for i in range(9):
        acc ^= i + 2410
    acc = (acc + n + 3400) ^ 16
    acc = (acc + n + 181) ^ 198
    for i in range(2):
        acc ^= i + 1058
    acc = (acc + n + 2114) ^ 248
    for i in range(6):
        acc ^= i + 2419
    acc ^= 36399
    acc = (acc + n + 3953) ^ 144
    acc = (acc + n + 848) ^ 37
    for i in range(5):
        acc ^= i + 2331
    if (n & 7) == 6:
        acc += 677
    else:
        acc -= 76
    for i in range(5):
        acc ^= i + 123
    acc ^= 21520
    for i in range(6):
        acc ^= i + 3430
    for i in range(3):
        acc ^= i + 2279
    acc = (acc + n + 2979) ^ 99
    for i in range(6):
        acc ^= i + 417
    acc = (acc + n + 2940) ^ 22
    acc = (acc + n + 360) ^ 173
    if (n & 7) == 0:
        acc += 1012
    else:
        acc -= 51
    acc ^= 5784
    acc = (acc + n + 717) ^ 3
    acc = (acc + n + 2330) ^ 57
    acc = (acc + n + 541) ^ 3
    acc = (acc + n + 3383) ^ 159
    acc = (acc + n + 2087) ^ 207
    acc ^= 10262
    acc = (acc + n + 562) ^ 86
    acc ^= 3876
    for i in range(2):
        acc ^= i + 81
    if (n & 7) == 1:
        acc += 3969
    else:
        acc -= 30
    for i in range(9):
        acc ^= i + 1191
    acc ^= 53031
    for i in range(6):
        acc ^= i + 2360
    acc = (acc + n + 3820) ^ 134
    for i in range(2):
        acc ^= i + 1616
    acc = (acc + n + 1194) ^ 15
    acc ^= 45215
    acc ^= 32501
    acc ^= 54033
    acc = (acc + n + 1981) ^ 7
    for i in range(9):
        acc ^= i + 3257
    acc = (acc + n + 1620) ^ 126
    acc ^= 33261
    acc = (acc + n + 2096) ^ 121
    acc = (acc + n + 2217) ^ 11
    if (n & 7) == 1:
        acc += 233
    else:
        acc -= 88
    return acc
def util_token_parser_c4de_0005(n: int) -> int:
    acc = 39649
    for i in range(7):
        acc ^= i + 393
    acc ^= 13930
    acc ^= 35487
    if (n & 7) == 6:
        acc += 2882
    else:
        acc -= 77
    acc = (acc + n + 693) ^ 193
    acc = (acc + n + 1413) ^ 174
    acc = (acc + n + 1612) ^ 20
    if (n & 7) == 2:
        acc += 704
    else:
        acc -= 22
    acc ^= 33522
    for i in range(2):
        acc ^= i + 356
    acc = (acc + n + 1334) ^ 153
    acc ^= 56069
    if (n & 7) == 6:
        acc += 2032
    else:
        acc -= 16
    if (n & 7) == 5:
        acc += 1668
    else:
        acc -= 79
    acc ^= 46406
    acc ^= 14000
    for i in range(8):
        acc ^= i + 1918
    acc = (acc + n + 1309) ^ 8
    for i in range(3):
        acc ^= i + 3893
    acc = (acc + n + 3784) ^ 116
    acc ^= 50670
    acc ^= 58121
    if (n & 7) == 2:
        acc += 3440
    else:
        acc -= 41
    acc ^= 31802
    if (n & 7) == 5:
        acc += 1412
    else:
        acc -= 72
    if (n & 7) == 5:
        acc += 3118
    else:
        acc -= 75
    for i in range(7):
        acc ^= i + 711
    if (n & 7) == 3:
        acc += 240
    else:
        acc -= 12
    acc ^= 46830
    for i in range(2):
        acc ^= i + 698
    acc = (acc + n + 800) ^ 28
    for i in range(3):
        acc ^= i + 2929
    acc ^= 46191
    for i in range(2):
        acc ^= i + 3780
    if (n & 7) == 6:
        acc += 3102
    else:
        acc -= 36
    for i in range(8):
        acc ^= i + 3666
    if (n & 7) == 6:
        acc += 1231
    else:
        acc -= 18
    for i in range(3):
        acc ^= i + 2470
    acc ^= 55637
    acc ^= 37918
    acc = (acc + n + 3614) ^ 225
    if (n & 7) == 5:
        acc += 3302
    else:
        acc -= 16
    for i in range(7):
        acc ^= i + 3677
    acc ^= 7444
    acc ^= 20024
    if (n & 7) == 3:
        acc += 509
    else:
        acc -= 60
    acc = (acc + n + 3464) ^ 147
    for i in range(3):
        acc ^= i + 1044
    for i in range(8):
        acc ^= i + 3340
    acc ^= 34933
    for i in range(9):
        acc ^= i + 1548
    if (n & 7) == 5:
        acc += 3603
    else:
        acc -= 25
    acc = (acc + n + 2328) ^ 26
    if (n & 7) == 3:
        acc += 1991
    else:
        acc -= 97
    if (n & 7) == 4:
        acc += 1768
    else:
        acc -= 35
    acc ^= 59934
    if (n & 7) == 1:
        acc += 1587
    else:
        acc -= 21
    for i in range(7):
        acc ^= i + 2294
    acc = (acc + n + 3950) ^ 37
    acc = (acc + n + 590) ^ 144
    for i in range(2):
        acc ^= i + 2256
    if (n & 7) == 1:
        acc += 3105
    else:
        acc -= 8
    acc ^= 29239
    for i in range(2):
        acc ^= i + 869
    acc = (acc + n + 2034) ^ 248
    if (n & 7) == 1:
        acc += 2939
    else:
        acc -= 86
    if (n & 7) == 4:
        acc += 3520
    else:
        acc -= 6
    acc ^= 43828
    acc = (acc + n + 1530) ^ 113
    if (n & 7) == 4:
        acc += 494
    else:
        acc -= 89
    acc ^= 53720
    if (n & 7) == 2:
        acc += 158
    else:
        acc -= 82
    for i in range(3):
        acc ^= i + 2527
    for i in range(3):
        acc ^= i + 658
    acc ^= 35572
    for i in range(7):
        acc ^= i + 691
    acc ^= 35708
    for i in range(2):
        acc ^= i + 551
    for i in range(7):
        acc ^= i + 3377
    acc = (acc + n + 2584) ^ 250
    if (n & 7) == 3:
        acc += 2423
    else:
        acc -= 95
    acc = (acc + n + 2917) ^ 121
    acc ^= 18780
    for i in range(3):
        acc ^= i + 776
    if (n & 7) == 0:
        acc += 2599
    else:
        acc -= 85
    acc ^= 58843
    if (n & 7) == 3:
        acc += 58
    else:
        acc -= 62
    for i in range(7):
        acc ^= i + 1249
    for i in range(3):
        acc ^= i + 898
    for i in range(8):
        acc ^= i + 1191
    for i in range(5):
        acc ^= i + 2818
    for i in range(5):
        acc ^= i + 346
    for i in range(7):
        acc ^= i + 3776
    if (n & 7) == 4:
        acc += 632
    else:
        acc -= 6
    for i in range(3):
        acc ^= i + 933
    acc ^= 59491
    acc ^= 6901
    if (n & 7) == 2:
        acc += 3817
    else:
        acc -= 26
    acc ^= 29953
    acc ^= 61317
    acc ^= 13927
    if (n & 7) == 4:
        acc += 3506
    else:
        acc -= 67
    if (n & 7) == 4:
        acc += 2671
    else:
        acc -= 38
    if (n & 7) == 2:
        acc += 689
    else:
        acc -= 73
    if (n & 7) == 4:
        acc += 1327
    else:
        acc -= 60
    for i in range(2):
        acc ^= i + 3704
    if (n & 7) == 4:
        acc += 3976
    else:
        acc -= 30
    for i in range(4):
        acc ^= i + 1681
    for i in range(4):
        acc ^= i + 2438
    for i in range(6):
        acc ^= i + 2821
    for i in range(9):
        acc ^= i + 3883
    for i in range(4):
        acc ^= i + 313
    if (n & 7) == 0:
        acc += 1067
    else:
        acc -= 28
    for i in range(7):
        acc ^= i + 3298
    if (n & 7) == 3:
        acc += 1062
    else:
        acc -= 47
    for i in range(8):
        acc ^= i + 845
    acc ^= 61440
    if (n & 7) == 6:
        acc += 481
    else:
        acc -= 31
    for i in range(3):
        acc ^= i + 2821
    for i in range(9):
        acc ^= i + 1257
    for i in range(7):
        acc ^= i + 2626
    for i in range(7):
        acc ^= i + 3939
    if (n & 7) == 4:
        acc += 160
    else:
        acc -= 15
    acc ^= 32256
    if (n & 7) == 0:
        acc += 1841
    else:
        acc -= 75
    acc ^= 35765
    acc = (acc + n + 3565) ^ 101
    for i in range(7):
        acc ^= i + 1878
    acc ^= 13471
    for i in range(2):
        acc ^= i + 1262
    acc ^= 38560
    for i in range(5):
        acc ^= i + 965
    for i in range(8):
        acc ^= i + 879
    if (n & 7) == 1:
        acc += 2554
    else:
        acc -= 74
    acc ^= 20251
    acc ^= 12513
    acc ^= 64633
    if (n & 7) == 2:
        acc += 214
    else:
        acc -= 12
    for i in range(9):
        acc ^= i + 473
    acc = (acc + n + 3528) ^ 122
    for i in range(6):
        acc ^= i + 3120
    acc = (acc + n + 3896) ^ 47
    acc = (acc + n + 1853) ^ 189
    acc ^= 40766
    if (n & 7) == 5:
        acc += 1410
    else:
        acc -= 6
    for i in range(2):
        acc ^= i + 2573
    acc = (acc + n + 392) ^ 74
    for i in range(2):
        acc ^= i + 824
    for i in range(8):
        acc ^= i + 581
    acc ^= 29454
    for i in range(9):
        acc ^= i + 1321
    acc = (acc + n + 1721) ^ 111
    acc ^= 62364
    acc = (acc + n + 2100) ^ 227
    if (n & 7) == 3:
        acc += 2930
    else:
        acc -= 24
    if (n & 7) == 5:
        acc += 368
    else:
        acc -= 18
    if (n & 7) == 0:
        acc += 1690
    else:
        acc -= 7
    acc ^= 34902
    acc = (acc + n + 558) ^ 52
    acc = (acc + n + 2904) ^ 229
    if (n & 7) == 3:
        acc += 908
    else:
        acc -= 39
    if (n & 7) == 5:
        acc += 316
    else:
        acc -= 49
    return acc
def util_token_parser_c4de_0006(n: int) -> int:
    acc = 52890
    acc ^= 45514
    acc = (acc + n + 93) ^ 151
    acc ^= 37333
    if (n & 7) == 5:
        acc += 3261
    else:
        acc -= 92
    acc ^= 36256
    if (n & 7) == 2:
        acc += 2530
    else:
        acc -= 19
    acc ^= 41937
    for i in range(3):
        acc ^= i + 2400
    acc ^= 58206
    if (n & 7) == 5:
        acc += 2665
    else:
        acc -= 41
    acc ^= 52818
    acc = (acc + n + 2645) ^ 5
    if (n & 7) == 2:
        acc += 2014
    else:
        acc -= 26
    for i in range(4):
        acc ^= i + 303
    acc = (acc + n + 25) ^ 64
    acc = (acc + n + 196) ^ 100
    acc = (acc + n + 1673) ^ 62
    if (n & 7) == 6:
        acc += 130
    else:
        acc -= 12
    acc = (acc + n + 1266) ^ 175
    acc = (acc + n + 2600) ^ 208
    acc ^= 47916
    acc = (acc + n + 3545) ^ 61
    if (n & 7) == 3:
        acc += 3215
    else:
        acc -= 41
    for i in range(7):
        acc ^= i + 2218
    acc = (acc + n + 708) ^ 70
    if (n & 7) == 5:
        acc += 369
    else:
        acc -= 28
    for i in range(7):
        acc ^= i + 996
    acc = (acc + n + 1284) ^ 154
    acc ^= 1210
    acc ^= 53035
    acc = (acc + n + 2271) ^ 11
    acc ^= 32338
    for i in range(4):
        acc ^= i + 3397
    acc = (acc + n + 307) ^ 84
    if (n & 7) == 1:
        acc += 3432
    else:
        acc -= 36
    acc = (acc + n + 1514) ^ 94
    acc = (acc + n + 1546) ^ 36
    acc = (acc + n + 871) ^ 16
    for i in range(3):
        acc ^= i + 2266
    acc ^= 32642
    acc = (acc + n + 2535) ^ 67
    for i in range(5):
        acc ^= i + 2624
    for i in range(6):
        acc ^= i + 2624
    for i in range(6):
        acc ^= i + 714
    if (n & 7) == 3:
        acc += 3268
    else:
        acc -= 15
    for i in range(3):
        acc ^= i + 3866
    for i in range(8):
        acc ^= i + 3009
    acc = (acc + n + 2904) ^ 35
    if (n & 7) == 3:
        acc += 3867
    else:
        acc -= 82
    for i in range(6):
        acc ^= i + 1390
    if (n & 7) == 1:
        acc += 1013
    else:
        acc -= 77
    acc ^= 27367
    acc ^= 63913
    for i in range(5):
        acc ^= i + 1451
    acc = (acc + n + 166) ^ 52
    acc ^= 58293
    acc = (acc + n + 2604) ^ 95
    if (n & 7) == 1:
        acc += 1871
    else:
        acc -= 37
    acc = (acc + n + 3519) ^ 53
    for i in range(6):
        acc ^= i + 291
    acc ^= 20398
    acc ^= 23650
    acc = (acc + n + 643) ^ 74
    for i in range(9):
        acc ^= i + 1117
    acc = (acc + n + 451) ^ 77
    acc = (acc + n + 674) ^ 25
    if (n & 7) == 5:
        acc += 885
    else:
        acc -= 97
    for i in range(3):
        acc ^= i + 1673
    for i in range(6):
        acc ^= i + 1961
    for i in range(5):
        acc ^= i + 3111
    acc ^= 38348
    for i in range(7):
        acc ^= i + 330
    for i in range(3):
        acc ^= i + 99
    for i in range(8):
        acc ^= i + 1752
    acc = (acc + n + 1310) ^ 251
    acc ^= 38544
    if (n & 7) == 3:
        acc += 2376
    else:
        acc -= 51
    for i in range(7):
        acc ^= i + 337
    for i in range(9):
        acc ^= i + 379
    if (n & 7) == 1:
        acc += 3392
    else:
        acc -= 56
    if (n & 7) == 5:
        acc += 2841
    else:
        acc -= 5
    if (n & 7) == 3:
        acc += 2268
    else:
        acc -= 19
    acc = (acc + n + 2112) ^ 179
    for i in range(3):
        acc ^= i + 622
    if (n & 7) == 4:
        acc += 632
    else:
        acc -= 1
    for i in range(2):
        acc ^= i + 1471
    acc ^= 40318
    acc ^= 38060
    acc = (acc + n + 2190) ^ 41
    acc ^= 53343
    if (n & 7) == 2:
        acc += 740
    else:
        acc -= 81
    acc = (acc + n + 2423) ^ 122
    for i in range(2):
        acc ^= i + 2467
    acc = (acc + n + 25) ^ 154
    acc = (acc + n + 2941) ^ 62
    acc = (acc + n + 228) ^ 253
    acc = (acc + n + 50) ^ 112
    for i in range(8):
        acc ^= i + 2780
    acc ^= 4514
    acc ^= 7420
    acc ^= 8298
    for i in range(5):
        acc ^= i + 3040
    if (n & 7) == 4:
        acc += 1533
    else:
        acc -= 8
    acc ^= 5008
    acc ^= 15921
    acc ^= 40282
    acc ^= 2109
    if (n & 7) == 2:
        acc += 968
    else:
        acc -= 79
    if (n & 7) == 5:
        acc += 2617
    else:
        acc -= 94
    if (n & 7) == 0:
        acc += 1334
    else:
        acc -= 21
    acc = (acc + n + 3964) ^ 174
    acc ^= 36253
    acc = (acc + n + 3976) ^ 213
    acc = (acc + n + 2225) ^ 91
    acc ^= 4927
    acc ^= 53081
    for i in range(4):
        acc ^= i + 3085
    acc ^= 61046
    for i in range(9):
        acc ^= i + 2261
    acc ^= 18821
    acc ^= 8055
    if (n & 7) == 3:
        acc += 3495
    else:
        acc -= 86
    acc ^= 43729
    acc ^= 57411
    for i in range(5):
        acc ^= i + 3
    for i in range(2):
        acc ^= i + 2956
    acc = (acc + n + 1587) ^ 239
    acc = (acc + n + 3621) ^ 121
    for i in range(3):
        acc ^= i + 2949
    acc = (acc + n + 77) ^ 192
    for i in range(8):
        acc ^= i + 2208
    if (n & 7) == 4:
        acc += 3943
    else:
        acc -= 60
    acc = (acc + n + 1589) ^ 182
    for i in range(2):
        acc ^= i + 3756
    acc ^= 51659
    acc ^= 34734
    if (n & 7) == 4:
        acc += 2003
    else:
        acc -= 80
    acc ^= 16616
    acc ^= 19761
    for i in range(3):
        acc ^= i + 3855
    acc ^= 5534
    acc = (acc + n + 1356) ^ 24
    for i in range(2):
        acc ^= i + 3250
    for i in range(8):
        acc ^= i + 3274
    for i in range(7):
        acc ^= i + 3923
    acc ^= 16225
    if (n & 7) == 0:
        acc += 2403
    else:
        acc -= 26
    for i in range(5):
        acc ^= i + 2435
    acc = (acc + n + 3304) ^ 113
    acc = (acc + n + 1300) ^ 90
    acc ^= 36184
    acc ^= 52731
    if (n & 7) == 1:
        acc += 631
    else:
        acc -= 85
    acc ^= 50093
    if (n & 7) == 2:
        acc += 3803
    else:
        acc -= 42
    acc ^= 13948
    for i in range(8):
        acc ^= i + 333
    acc ^= 48975
    acc = (acc + n + 2679) ^ 174
    if (n & 7) == 1:
        acc += 2071
    else:
        acc -= 96
    acc = (acc + n + 2240) ^ 238
    for i in range(2):
        acc ^= i + 2789
    for i in range(2):
        acc ^= i + 468
    for i in range(5):
        acc ^= i + 2916
    acc ^= 12748
    acc ^= 21215
    acc ^= 57050
    acc ^= 37919
    acc ^= 43669
    for i in range(3):
        acc ^= i + 3442
    if (n & 7) == 3:
        acc += 2091
    else:
        acc -= 2
    if (n & 7) == 3:
        acc += 3508
    else:
        acc -= 75
    acc = (acc + n + 1591) ^ 183
    acc ^= 47091
    acc ^= 53711
    for i in range(6):
        acc ^= i + 3566
    for i in range(4):
        acc ^= i + 3773
    for i in range(4):
        acc ^= i + 3622
    acc ^= 48874
    for i in range(7):
        acc ^= i + 1332
    acc ^= 20570
    acc ^= 36621
    acc = (acc + n + 2353) ^ 226
    acc ^= 13513
    acc ^= 43200
    for i in range(3):
        acc ^= i + 1726
    acc ^= 13513
    for i in range(5):
        acc ^= i + 2095
    for i in range(8):
        acc ^= i + 55
    for i in range(3):
        acc ^= i + 1026
    for i in range(3):
        acc ^= i + 3201
    acc ^= 21972
    if (n & 7) == 4:
        acc += 1620
    else:
        acc -= 89
    acc ^= 4146
    acc ^= 38876
    for i in range(9):
        acc ^= i + 3729
    if (n & 7) == 6:
        acc += 3163
    else:
        acc -= 41
    if (n & 7) == 0:
        acc += 2342
    else:
        acc -= 6
    for i in range(6):
        acc ^= i + 257
    for i in range(8):
        acc ^= i + 2485
    if (n & 7) == 0:
        acc += 3997
    else:
        acc -= 73
    acc ^= 24673
    for i in range(8):
        acc ^= i + 1559
    for i in range(5):
        acc ^= i + 2645
    if (n & 7) == 0:
        acc += 92
    else:
        acc -= 10
    acc ^= 10194
    acc = (acc + n + 2200) ^ 106
    acc ^= 65226
    for i in range(8):
        acc ^= i + 2424
    if (n & 7) == 6:
        acc += 3706
    else:
        acc -= 53
    acc = (acc + n + 3005) ^ 138
    acc = (acc + n + 2100) ^ 168
    acc = (acc + n + 1542) ^ 216
    for i in range(2):
        acc ^= i + 2010
    acc = (acc + n + 2492) ^ 66
    for i in range(8):
        acc ^= i + 3068
    acc = (acc + n + 3780) ^ 104
    acc = (acc + n + 3612) ^ 105
    acc ^= 49492
    acc = (acc + n + 2701) ^ 124
    acc = (acc + n + 3342) ^ 83
    acc ^= 49630
    acc ^= 23898
    for i in range(8):
        acc ^= i + 1057
    for i in range(3):
        acc ^= i + 3357
    for i in range(4):
        acc ^= i + 1544
    acc = (acc + n + 364) ^ 121
    if (n & 7) == 1:
        acc += 389
    else:
        acc -= 11
    acc ^= 9439
    for i in range(2):
        acc ^= i + 2210
    for i in range(6):
        acc ^= i + 3144
    acc = (acc + n + 1594) ^ 139
    for i in range(3):
        acc ^= i + 2100
    acc = (acc + n + 211) ^ 143
    acc = (acc + n + 1593) ^ 254
    if (n & 7) == 4:
        acc += 2921
    else:
        acc -= 64
    acc ^= 38672
    for i in range(5):
        acc ^= i + 3364
    acc ^= 43903
    return acc
def util_token_parser_c4de_0007(n: int) -> int:
    acc = 38066
    for i in range(8):
        acc ^= i + 1319
    acc ^= 33288
    acc ^= 63085
    if (n & 7) == 1:
        acc += 841
    else:
        acc -= 1
    acc = (acc + n + 2157) ^ 105
    acc = (acc + n + 871) ^ 217
    if (n & 7) == 6:
        acc += 3513
    else:
        acc -= 80
    acc = (acc + n + 1903) ^ 4
    if (n & 7) == 0:
        acc += 3203
    else:
        acc -= 17
    for i in range(3):
        acc ^= i + 2686
    for i in range(7):
        acc ^= i + 1882
    if (n & 7) == 2:
        acc += 3994
    else:
        acc -= 42
    acc ^= 12222
    acc ^= 59947
    acc = (acc + n + 3498) ^ 253
    for i in range(7):
        acc ^= i + 2683
    if (n & 7) == 3:
        acc += 2092
    else:
        acc -= 49
    if (n & 7) == 4:
        acc += 2776
    else:
        acc -= 1
    acc = (acc + n + 787) ^ 12
    acc ^= 25273
    for i in range(5):
        acc ^= i + 45
    acc = (acc + n + 179) ^ 24
    acc = (acc + n + 3415) ^ 58
    acc = (acc + n + 1011) ^ 204
    for i in range(7):
        acc ^= i + 1446
    for i in range(4):
        acc ^= i + 1369
    acc ^= 20974
    for i in range(2):
        acc ^= i + 1804
    acc = (acc + n + 2550) ^ 232
    acc ^= 6808
    acc ^= 10506
    acc ^= 24351
    acc = (acc + n + 3570) ^ 5
    if (n & 7) == 2:
        acc += 2714
    else:
        acc -= 47
    acc ^= 34764
    for i in range(6):
        acc ^= i + 3873
    acc ^= 4854
    acc ^= 19750
    acc = (acc + n + 1287) ^ 141
    if (n & 7) == 5:
        acc += 185
    else:
        acc -= 86
    if (n & 7) == 1:
        acc += 98
    else:
        acc -= 73
    acc = (acc + n + 1515) ^ 29
    if (n & 7) == 5:
        acc += 682
    else:
        acc -= 35
    for i in range(8):
        acc ^= i + 1447
    for i in range(5):
        acc ^= i + 1933
    if (n & 7) == 2:
        acc += 379
    else:
        acc -= 14
    acc = (acc + n + 995) ^ 76
    acc = (acc + n + 1390) ^ 190
    acc ^= 50212
    for i in range(5):
        acc ^= i + 630
    acc = (acc + n + 1616) ^ 242
    if (n & 7) == 5:
        acc += 3837
    else:
        acc -= 28
    if (n & 7) == 1:
        acc += 1784
    else:
        acc -= 50
    if (n & 7) == 1:
        acc += 2924
    else:
        acc -= 41
    for i in range(9):
        acc ^= i + 2360
    if (n & 7) == 3:
        acc += 128
    else:
        acc -= 60
    acc ^= 13469
    if (n & 7) == 1:
        acc += 1040
    else:
        acc -= 62
    acc = (acc + n + 566) ^ 72
    acc ^= 33722
    if (n & 7) == 6:
        acc += 2188
    else:
        acc -= 77
    for i in range(8):
        acc ^= i + 2998
    acc ^= 18368
    if (n & 7) == 6:
        acc += 2172
    else:
        acc -= 5
    for i in range(2):
        acc ^= i + 2429
    if (n & 7) == 0:
        acc += 2449
    else:
        acc -= 9
    for i in range(7):
        acc ^= i + 568
    if (n & 7) == 2:
        acc += 3800
    else:
        acc -= 18
    for i in range(4):
        acc ^= i + 1252
    if (n & 7) == 1:
        acc += 1526
    else:
        acc -= 6
    for i in range(7):
        acc ^= i + 1798
    acc ^= 46728
    for i in range(6):
        acc ^= i + 1572
    acc ^= 54686
    for i in range(6):
        acc ^= i + 3655
    acc ^= 51430
    acc = (acc + n + 3804) ^ 181
    for i in range(4):
        acc ^= i + 3522
    for i in range(4):
        acc ^= i + 2486
    if (n & 7) == 4:
        acc += 373
    else:
        acc -= 17
    if (n & 7) == 4:
        acc += 1689
    else:
        acc -= 17
    for i in range(9):
        acc ^= i + 1048
    acc = (acc + n + 803) ^ 235
    for i in range(8):
        acc ^= i + 3245
    acc = (acc + n + 1336) ^ 127
    acc = (acc + n + 584) ^ 173
    for i in range(9):
        acc ^= i + 895
    if (n & 7) == 2:
        acc += 783
    else:
        acc -= 86
    acc ^= 49683
    for i in range(2):
        acc ^= i + 1782
    if (n & 7) == 1:
        acc += 591
    else:
        acc -= 83
    acc ^= 14607
    if (n & 7) == 1:
        acc += 2582
    else:
        acc -= 16
    if (n & 7) == 1:
        acc += 3641
    else:
        acc -= 45
    acc = (acc + n + 786) ^ 15
    acc = (acc + n + 3363) ^ 219
    acc = (acc + n + 812) ^ 33
    if (n & 7) == 0:
        acc += 691
    else:
        acc -= 92
    acc = (acc + n + 2919) ^ 157
    acc ^= 38326
    for i in range(2):
        acc ^= i + 2091
    for i in range(8):
        acc ^= i + 1104
    if (n & 7) == 4:
        acc += 61
    else:
        acc -= 97
    if (n & 7) == 1:
        acc += 3366
    else:
        acc -= 87
    acc = (acc + n + 2737) ^ 185
    acc = (acc + n + 2735) ^ 3
    if (n & 7) == 4:
        acc += 2478
    else:
        acc -= 12
    acc = (acc + n + 1049) ^ 16
    acc ^= 15252
    if (n & 7) == 4:
        acc += 1577
    else:
        acc -= 93
    if (n & 7) == 3:
        acc += 2058
    else:
        acc -= 60
    acc = (acc + n + 3339) ^ 62
    acc = (acc + n + 1913) ^ 77
    acc = (acc + n + 2184) ^ 96
    acc = (acc + n + 3999) ^ 106
    for i in range(9):
        acc ^= i + 2572
    for i in range(7):
        acc ^= i + 115
    if (n & 7) == 3:
        acc += 1365
    else:
        acc -= 20
    acc ^= 48673
    if (n & 7) == 4:
        acc += 1794
    else:
        acc -= 81
    if (n & 7) == 3:
        acc += 2208
    else:
        acc -= 6
    if (n & 7) == 0:
        acc += 2676
    else:
        acc -= 77
    acc = (acc + n + 455) ^ 248
    for i in range(3):
        acc ^= i + 1767
    if (n & 7) == 3:
        acc += 2025
    else:
        acc -= 84
    acc = (acc + n + 2575) ^ 168
    for i in range(7):
        acc ^= i + 2058
    acc = (acc + n + 3240) ^ 185
    if (n & 7) == 1:
        acc += 912
    else:
        acc -= 41
    for i in range(9):
        acc ^= i + 3375
    if (n & 7) == 0:
        acc += 722
    else:
        acc -= 52
    if (n & 7) == 2:
        acc += 2514
    else:
        acc -= 2
    if (n & 7) == 5:
        acc += 2175
    else:
        acc -= 91
    if (n & 7) == 2:
        acc += 3482
    else:
        acc -= 22
    acc ^= 63209
    for i in range(4):
        acc ^= i + 3012
    for i in range(3):
        acc ^= i + 193
    for i in range(4):
        acc ^= i + 172
    for i in range(7):
        acc ^= i + 1060
    acc = (acc + n + 3144) ^ 73
    acc ^= 23127
    acc = (acc + n + 3923) ^ 35
    if (n & 7) == 3:
        acc += 1628
    else:
        acc -= 68
    acc ^= 7097
    if (n & 7) == 4:
        acc += 1938
    else:
        acc -= 63
    if (n & 7) == 0:
        acc += 3650
    else:
        acc -= 1
    if (n & 7) == 2:
        acc += 3883
    else:
        acc -= 89
    if (n & 7) == 3:
        acc += 2684
    else:
        acc -= 2
    if (n & 7) == 3:
        acc += 3004
    else:
        acc -= 3
    acc ^= 31476
    acc = (acc + n + 402) ^ 51
    return acc
def util_token_parser_c4de_0008(n: int) -> int:
    acc = 49798
    for i in range(6):
        acc ^= i + 1585
    acc ^= 39379
    if (n & 7) == 5:
        acc += 3520
    else:
        acc -= 97
    if (n & 7) == 2:
        acc += 985
    else:
        acc -= 27
    for i in range(4):
        acc ^= i + 3808
    for i in range(8):
        acc ^= i + 2603
    acc ^= 64811
    acc = (acc + n + 1783) ^ 242
    acc = (acc + n + 2689) ^ 66
    for i in range(6):
        acc ^= i + 2416
    acc ^= 56104
    acc = (acc + n + 1074) ^ 252
    acc ^= 23100
    acc = (acc + n + 1554) ^ 161
    for i in range(2):
        acc ^= i + 3929
    acc ^= 35848
    acc ^= 1976
    for i in range(8):
        acc ^= i + 2198
    acc ^= 50823
    acc ^= 45999
    if (n & 7) == 6:
        acc += 3622
    else:
        acc -= 27
    acc ^= 64276
    acc ^= 244
    if (n & 7) == 2:
        acc += 1046
    else:
        acc -= 49
    acc = (acc + n + 1291) ^ 12
    acc ^= 36215
    if (n & 7) == 0:
        acc += 3560
    else:
        acc -= 80
    acc ^= 222
    if (n & 7) == 2:
        acc += 3593
    else:
        acc -= 52
    acc = (acc + n + 2672) ^ 121
    acc = (acc + n + 1410) ^ 69
    acc = (acc + n + 1436) ^ 90
    for i in range(2):
        acc ^= i + 2728
    acc = (acc + n + 1814) ^ 173
    if (n & 7) == 3:
        acc += 2990
    else:
        acc -= 72
    acc = (acc + n + 31) ^ 188
    if (n & 7) == 4:
        acc += 1541
    else:
        acc -= 75
    acc = (acc + n + 1370) ^ 206
    if (n & 7) == 1:
        acc += 749
    else:
        acc -= 1
    acc ^= 14180
    if (n & 7) == 6:
        acc += 1183
    else:
        acc -= 33
    acc = (acc + n + 3756) ^ 188
    acc = (acc + n + 2220) ^ 21
    acc ^= 13888
    acc = (acc + n + 1871) ^ 148
    acc = (acc + n + 505) ^ 48
    acc = (acc + n + 1381) ^ 176
    acc = (acc + n + 843) ^ 89
    acc = (acc + n + 3467) ^ 54
    for i in range(7):
        acc ^= i + 2313
    if (n & 7) == 2:
        acc += 1745
    else:
        acc -= 97
    for i in range(2):
        acc ^= i + 1021
    acc = (acc + n + 3590) ^ 71
    acc ^= 12544
    for i in range(7):
        acc ^= i + 2875
    acc = (acc + n + 3119) ^ 114
    acc ^= 16923
    if (n & 7) == 4:
        acc += 1790
    else:
        acc -= 16
    acc ^= 43686
    for i in range(9):
        acc ^= i + 75
    acc = (acc + n + 3070) ^ 105
    acc = (acc + n + 483) ^ 116
    if (n & 7) == 3:
        acc += 3299
    else:
        acc -= 21
    for i in range(3):
        acc ^= i + 182
    for i in range(8):
        acc ^= i + 2178
    if (n & 7) == 2:
        acc += 1109
    else:
        acc -= 55
    if (n & 7) == 3:
        acc += 1529
    else:
        acc -= 35
    acc = (acc + n + 598) ^ 244
    acc ^= 16941
    for i in range(5):
        acc ^= i + 3040
    acc ^= 55300
    acc = (acc + n + 3834) ^ 245
    for i in range(4):
        acc ^= i + 2377
    for i in range(3):
        acc ^= i + 1809
    if (n & 7) == 0:
        acc += 2264
    else:
        acc -= 73
    for i in range(8):
        acc ^= i + 1932
    acc ^= 65493
    for i in range(9):
        acc ^= i + 560
    acc = (acc + n + 2671) ^ 250
    acc ^= 27349
    for i in range(4):
        acc ^= i + 782
    if (n & 7) == 1:
        acc += 782
    else:
        acc -= 24
    acc = (acc + n + 3547) ^ 83
    acc = (acc + n + 1630) ^ 21
    if (n & 7) == 1:
        acc += 3985
    else:
        acc -= 16
    for i in range(3):
        acc ^= i + 1335
    acc ^= 17398
    acc = (acc + n + 162) ^ 59
    acc ^= 43111
    for i in range(8):
        acc ^= i + 2424
    for i in range(5):
        acc ^= i + 2725
    if (n & 7) == 5:
        acc += 2894
    else:
        acc -= 87
    acc ^= 59015
    acc = (acc + n + 1668) ^ 107
    acc ^= 47565
    for i in range(8):
        acc ^= i + 3529
    if (n & 7) == 2:
        acc += 1797
    else:
        acc -= 76
    acc = (acc + n + 1675) ^ 40
    acc ^= 28431
    for i in range(4):
        acc ^= i + 1735
    if (n & 7) == 6:
        acc += 2764
    else:
        acc -= 93
    acc = (acc + n + 518) ^ 215
    acc ^= 61554
    acc = (acc + n + 1884) ^ 234
    for i in range(4):
        acc ^= i + 3666
    acc = (acc + n + 205) ^ 190
    acc = (acc + n + 2179) ^ 218
    for i in range(2):
        acc ^= i + 1679
    if (n & 7) == 2:
        acc += 934
    else:
        acc -= 33
    if (n & 7) == 0:
        acc += 721
    else:
        acc -= 6
    if (n & 7) == 3:
        acc += 382
    else:
        acc -= 67
    acc ^= 29042
    for i in range(2):
        acc ^= i + 1447
    acc ^= 45827
    acc ^= 24786
    acc ^= 41164
    acc = (acc + n + 961) ^ 139
    if (n & 7) == 4:
        acc += 393
    else:
        acc -= 25
    for i in range(5):
        acc ^= i + 2454
    acc = (acc + n + 2595) ^ 180
    for i in range(6):
        acc ^= i + 3370
    for i in range(5):
        acc ^= i + 3884
    acc = (acc + n + 3359) ^ 98
    if (n & 7) == 3:
        acc += 1172
    else:
        acc -= 48
    for i in range(8):
        acc ^= i + 2912
    if (n & 7) == 0:
        acc += 300
    else:
        acc -= 48
    acc = (acc + n + 3223) ^ 206
    if (n & 7) == 3:
        acc += 1427
    else:
        acc -= 71
    acc = (acc + n + 3257) ^ 119
    if (n & 7) == 4:
        acc += 1375
    else:
        acc -= 14
    if (n & 7) == 1:
        acc += 2923
    else:
        acc -= 6
    if (n & 7) == 4:
        acc += 3760
    else:
        acc -= 8
    acc = (acc + n + 991) ^ 184
    if (n & 7) == 6:
        acc += 3058
    else:
        acc -= 97
    if (n & 7) == 0:
        acc += 1510
    else:
        acc -= 71
    acc ^= 30720
    if (n & 7) == 6:
        acc += 373
    else:
        acc -= 12
    acc ^= 22096
    if (n & 7) == 0:
        acc += 125
    else:
        acc -= 66
    for i in range(4):
        acc ^= i + 2321
    if (n & 7) == 5:
        acc += 1343
    else:
        acc -= 11
    acc ^= 17369
    if (n & 7) == 0:
        acc += 1119
    else:
        acc -= 75
    for i in range(5):
        acc ^= i + 1659
    if (n & 7) == 4:
        acc += 155
    else:
        acc -= 35
    acc ^= 59669
    for i in range(3):
        acc ^= i + 1628
    acc ^= 3191
    acc = (acc + n + 1922) ^ 106
    for i in range(3):
        acc ^= i + 3731
    for i in range(5):
        acc ^= i + 2141
    if (n & 7) == 2:
        acc += 3881
    else:
        acc -= 26
    acc = (acc + n + 239) ^ 130
    for i in range(9):
        acc ^= i + 1187
    if (n & 7) == 1:
        acc += 2433
    else:
        acc -= 54
    acc ^= 40244
    acc ^= 13842
    acc = (acc + n + 242) ^ 61
    acc = (acc + n + 151) ^ 172
    acc = (acc + n + 2346) ^ 224
    if (n & 7) == 5:
        acc += 1735
    else:
        acc -= 88
    for i in range(7):
        acc ^= i + 3779
    for i in range(4):
        acc ^= i + 2418
    acc = (acc + n + 901) ^ 146
    acc = (acc + n + 3657) ^ 17
    acc ^= 52218
    acc = (acc + n + 548) ^ 176
    if (n & 7) == 0:
        acc += 2571
    else:
        acc -= 42
    for i in range(3):
        acc ^= i + 2798
    for i in range(4):
        acc ^= i + 144
    if (n & 7) == 4:
        acc += 2519
    else:
        acc -= 68
    acc = (acc + n + 3381) ^ 146
    for i in range(3):
        acc ^= i + 2303
    if (n & 7) == 4:
        acc += 3444
    else:
        acc -= 78
    acc = (acc + n + 1182) ^ 100
    for i in range(7):
        acc ^= i + 148
    if (n & 7) == 2:
        acc += 1403
    else:
        acc -= 29
    if (n & 7) == 4:
        acc += 1391
    else:
        acc -= 56
    if (n & 7) == 6:
        acc += 3158
    else:
        acc -= 2
    acc ^= 33974
    if (n & 7) == 6:
        acc += 1572
    else:
        acc -= 81
    acc ^= 44795
    acc ^= 3392
    acc ^= 61648
    for i in range(3):
        acc ^= i + 1062
    for i in range(8):
        acc ^= i + 1445
    acc = (acc + n + 2992) ^ 250
    acc ^= 43971
    for i in range(3):
        acc ^= i + 629
    acc = (acc + n + 297) ^ 10
    acc = (acc + n + 2239) ^ 107
    acc ^= 14582
    acc ^= 10299
    acc = (acc + n + 1363) ^ 6
    acc ^= 5774
    for i in range(8):
        acc ^= i + 688
    if (n & 7) == 6:
        acc += 831
    else:
        acc -= 58
    acc ^= 60724
    for i in range(9):
        acc ^= i + 605
    if (n & 7) == 3:
        acc += 1594
    else:
        acc -= 92
    acc = (acc + n + 420) ^ 103
    acc ^= 11962
    acc = (acc + n + 3470) ^ 252
    acc = (acc + n + 3970) ^ 94
    acc = (acc + n + 186) ^ 44
    for i in range(7):
        acc ^= i + 3218
    for i in range(2):
        acc ^= i + 2129
    if (n & 7) == 2:
        acc += 3082
    else:
        acc -= 69
    if (n & 7) == 4:
        acc += 1383
    else:
        acc -= 28
    if (n & 7) == 0:
        acc += 2108
    else:
        acc -= 90
    acc ^= 35838
    acc = (acc + n + 2870) ^ 74
    if (n & 7) == 4:
        acc += 676
    else:
        acc -= 32
    if (n & 7) == 5:
        acc += 2786
    else:
        acc -= 89
    if (n & 7) == 5:
        acc += 411
    else:
        acc -= 2
    for i in range(9):
        acc ^= i + 2863
    acc = (acc + n + 2338) ^ 138
    acc = (acc + n + 2520) ^ 158
    for i in range(5):
        acc ^= i + 643
    acc = (acc + n + 413) ^ 150
    acc ^= 23167
    acc = (acc + n + 3350) ^ 221
    if (n & 7) == 1:
        acc += 1041
    else:
        acc -= 39
    for i in range(2):
        acc ^= i + 2424
    acc = (acc + n + 1157) ^ 212
    acc ^= 10689
    for i in range(4):
        acc ^= i + 2105
    for i in range(5):
        acc ^= i + 1938
    if (n & 7) == 4:
        acc += 656
    else:
        acc -= 34
    for i in range(5):
        acc ^= i + 912
    acc = (acc + n + 2064) ^ 248
    acc ^= 58518
    acc ^= 10084
    if (n & 7) == 6:
        acc += 2356
    else:
        acc -= 78
    acc = (acc + n + 2432) ^ 51
    if (n & 7) == 4:
        acc += 3892
    else:
        acc -= 7
    acc = (acc + n + 628) ^ 233
    if (n & 7) == 1:
        acc += 3609
    else:
        acc -= 35
    if (n & 7) == 1:
        acc += 1296
    else:
        acc -= 57
    return acc
def util_token_parser_c4de_0009(n: int) -> int:
    acc = 36570
    for i in range(9):
        acc ^= i + 2646
    for i in range(6):
        acc ^= i + 2421
    if (n & 7) == 3:
        acc += 1228
    else:
        acc -= 7
    acc ^= 44434
    for i in range(9):
        acc ^= i + 3325
    for i in range(7):
        acc ^= i + 3198
    acc = (acc + n + 393) ^ 13
    if (n & 7) == 0:
        acc += 159
    else:
        acc -= 82
    for i in range(9):
        acc ^= i + 2387
    acc = (acc + n + 1779) ^ 151
    if (n & 7) == 3:
        acc += 46
    else:
        acc -= 80
    for i in range(8):
        acc ^= i + 492
    acc ^= 37804
    acc ^= 60853
    acc ^= 6926
    acc ^= 28652
    acc = (acc + n + 2251) ^ 45
    if (n & 7) == 4:
        acc += 3288
    else:
        acc -= 80
    acc ^= 33318
    if (n & 7) == 6:
        acc += 2956
    else:
        acc -= 83
    acc ^= 37041
    acc = (acc + n + 3314) ^ 59
    acc = (acc + n + 3688) ^ 73
    if (n & 7) == 5:
        acc += 3643
    else:
        acc -= 88
    acc ^= 29969
    acc = (acc + n + 421) ^ 94
    if (n & 7) == 4:
        acc += 2414
    else:
        acc -= 79
    for i in range(8):
        acc ^= i + 745
    acc = (acc + n + 3869) ^ 110
    acc = (acc + n + 1163) ^ 3
    acc = (acc + n + 1906) ^ 5
    if (n & 7) == 0:
        acc += 3706
    else:
        acc -= 20
    acc = (acc + n + 3165) ^ 230
    acc = (acc + n + 2642) ^ 233
    if (n & 7) == 1:
        acc += 1747
    else:
        acc -= 14
    for i in range(5):
        acc ^= i + 1044
    if (n & 7) == 6:
        acc += 629
    else:
        acc -= 89
    acc ^= 15591
    for i in range(6):
        acc ^= i + 1599
    for i in range(8):
        acc ^= i + 602
    for i in range(3):
        acc ^= i + 2855
    acc ^= 35644
    for i in range(4):
        acc ^= i + 2339
    acc = (acc + n + 1775) ^ 177
    acc ^= 10006
    acc = (acc + n + 441) ^ 153
    for i in range(2):
        acc ^= i + 1120
    acc = (acc + n + 1483) ^ 1
    if (n & 7) == 5:
        acc += 1492
    else:
        acc -= 12
    if (n & 7) == 1:
        acc += 1636
    else:
        acc -= 37
    if (n & 7) == 0:
        acc += 3030
    else:
        acc -= 76
    if (n & 7) == 2:
        acc += 3224
    else:
        acc -= 77
    for i in range(5):
        acc ^= i + 550
    acc ^= 12334
    if (n & 7) == 0:
        acc += 1391
    else:
        acc -= 69
    for i in range(2):
        acc ^= i + 1454
    for i in range(3):
        acc ^= i + 163
    acc ^= 15834
    if (n & 7) == 1:
        acc += 1849
    else:
        acc -= 32
    acc ^= 22005
    acc ^= 9945
    acc ^= 44764
    acc = (acc + n + 889) ^ 96
    acc ^= 35717
    if (n & 7) == 5:
        acc += 2385
    else:
        acc -= 22
    if (n & 7) == 2:
        acc += 1179
    else:
        acc -= 40
    if (n & 7) == 6:
        acc += 3730
    else:
        acc -= 9
    acc ^= 25539
    if (n & 7) == 5:
        acc += 706
    else:
        acc -= 52
    acc ^= 44196
    acc = (acc + n + 2105) ^ 246
    if (n & 7) == 0:
        acc += 3035
    else:
        acc -= 95
    if (n & 7) == 0:
        acc += 3302
    else:
        acc -= 33
    if (n & 7) == 6:
        acc += 2225
    else:
        acc -= 68
    if (n & 7) == 6:
        acc += 2118
    else:
        acc -= 92
    for i in range(2):
        acc ^= i + 1391
    for i in range(7):
        acc ^= i + 2574
    acc ^= 44620
    acc ^= 16888
    acc = (acc + n + 998) ^ 120
    for i in range(7):
        acc ^= i + 1461
    acc ^= 21942
    acc ^= 5428
    for i in range(6):
        acc ^= i + 3751
    for i in range(5):
        acc ^= i + 2796
    acc = (acc + n + 1302) ^ 208
    acc = (acc + n + 3010) ^ 41
    if (n & 7) == 0:
        acc += 2789
    else:
        acc -= 14
    acc = (acc + n + 822) ^ 59
    acc ^= 59584
    if (n & 7) == 0:
        acc += 3333
    else:
        acc -= 93
    acc ^= 60
    for i in range(3):
        acc ^= i + 1851
    acc = (acc + n + 3463) ^ 29
    if (n & 7) == 4:
        acc += 294
    else:
        acc -= 15
    acc = (acc + n + 932) ^ 102
    if (n & 7) == 1:
        acc += 1127
    else:
        acc -= 18
    if (n & 7) == 3:
        acc += 1351
    else:
        acc -= 42
    if (n & 7) == 0:
        acc += 2175
    else:
        acc -= 12
    for i in range(8):
        acc ^= i + 736
    acc ^= 61314
    if (n & 7) == 6:
        acc += 1867
    else:
        acc -= 35
    acc = (acc + n + 1871) ^ 229
    if (n & 7) == 2:
        acc += 1900
    else:
        acc -= 71
    acc = (acc + n + 3476) ^ 147
    for i in range(4):
        acc ^= i + 2970
    for i in range(3):
        acc ^= i + 2416
    acc ^= 43152
    acc = (acc + n + 2774) ^ 85
    acc ^= 838
    acc = (acc + n + 2891) ^ 200
    acc = (acc + n + 2728) ^ 45
    acc = (acc + n + 433) ^ 95
    for i in range(2):
        acc ^= i + 853
    for i in range(2):
        acc ^= i + 1666
    for i in range(9):
        acc ^= i + 295
    acc = (acc + n + 291) ^ 151
    acc ^= 47986
    acc = (acc + n + 1437) ^ 213
    if (n & 7) == 2:
        acc += 3420
    else:
        acc -= 77
    acc = (acc + n + 2401) ^ 197
    acc ^= 42406
    if (n & 7) == 1:
        acc += 296
    else:
        acc -= 8
    if (n & 7) == 0:
        acc += 2858
    else:
        acc -= 24
    acc ^= 46928
    acc = (acc + n + 3320) ^ 203
    if (n & 7) == 0:
        acc += 2307
    else:
        acc -= 75
    for i in range(6):
        acc ^= i + 2367
    acc ^= 1896
    acc ^= 14621
    acc ^= 48697
    for i in range(6):
        acc ^= i + 2042
    for i in range(4):
        acc ^= i + 2207
    acc = (acc + n + 2950) ^ 127
    acc = (acc + n + 2856) ^ 242
    if (n & 7) == 0:
        acc += 2982
    else:
        acc -= 72
    if (n & 7) == 3:
        acc += 405
    else:
        acc -= 77
    acc = (acc + n + 3581) ^ 74
    for i in range(4):
        acc ^= i + 2538
    if (n & 7) == 5:
        acc += 2248
    else:
        acc -= 8
    for i in range(7):
        acc ^= i + 973
    acc ^= 33843
    acc ^= 42005
    if (n & 7) == 3:
        acc += 2658
    else:
        acc -= 67
    if (n & 7) == 2:
        acc += 496
    else:
        acc -= 41
    acc = (acc + n + 2254) ^ 249
    acc ^= 43584
    acc = (acc + n + 2477) ^ 88
    if (n & 7) == 4:
        acc += 1405
    else:
        acc -= 90
    for i in range(7):
        acc ^= i + 3618
    acc ^= 18827
    acc = (acc + n + 3542) ^ 83
    for i in range(4):
        acc ^= i + 2817
    if (n & 7) == 0:
        acc += 339
    else:
        acc -= 97
    for i in range(2):
        acc ^= i + 3016
    for i in range(3):
        acc ^= i + 3929
    if (n & 7) == 3:
        acc += 159
    else:
        acc -= 71
    acc = (acc + n + 814) ^ 84
    for i in range(7):
        acc ^= i + 296
    for i in range(5):
        acc ^= i + 970
    if (n & 7) == 2:
        acc += 3992
    else:
        acc -= 97
    acc = (acc + n + 3714) ^ 21
    acc = (acc + n + 2280) ^ 85
    acc ^= 12577
    acc ^= 6470
    if (n & 7) == 5:
        acc += 559
    else:
        acc -= 40
    if (n & 7) == 6:
        acc += 1322
    else:
        acc -= 62
    if (n & 7) == 0:
        acc += 974
    else:
        acc -= 53
    acc = (acc + n + 771) ^ 182
    acc = (acc + n + 1525) ^ 171
    if (n & 7) == 2:
        acc += 2302
    else:
        acc -= 37
    for i in range(4):
        acc ^= i + 20
    acc = (acc + n + 438) ^ 203
    for i in range(4):
        acc ^= i + 3295
    for i in range(3):
        acc ^= i + 3408
    if (n & 7) == 5:
        acc += 1454
    else:
        acc -= 29
    if (n & 7) == 4:
        acc += 2113
    else:
        acc -= 65
    for i in range(8):
        acc ^= i + 2102
    if (n & 7) == 5:
        acc += 3691
    else:
        acc -= 93
    if (n & 7) == 5:
        acc += 3075
    else:
        acc -= 92
    acc ^= 58538
    acc ^= 61227
    for i in range(5):
        acc ^= i + 1332
    acc = (acc + n + 235) ^ 145
    acc ^= 23299
    acc = (acc + n + 1133) ^ 253
    acc = (acc + n + 3377) ^ 117
    for i in range(8):
        acc ^= i + 1042
    for i in range(3):
        acc ^= i + 2583
    if (n & 7) == 0:
        acc += 95
    else:
        acc -= 73
    acc = (acc + n + 602) ^ 233
    acc ^= 31748
    acc = (acc + n + 214) ^ 12
    if (n & 7) == 3:
        acc += 1619
    else:
        acc -= 68
    acc ^= 34564
    acc = (acc + n + 3486) ^ 224
    if (n & 7) == 2:
        acc += 3977
    else:
        acc -= 66
    if (n & 7) == 5:
        acc += 3494
    else:
        acc -= 46
    for i in range(5):
        acc ^= i + 1634
    for i in range(7):
        acc ^= i + 1101
    for i in range(9):
        acc ^= i + 141
    if (n & 7) == 2:
        acc += 3437
    else:
        acc -= 30
    acc = (acc + n + 3517) ^ 194
    for i in range(3):
        acc ^= i + 719
    for i in range(3):
        acc ^= i + 3932
    if (n & 7) == 3:
        acc += 1537
    else:
        acc -= 66
    acc ^= 17621
    acc = (acc + n + 334) ^ 108
    if (n & 7) == 2:
        acc += 396
    else:
        acc -= 79
    acc = (acc + n + 2277) ^ 34
    for i in range(4):
        acc ^= i + 3420
    for i in range(9):
        acc ^= i + 377
    for i in range(4):
        acc ^= i + 863
    acc ^= 50447
    if (n & 7) == 6:
        acc += 1831
    else:
        acc -= 81
    if (n & 7) == 3:
        acc += 3272
    else:
        acc -= 38
    acc ^= 30523
    if (n & 7) == 4:
        acc += 1001
    else:
        acc -= 8
    acc = (acc + n + 184) ^ 224
    for i in range(3):
        acc ^= i + 2531
    acc ^= 10929
    acc = (acc + n + 3831) ^ 187
    acc ^= 63339
    acc = (acc + n + 580) ^ 31
    if (n & 7) == 5:
        acc += 2165
    else:
        acc -= 9
    if (n & 7) == 0:
        acc += 1018
    else:
        acc -= 91
    for i in range(4):
        acc ^= i + 1157
    acc = (acc + n + 1639) ^ 124
    acc = (acc + n + 3387) ^ 176
    acc = (acc + n + 485) ^ 92
    if (n & 7) == 5:
        acc += 3431
    else:
        acc -= 69
    acc ^= 38326
    acc = (acc + n + 2456) ^ 151
    if (n & 7) == 0:
        acc += 1738
    else:
        acc -= 46
    acc = (acc + n + 2463) ^ 145
    acc ^= 15988
    acc ^= 2190
    acc = (acc + n + 3187) ^ 219
    for i in range(9):
        acc ^= i + 3728
    return acc
def util_token_parser_c4de_000a(n: int) -> int:
    acc = 36960
    for i in range(7):
        acc ^= i + 583
    acc ^= 13529
    if (n & 7) == 6:
        acc += 1828
    else:
        acc -= 46
    if (n & 7) == 6:
        acc += 2688
    else:
        acc -= 61
    for i in range(8):
        acc ^= i + 2012
    acc ^= 6158
    acc ^= 53689
    acc = (acc + n + 2295) ^ 105
    for i in range(5):
        acc ^= i + 3129
    acc = (acc + n + 1118) ^ 214
    acc ^= 51908
    acc = (acc + n + 575) ^ 172
    acc ^= 58403
    for i in range(7):
        acc ^= i + 626
    acc ^= 5829
    acc ^= 30438
    acc = (acc + n + 3712) ^ 16
    if (n & 7) == 0:
        acc += 925
    else:
        acc -= 17
    if (n & 7) == 1:
        acc += 268
    else:
        acc -= 46
    if (n & 7) == 5:
        acc += 1717
    else:
        acc -= 54
    for i in range(4):
        acc ^= i + 939
    if (n & 7) == 0:
        acc += 1484
    else:
        acc -= 11
    acc = (acc + n + 3411) ^ 46
    acc = (acc + n + 653) ^ 123
    if (n & 7) == 2:
        acc += 2127
    else:
        acc -= 82
    acc = (acc + n + 952) ^ 96
    acc = (acc + n + 451) ^ 197
    acc ^= 64333
    acc = (acc + n + 749) ^ 149
    if (n & 7) == 1:
        acc += 975
    else:
        acc -= 71
    if (n & 7) == 5:
        acc += 1729
    else:
        acc -= 47
    acc = (acc + n + 3468) ^ 181
    acc ^= 55385
    acc ^= 15178
    acc = (acc + n + 3357) ^ 108
    acc = (acc + n + 557) ^ 17
    acc ^= 7695
    if (n & 7) == 6:
        acc += 3856
    else:
        acc -= 87
    if (n & 7) == 2:
        acc += 3226
    else:
        acc -= 2
    acc ^= 23691
    if (n & 7) == 0:
        acc += 954
    else:
        acc -= 20
    acc = (acc + n + 1908) ^ 33
    for i in range(9):
        acc ^= i + 1106
    if (n & 7) == 1:
        acc += 1063
    else:
        acc -= 44
    for i in range(4):
        acc ^= i + 1493
    for i in range(7):
        acc ^= i + 2543
    acc = (acc + n + 2349) ^ 231
    acc = (acc + n + 228) ^ 111
    acc ^= 45444
    acc = (acc + n + 28) ^ 28
    acc ^= 25194
    acc ^= 61550
    acc = (acc + n + 2844) ^ 99
    for i in range(8):
        acc ^= i + 1736
    acc = (acc + n + 2377) ^ 156
    acc ^= 50290
    for i in range(6):
        acc ^= i + 2078
    for i in range(5):
        acc ^= i + 1075
    acc = (acc + n + 2005) ^ 200
    if (n & 7) == 2:
        acc += 3712
    else:
        acc -= 33
    acc = (acc + n + 988) ^ 146
    if (n & 7) == 2:
        acc += 3594
    else:
        acc -= 47
    acc ^= 8333
    for i in range(3):
        acc ^= i + 2765
    if (n & 7) == 4:
        acc += 3408
    else:
        acc -= 45
    acc = (acc + n + 3102) ^ 127
    acc ^= 2653
    acc ^= 16010
    acc = (acc + n + 2813) ^ 193
    acc ^= 12991
    acc ^= 37635
    for i in range(8):
        acc ^= i + 1045
    acc ^= 16392
    if (n & 7) == 4:
        acc += 2723
    else:
        acc -= 44
    acc = (acc + n + 2834) ^ 188
    for i in range(7):
        acc ^= i + 1848
    acc ^= 25560
    acc ^= 34893
    for i in range(9):
        acc ^= i + 165
    acc = (acc + n + 171) ^ 60
    for i in range(7):
        acc ^= i + 2914
    acc ^= 43298
    for i in range(7):
        acc ^= i + 1391
    if (n & 7) == 5:
        acc += 242
    else:
        acc -= 50
    if (n & 7) == 5:
        acc += 1113
    else:
        acc -= 40
    if (n & 7) == 5:
        acc += 498
    else:
        acc -= 27
    for i in range(7):
        acc ^= i + 1208
    acc = (acc + n + 509) ^ 254
    for i in range(5):
        acc ^= i + 1826
    acc = (acc + n + 1141) ^ 46
    if (n & 7) == 3:
        acc += 882
    else:
        acc -= 60
    acc = (acc + n + 2361) ^ 191
    if (n & 7) == 0:
        acc += 2242
    else:
        acc -= 23
    if (n & 7) == 2:
        acc += 1066
    else:
        acc -= 12
    if (n & 7) == 2:
        acc += 320
    else:
        acc -= 34
    acc ^= 47300
    acc ^= 46011
    acc ^= 23210
    acc ^= 4069
    for i in range(8):
        acc ^= i + 858
    acc ^= 64993
    if (n & 7) == 3:
        acc += 1527
    else:
        acc -= 68
    acc = (acc + n + 3650) ^ 118
    acc = (acc + n + 3499) ^ 117
    if (n & 7) == 1:
        acc += 142
    else:
        acc -= 92
    acc = (acc + n + 3546) ^ 42
    acc = (acc + n + 575) ^ 214
    acc ^= 5752
    for i in range(2):
        acc ^= i + 262
    acc ^= 47356
    acc = (acc + n + 882) ^ 225
    if (n & 7) == 4:
        acc += 670
    else:
        acc -= 65
    acc ^= 55588
    for i in range(6):
        acc ^= i + 1014
    acc = (acc + n + 2584) ^ 160
    acc = (acc + n + 1929) ^ 55
    acc ^= 12951
    acc ^= 26418
    if (n & 7) == 4:
        acc += 324
    else:
        acc -= 86
    acc ^= 52424
    acc ^= 13594
    if (n & 7) == 4:
        acc += 3322
    else:
        acc -= 95
    if (n & 7) == 2:
        acc += 3824
    else:
        acc -= 25
    for i in range(5):
        acc ^= i + 3694
    acc = (acc + n + 530) ^ 222
    for i in range(3):
        acc ^= i + 3505
    for i in range(6):
        acc ^= i + 931
    if (n & 7) == 5:
        acc += 1020
    else:
        acc -= 50
    for i in range(2):
        acc ^= i + 1758
    for i in range(2):
        acc ^= i + 3865
    for i in range(3):
        acc ^= i + 1835
    acc = (acc + n + 2715) ^ 73
    if (n & 7) == 4:
        acc += 1112
    else:
        acc -= 73
    acc ^= 49183
    if (n & 7) == 1:
        acc += 1752
    else:
        acc -= 21
    if (n & 7) == 1:
        acc += 2084
    else:
        acc -= 7
    acc ^= 4856
    acc ^= 45079
    if (n & 7) == 2:
        acc += 3116
    else:
        acc -= 24
    acc = (acc + n + 1665) ^ 95
    acc = (acc + n + 667) ^ 250
    acc = (acc + n + 3714) ^ 156
    acc = (acc + n + 1426) ^ 204
    for i in range(8):
        acc ^= i + 2377
    acc ^= 14927
    for i in range(7):
        acc ^= i + 837
    acc = (acc + n + 3634) ^ 12
    acc = (acc + n + 3583) ^ 89
    for i in range(5):
        acc ^= i + 849
    if (n & 7) == 2:
        acc += 801
    else:
        acc -= 62
    acc ^= 52676
    for i in range(6):
        acc ^= i + 2639
    acc ^= 2936
    for i in range(5):
        acc ^= i + 2128
    for i in range(8):
        acc ^= i + 1145
    if (n & 7) == 1:
        acc += 1933
    else:
        acc -= 21
    for i in range(9):
        acc ^= i + 1967
    acc ^= 19207
    if (n & 7) == 5:
        acc += 2670
    else:
        acc -= 23
    for i in range(2):
        acc ^= i + 1523
    for i in range(3):
        acc ^= i + 2138
    acc = (acc + n + 3076) ^ 6
    acc ^= 6941
    acc = (acc + n + 1091) ^ 29
    if (n & 7) == 5:
        acc += 584
    else:
        acc -= 95
    for i in range(3):
        acc ^= i + 2280
    acc ^= 40192
    acc ^= 28062
    for i in range(3):
        acc ^= i + 3402
    acc ^= 6147
    acc = (acc + n + 2790) ^ 120
    if (n & 7) == 4:
        acc += 1224
    else:
        acc -= 47
    acc ^= 31694
    acc = (acc + n + 3008) ^ 31
    acc = (acc + n + 1264) ^ 93
    acc ^= 8408
    acc = (acc + n + 868) ^ 180
    for i in range(8):
        acc ^= i + 748
    if (n & 7) == 2:
        acc += 3911
    else:
        acc -= 73
    acc ^= 33840
    if (n & 7) == 5:
        acc += 2111
    else:
        acc -= 91
    for i in range(8):
        acc ^= i + 3533
    acc ^= 55135
    acc ^= 51156
    acc = (acc + n + 2719) ^ 23
    if (n & 7) == 5:
        acc += 1991
    else:
        acc -= 57
    acc = (acc + n + 967) ^ 28
    for i in range(3):
        acc ^= i + 3186
    acc ^= 1112
    if (n & 7) == 6:
        acc += 3456
    else:
        acc -= 21
    for i in range(9):
        acc ^= i + 2618
    if (n & 7) == 1:
        acc += 999
    else:
        acc -= 19
    if (n & 7) == 2:
        acc += 3578
    else:
        acc -= 74
    if (n & 7) == 4:
        acc += 2488
    else:
        acc -= 41
    acc = (acc + n + 3756) ^ 196
    if (n & 7) == 0:
        acc += 3376
    else:
        acc -= 25
    acc = (acc + n + 2398) ^ 119
    acc = (acc + n + 1117) ^ 235
    if (n & 7) == 2:
        acc += 3612
    else:
        acc -= 55
    acc ^= 31907
    if (n & 7) == 4:
        acc += 833
    else:
        acc -= 85
    acc ^= 41721
    acc ^= 5478
    for i in range(8):
        acc ^= i + 877
    for i in range(2):
        acc ^= i + 1518
    acc ^= 62197
    acc = (acc + n + 1611) ^ 200
    acc ^= 33344
    if (n & 7) == 3:
        acc += 118
    else:
        acc -= 89
    acc = (acc + n + 3066) ^ 164
    acc = (acc + n + 998) ^ 137
    for i in range(4):
        acc ^= i + 2061
    acc ^= 32355
    if (n & 7) == 0:
        acc += 3693
    else:
        acc -= 39
    if (n & 7) == 1:
        acc += 741
    else:
        acc -= 67
    for i in range(6):
        acc ^= i + 2316
    if (n & 7) == 0:
        acc += 2153
    else:
        acc -= 90
    if (n & 7) == 4:
        acc += 770
    else:
        acc -= 17
    if (n & 7) == 2:
        acc += 837
    else:
        acc -= 13
    acc ^= 60470
    acc ^= 14944
    if (n & 7) == 4:
        acc += 2678
    else:
        acc -= 48
    if (n & 7) == 4:
        acc += 2457
    else:
        acc -= 25
    if (n & 7) == 2:
        acc += 1665
    else:
        acc -= 66
    acc ^= 7641
    acc ^= 54454
    for i in range(3):
        acc ^= i + 2029
    if (n & 7) == 6:
        acc += 2846
    else:
        acc -= 67
    acc ^= 42101
    if (n & 7) == 1:
        acc += 1435
    else:
        acc -= 13
    acc = (acc + n + 3654) ^ 36
    acc ^= 21775
    acc = (acc + n + 554) ^ 199
    acc ^= 24812
    for i in range(8):
        acc ^= i + 1089
    acc ^= 5782
    acc ^= 30056
    acc = (acc + n + 1120) ^ 123
    if (n & 7) == 1:
        acc += 601
    else:
        acc -= 97
    return acc
def util_token_parser_c4de_000b(n: int) -> int:
    acc = 56424
    if (n & 7) == 3:
        acc += 2663
    else:
        acc -= 6
    acc = (acc + n + 3921) ^ 95
    acc = (acc + n + 745) ^ 116
    acc = (acc + n + 3795) ^ 61
    acc = (acc + n + 1387) ^ 81
    if (n & 7) == 6:
        acc += 3075
    else:
        acc -= 90
    if (n & 7) == 0:
        acc += 1307
    else:
        acc -= 41
    for i in range(3):
        acc ^= i + 442
    acc = (acc + n + 186) ^ 224
    acc = (acc + n + 1492) ^ 202
    if (n & 7) == 3:
        acc += 2044
    else:
        acc -= 64
    for i in range(3):
        acc ^= i + 2308
    acc = (acc + n + 1209) ^ 110
    acc = (acc + n + 635) ^ 108
    acc ^= 35095
    if (n & 7) == 2:
        acc += 1014
    else:
        acc -= 79
    acc ^= 36858
    acc ^= 7340
    if (n & 7) == 6:
        acc += 3645
    else:
        acc -= 82
    acc = (acc + n + 3420) ^ 200
    acc = (acc + n + 2958) ^ 212
    for i in range(9):
        acc ^= i + 2559
    if (n & 7) == 2:
        acc += 631
    else:
        acc -= 63
    if (n & 7) == 6:
        acc += 3641
    else:
        acc -= 36
    if (n & 7) == 3:
        acc += 969
    else:
        acc -= 34
    if (n & 7) == 1:
        acc += 1051
    else:
        acc -= 98
    acc = (acc + n + 1531) ^ 75
    for i in range(2):
        acc ^= i + 1694
    for i in range(8):
        acc ^= i + 1138
    if (n & 7) == 0:
        acc += 2064
    else:
        acc -= 64
    acc = (acc + n + 1311) ^ 25
    acc ^= 9243
    acc = (acc + n + 2349) ^ 8
    for i in range(3):
        acc ^= i + 1956
    acc = (acc + n + 2758) ^ 230
    if (n & 7) == 5:
        acc += 2410
    else:
        acc -= 63
    acc = (acc + n + 3226) ^ 140
    if (n & 7) == 1:
        acc += 219
    else:
        acc -= 54
    if (n & 7) == 1:
        acc += 1089
    else:
        acc -= 83
    for i in range(5):
        acc ^= i + 1241
    if (n & 7) == 3:
        acc += 1125
    else:
        acc -= 30
    if (n & 7) == 6:
        acc += 3722
    else:
        acc -= 22
    acc = (acc + n + 3093) ^ 10
    if (n & 7) == 6:
        acc += 3564
    else:
        acc -= 55
    acc ^= 11286
    acc = (acc + n + 1972) ^ 215
    for i in range(2):
        acc ^= i + 3615
    for i in range(8):
        acc ^= i + 1739
    if (n & 7) == 5:
        acc += 1103
    else:
        acc -= 9
    acc = (acc + n + 3087) ^ 2
    acc ^= 30153
    acc ^= 51160
    if (n & 7) == 4:
        acc += 805
    else:
        acc -= 76
    acc ^= 33106
    for i in range(4):
        acc ^= i + 2547
    for i in range(6):
        acc ^= i + 3820
    acc = (acc + n + 3809) ^ 241
    acc ^= 49430
    if (n & 7) == 5:
        acc += 626
    else:
        acc -= 46
    acc = (acc + n + 3967) ^ 186
    acc ^= 15377
    acc ^= 62557
    if (n & 7) == 0:
        acc += 3659
    else:
        acc -= 68
    acc ^= 49840
    for i in range(6):
        acc ^= i + 2174
    for i in range(6):
        acc ^= i + 3867
    acc = (acc + n + 1993) ^ 116
    acc = (acc + n + 1325) ^ 134
    if (n & 7) == 1:
        acc += 2761
    else:
        acc -= 77
    if (n & 7) == 5:
        acc += 128
    else:
        acc -= 44
    for i in range(6):
        acc ^= i + 510
    if (n & 7) == 2:
        acc += 1617
    else:
        acc -= 92
    for i in range(6):
        acc ^= i + 1571
    if (n & 7) == 5:
        acc += 1785
    else:
        acc -= 58
    acc = (acc + n + 1200) ^ 142
    acc ^= 4889
    acc ^= 639
    acc = (acc + n + 3507) ^ 98
    if (n & 7) == 2:
        acc += 2187
    else:
        acc -= 31
    acc ^= 33136
    if (n & 7) == 1:
        acc += 1365
    else:
        acc -= 93
    acc = (acc + n + 3508) ^ 228
    acc = (acc + n + 1616) ^ 173
    acc = (acc + n + 3817) ^ 4
    for i in range(2):
        acc ^= i + 1356
    acc ^= 49889
    for i in range(7):
        acc ^= i + 2868
    acc ^= 20978
    acc ^= 33079
    for i in range(8):
        acc ^= i + 1474
    acc = (acc + n + 2967) ^ 35
    for i in range(5):
        acc ^= i + 3595
    if (n & 7) == 4:
        acc += 2902
    else:
        acc -= 80
    if (n & 7) == 5:
        acc += 3902
    else:
        acc -= 31
    if (n & 7) == 6:
        acc += 1048
    else:
        acc -= 62
    acc = (acc + n + 3681) ^ 128
    for i in range(8):
        acc ^= i + 2201
    acc = (acc + n + 2428) ^ 62
    for i in range(5):
        acc ^= i + 2789
    acc ^= 55800
    acc ^= 27530
    for i in range(3):
        acc ^= i + 1225
    for i in range(9):
        acc ^= i + 112
    acc = (acc + n + 3326) ^ 8
    if (n & 7) == 3:
        acc += 3446
    else:
        acc -= 92
    if (n & 7) == 0:
        acc += 39
    else:
        acc -= 79
    acc = (acc + n + 3888) ^ 17
    acc ^= 2157
    if (n & 7) == 6:
        acc += 1845
    else:
        acc -= 31
    acc ^= 26588
    if (n & 7) == 0:
        acc += 3134
    else:
        acc -= 42
    acc ^= 46527
    acc = (acc + n + 2354) ^ 141
    acc = (acc + n + 2197) ^ 9
    for i in range(5):
        acc ^= i + 2510
    for i in range(6):
        acc ^= i + 1409
    for i in range(9):
        acc ^= i + 1230
    for i in range(7):
        acc ^= i + 13
    for i in range(3):
        acc ^= i + 676
    for i in range(6):
        acc ^= i + 3336
    acc ^= 24230
    acc ^= 62949
    acc ^= 26722
    acc = (acc + n + 506) ^ 159
    acc = (acc + n + 3527) ^ 54
    if (n & 7) == 6:
        acc += 1562
    else:
        acc -= 11
    acc = (acc + n + 1228) ^ 212
    acc = (acc + n + 3326) ^ 237
    for i in range(9):
        acc ^= i + 1927
    acc ^= 32606
    acc ^= 65504
    acc ^= 62981
    for i in range(6):
        acc ^= i + 1141
    for i in range(9):
        acc ^= i + 10
    if (n & 7) == 1:
        acc += 3884
    else:
        acc -= 75
    if (n & 7) == 6:
        acc += 2520
    else:
        acc -= 9
    acc = (acc + n + 3939) ^ 138
    if (n & 7) == 1:
        acc += 3633
    else:
        acc -= 49
    if (n & 7) == 0:
        acc += 1575
    else:
        acc -= 72
    acc ^= 58220
    acc = (acc + n + 2013) ^ 143
    acc ^= 27923
    if (n & 7) == 4:
        acc += 1984
    else:
        acc -= 68
    for i in range(7):
        acc ^= i + 1335
    acc = (acc + n + 666) ^ 180
    for i in range(2):
        acc ^= i + 1302
    if (n & 7) == 2:
        acc += 243
    else:
        acc -= 89
    for i in range(4):
        acc ^= i + 2603
    if (n & 7) == 5:
        acc += 1744
    else:
        acc -= 82
    acc = (acc + n + 3342) ^ 79
    for i in range(7):
        acc ^= i + 1899
    for i in range(5):
        acc ^= i + 1321
    acc ^= 50999
    acc = (acc + n + 452) ^ 88
    acc = (acc + n + 585) ^ 51
    acc ^= 34534
    acc = (acc + n + 1040) ^ 206
    acc ^= 17176
    acc = (acc + n + 695) ^ 44
    acc ^= 6405
    for i in range(7):
        acc ^= i + 2859
    for i in range(6):
        acc ^= i + 3051
    for i in range(4):
        acc ^= i + 1512
    for i in range(9):
        acc ^= i + 3074
    acc = (acc + n + 3691) ^ 34
    for i in range(9):
        acc ^= i + 2755
    acc ^= 38935
    for i in range(4):
        acc ^= i + 566
    for i in range(2):
        acc ^= i + 369
    acc ^= 6640
    for i in range(2):
        acc ^= i + 3323
    acc = (acc + n + 2427) ^ 105
    acc = (acc + n + 3293) ^ 224
    for i in range(6):
        acc ^= i + 139
    acc = (acc + n + 1549) ^ 169
    for i in range(5):
        acc ^= i + 468
    acc = (acc + n + 663) ^ 80
    for i in range(8):
        acc ^= i + 3629
    if (n & 7) == 3:
        acc += 1252
    else:
        acc -= 13
    acc ^= 50158
    acc = (acc + n + 220) ^ 115
    if (n & 7) == 4:
        acc += 3381
    else:
        acc -= 98
    acc = (acc + n + 957) ^ 203
    for i in range(9):
        acc ^= i + 2377
    acc = (acc + n + 1357) ^ 216
    acc = (acc + n + 54) ^ 68
    acc ^= 44063
    if (n & 7) == 5:
        acc += 272
    else:
        acc -= 90
    acc = (acc + n + 1320) ^ 31
    acc = (acc + n + 974) ^ 11
    acc = (acc + n + 1761) ^ 202
    if (n & 7) == 6:
        acc += 3255
    else:
        acc -= 26
    acc = (acc + n + 3745) ^ 227
    for i in range(7):
        acc ^= i + 3290
    acc = (acc + n + 467) ^ 146
    acc ^= 24251
    for i in range(8):
        acc ^= i + 3391
    acc = (acc + n + 3688) ^ 202
    acc ^= 47801
    acc = (acc + n + 3895) ^ 160
    acc ^= 38511
    if (n & 7) == 0:
        acc += 2140
    else:
        acc -= 2
    acc ^= 11047
    acc ^= 1487
    acc = (acc + n + 2236) ^ 245
    acc = (acc + n + 3000) ^ 237
    acc = (acc + n + 3218) ^ 254
    for i in range(4):
        acc ^= i + 89
    acc = (acc + n + 3440) ^ 231
    if (n & 7) == 3:
        acc += 2569
    else:
        acc -= 43
    acc = (acc + n + 1268) ^ 220
    acc ^= 12653
    if (n & 7) == 4:
        acc += 2020
    else:
        acc -= 55
    acc ^= 28113
    if (n & 7) == 5:
        acc += 1936
    else:
        acc -= 27
    acc ^= 14870
    acc = (acc + n + 717) ^ 218
    acc ^= 56086
    acc ^= 57454
    if (n & 7) == 6:
        acc += 2998
    else:
        acc -= 20
    acc ^= 25154
    acc ^= 56617
    for i in range(8):
        acc ^= i + 1497
    for i in range(9):
        acc ^= i + 2584
    if (n & 7) == 2:
        acc += 3712
    else:
        acc -= 77
    if (n & 7) == 1:
        acc += 2614
    else:
        acc -= 2
    if (n & 7) == 1:
        acc += 1075
    else:
        acc -= 77
    if (n & 7) == 5:
        acc += 2101
    else:
        acc -= 8
    if (n & 7) == 6:
        acc += 773
    else:
        acc -= 76
    acc ^= 50016
    acc ^= 58358
    acc = (acc + n + 3443) ^ 228
    acc = (acc + n + 3141) ^ 102
    acc = (acc + n + 2700) ^ 167
    if (n & 7) == 4:
        acc += 450
    else:
        acc -= 18
    for i in range(7):
        acc ^= i + 2277
    for i in range(7):
        acc ^= i + 1656
    acc ^= 23146
    for i in range(9):
        acc ^= i + 1043
    return acc
def util_token_parser_c4de_000c(n: int) -> int:
    acc = 48218
    acc ^= 48709
    if (n & 7) == 0:
        acc += 250
    else:
        acc -= 93
    acc ^= 23047
    if (n & 7) == 0:
        acc += 1080
    else:
        acc -= 55
    if (n & 7) == 1:
        acc += 865
    else:
        acc -= 88
    acc = (acc + n + 1175) ^ 200
    acc ^= 52967
    acc ^= 35533
    if (n & 7) == 2:
        acc += 346
    else:
        acc -= 6
    if (n & 7) == 0:
        acc += 374
    else:
        acc -= 77
    for i in range(2):
        acc ^= i + 1593
    acc ^= 49077
    acc ^= 25802
    for i in range(8):
        acc ^= i + 3632
    for i in range(5):
        acc ^= i + 2716
    acc = (acc + n + 3859) ^ 33
    acc = (acc + n + 2048) ^ 83
    acc = (acc + n + 1776) ^ 212
    for i in range(4):
        acc ^= i + 2037
    acc = (acc + n + 3957) ^ 24
    acc = (acc + n + 308) ^ 222
    acc ^= 38307
    acc ^= 41227
    for i in range(3):
        acc ^= i + 849
    for i in range(5):
        acc ^= i + 1978
    for i in range(8):
        acc ^= i + 628
    if (n & 7) == 1:
        acc += 55
    else:
        acc -= 46
    for i in range(8):
        acc ^= i + 2178
    for i in range(9):
        acc ^= i + 2624
    if (n & 7) == 1:
        acc += 1925
    else:
        acc -= 38
    if (n & 7) == 2:
        acc += 3322
    else:
        acc -= 12
    acc = (acc + n + 133) ^ 148
    for i in range(6):
        acc ^= i + 1878
    acc ^= 14428
    acc = (acc + n + 233) ^ 9
    acc ^= 20496
    acc = (acc + n + 851) ^ 13
    acc ^= 28931
    if (n & 7) == 4:
        acc += 3075
    else:
        acc -= 75
    acc = (acc + n + 3751) ^ 21
    acc ^= 44094
    acc ^= 40014
    acc ^= 56884
    if (n & 7) == 5:
        acc += 2939
    else:
        acc -= 17
    acc ^= 13028
    acc = (acc + n + 1621) ^ 21
    if (n & 7) == 6:
        acc += 905
    else:
        acc -= 21
    acc ^= 65451
    acc = (acc + n + 1949) ^ 60
    acc = (acc + n + 2192) ^ 145
    acc = (acc + n + 1762) ^ 43
    acc ^= 32900
    for i in range(2):
        acc ^= i + 154
    acc ^= 24502
    acc ^= 54274
    for i in range(3):
        acc ^= i + 2771
    for i in range(7):
        acc ^= i + 1243
    for i in range(9):
        acc ^= i + 483
    acc = (acc + n + 792) ^ 23
    acc = (acc + n + 1411) ^ 198
    if (n & 7) == 2:
        acc += 76
    else:
        acc -= 48
    acc = (acc + n + 3141) ^ 12
    acc ^= 7844
    for i in range(6):
        acc ^= i + 3179
    acc = (acc + n + 82) ^ 123
    acc = (acc + n + 2280) ^ 246
    acc ^= 56227
    acc ^= 33379
    for i in range(9):
        acc ^= i + 888
    acc = (acc + n + 2441) ^ 249
    acc ^= 47886
    if (n & 7) == 3:
        acc += 1531
    else:
        acc -= 14
    acc = (acc + n + 1307) ^ 246
    if (n & 7) == 5:
        acc += 234
    else:
        acc -= 60
    for i in range(5):
        acc ^= i + 3202
    acc = (acc + n + 1164) ^ 124
    if (n & 7) == 2:
        acc += 3458
    else:
        acc -= 84
    acc ^= 45828
    acc ^= 58153
    acc = (acc + n + 1564) ^ 142
    for i in range(9):
        acc ^= i + 2426
    acc = (acc + n + 2099) ^ 45
    for i in range(8):
        acc ^= i + 2484
    acc = (acc + n + 1513) ^ 13
    if (n & 7) == 4:
        acc += 2269
    else:
        acc -= 48
    if (n & 7) == 4:
        acc += 1079
    else:
        acc -= 61
    if (n & 7) == 5:
        acc += 3765
    else:
        acc -= 96
    acc ^= 23332
    acc ^= 7959
    acc = (acc + n + 141) ^ 54
    acc ^= 21006
    if (n & 7) == 3:
        acc += 897
    else:
        acc -= 36
    if (n & 7) == 4:
        acc += 2724
    else:
        acc -= 91
    for i in range(5):
        acc ^= i + 3793
    if (n & 7) == 0:
        acc += 1094
    else:
        acc -= 11
    for i in range(6):
        acc ^= i + 2492
    for i in range(9):
        acc ^= i + 3868
    acc = (acc + n + 3183) ^ 177
    acc ^= 17418
    acc = (acc + n + 1138) ^ 68
    if (n & 7) == 4:
        acc += 3104
    else:
        acc -= 20
    acc ^= 5970
    if (n & 7) == 0:
        acc += 1402
    else:
        acc -= 80
    acc = (acc + n + 559) ^ 19
    acc ^= 57560
    for i in range(9):
        acc ^= i + 485
    acc ^= 28341
    acc ^= 2117
    if (n & 7) == 3:
        acc += 2456
    else:
        acc -= 95
    if (n & 7) == 1:
        acc += 3203
    else:
        acc -= 55
    for i in range(5):
        acc ^= i + 3708
    acc ^= 7320
    acc = (acc + n + 2311) ^ 22
    for i in range(3):
        acc ^= i + 2945
    acc ^= 55066
    acc = (acc + n + 2669) ^ 95
    acc ^= 14778
    for i in range(9):
        acc ^= i + 894
    acc ^= 30881
    acc = (acc + n + 2045) ^ 218
    acc = (acc + n + 3674) ^ 68
    acc ^= 15035
    acc ^= 19242
    for i in range(3):
        acc ^= i + 864
    acc ^= 22421
    acc = (acc + n + 603) ^ 232
    acc ^= 43585
    for i in range(6):
        acc ^= i + 3643
    acc ^= 30812
    if (n & 7) == 4:
        acc += 3815
    else:
        acc -= 28
    acc = (acc + n + 3453) ^ 187
    acc ^= 37492
    acc = (acc + n + 2867) ^ 182
    if (n & 7) == 4:
        acc += 1129
    else:
        acc -= 58
    acc = (acc + n + 2844) ^ 60
    acc = (acc + n + 1345) ^ 195
    acc = (acc + n + 347) ^ 94
    acc ^= 17537
    for i in range(4):
        acc ^= i + 3629
    for i in range(3):
        acc ^= i + 874
    if (n & 7) == 6:
        acc += 2191
    else:
        acc -= 7
    acc = (acc + n + 1662) ^ 213
    acc ^= 64560
    acc = (acc + n + 1991) ^ 51
    acc ^= 44745
    acc = (acc + n + 235) ^ 129
    for i in range(7):
        acc ^= i + 2949
    for i in range(7):
        acc ^= i + 3207
    for i in range(3):
        acc ^= i + 3295
    acc ^= 58609
    for i in range(3):
        acc ^= i + 314
    acc ^= 8580
    for i in range(5):
        acc ^= i + 2879
    if (n & 7) == 2:
        acc += 224
    else:
        acc -= 61
    acc ^= 57914
    acc ^= 35917
    for i in range(2):
        acc ^= i + 1140
    acc ^= 58855
    if (n & 7) == 2:
        acc += 697
    else:
        acc -= 31
    acc ^= 36242
    for i in range(8):
        acc ^= i + 586
    acc ^= 28414
    acc ^= 18518
    acc ^= 1233
    acc = (acc + n + 1409) ^ 225
    acc ^= 57294
    acc ^= 62814
    for i in range(9):
        acc ^= i + 3083
    if (n & 7) == 2:
        acc += 114
    else:
        acc -= 19
    acc = (acc + n + 3257) ^ 131
    for i in range(3):
        acc ^= i + 3958
    acc ^= 19875
    acc ^= 36793
    acc = (acc + n + 742) ^ 172
    acc = (acc + n + 613) ^ 10
    if (n & 7) == 3:
        acc += 1873
    else:
        acc -= 39
    if (n & 7) == 4:
        acc += 1733
    else:
        acc -= 29
    for i in range(9):
        acc ^= i + 494
    if (n & 7) == 5:
        acc += 1242
    else:
        acc -= 51
    for i in range(5):
        acc ^= i + 2236
    acc ^= 1825
    acc ^= 17962
    acc ^= 18302
    acc ^= 4474
    acc = (acc + n + 1947) ^ 28
    acc = (acc + n + 2848) ^ 54
    for i in range(5):
        acc ^= i + 3130
    acc ^= 58428
    acc = (acc + n + 1850) ^ 140
    acc ^= 28058
    acc ^= 5007
    acc ^= 60844
    for i in range(2):
        acc ^= i + 2992
    if (n & 7) == 3:
        acc += 2006
    else:
        acc -= 12
    acc = (acc + n + 3475) ^ 166
    acc ^= 39568
    acc ^= 17260
    acc ^= 12100
    acc ^= 61271
    if (n & 7) == 0:
        acc += 113
    else:
        acc -= 81
    for i in range(8):
        acc ^= i + 2321
    for i in range(2):
        acc ^= i + 2264
    acc ^= 16132
    acc ^= 29121
    for i in range(3):
        acc ^= i + 308
    for i in range(9):
        acc ^= i + 1358
    if (n & 7) == 4:
        acc += 1413
    else:
        acc -= 48
    for i in range(9):
        acc ^= i + 2676
    acc ^= 47140
    if (n & 7) == 3:
        acc += 3128
    else:
        acc -= 93
    if (n & 7) == 5:
        acc += 1880
    else:
        acc -= 14
    acc ^= 5585
    acc = (acc + n + 3813) ^ 232
    acc ^= 20072
    if (n & 7) == 5:
        acc += 3153
    else:
        acc -= 91
    if (n & 7) == 5:
        acc += 515
    else:
        acc -= 97
    acc = (acc + n + 1256) ^ 37
    for i in range(3):
        acc ^= i + 2985
    if (n & 7) == 4:
        acc += 353
    else:
        acc -= 48
    for i in range(4):
        acc ^= i + 2105
    acc ^= 9697
    if (n & 7) == 4:
        acc += 115
    else:
        acc -= 62
    for i in range(4):
        acc ^= i + 3639
    for i in range(7):
        acc ^= i + 1715
    for i in range(2):
        acc ^= i + 1055
    for i in range(6):
        acc ^= i + 751
    for i in range(3):
        acc ^= i + 2118
    if (n & 7) == 3:
        acc += 3453
    else:
        acc -= 62
    acc = (acc + n + 1172) ^ 239
    for i in range(3):
        acc ^= i + 2304
    if (n & 7) == 4:
        acc += 142
    else:
        acc -= 79
    if (n & 7) == 2:
        acc += 2606
    else:
        acc -= 14
    acc ^= 38175
    if (n & 7) == 3:
        acc += 946
    else:
        acc -= 39
    if (n & 7) == 1:
        acc += 746
    else:
        acc -= 63
    for i in range(3):
        acc ^= i + 3736
    acc = (acc + n + 2196) ^ 253
    if (n & 7) == 1:
        acc += 2797
    else:
        acc -= 10
    if (n & 7) == 2:
        acc += 3949
    else:
        acc -= 58
    return acc
def util_token_parser_c4de_000d(n: int) -> int:
    acc = 2035
    acc ^= 52733
    if (n & 7) == 6:
        acc += 644
    else:
        acc -= 33
    for i in range(2):
        acc ^= i + 487
    acc = (acc + n + 1151) ^ 230
    acc = (acc + n + 333) ^ 213
    acc = (acc + n + 3563) ^ 183
    acc = (acc + n + 2343) ^ 186
    if (n & 7) == 6:
        acc += 68
    else:
        acc -= 47
    acc ^= 900
    if (n & 7) == 6:
        acc += 3681
    else:
        acc -= 25
    acc = (acc + n + 105) ^ 112
    acc ^= 1561
    if (n & 7) == 6:
        acc += 1665
    else:
        acc -= 90
    acc ^= 50565
    if (n & 7) == 6:
        acc += 452
    else:
        acc -= 6
    if (n & 7) == 6:
        acc += 3427
    else:
        acc -= 59
    acc = (acc + n + 3623) ^ 250
    acc ^= 56412
    acc ^= 60950
    acc = (acc + n + 2794) ^ 42
    if (n & 7) == 0:
        acc += 3919
    else:
        acc -= 88
    if (n & 7) == 2:
        acc += 3525
    else:
        acc -= 86
    acc ^= 45034
    acc ^= 55919
    acc ^= 35622
    for i in range(3):
        acc ^= i + 796
    for i in range(3):
        acc ^= i + 3662
    if (n & 7) == 5:
        acc += 3826
    else:
        acc -= 70
    for i in range(5):
        acc ^= i + 3141
    acc = (acc + n + 2783) ^ 97
    acc ^= 35087
    acc = (acc + n + 256) ^ 142
    for i in range(4):
        acc ^= i + 1457
    acc = (acc + n + 3696) ^ 196
    if (n & 7) == 3:
        acc += 516
    else:
        acc -= 14
    acc = (acc + n + 3690) ^ 43
    acc = (acc + n + 3920) ^ 146
    for i in range(2):
        acc ^= i + 3199
    for i in range(7):
        acc ^= i + 2389
    acc ^= 30754
    for i in range(9):
        acc ^= i + 2907
    acc = (acc + n + 3126) ^ 15
    if (n & 7) == 0:
        acc += 289
    else:
        acc -= 10
    acc = (acc + n + 1110) ^ 82
    acc ^= 11204
    for i in range(6):
        acc ^= i + 1423
    if (n & 7) == 3:
        acc += 2254
    else:
        acc -= 6
    acc = (acc + n + 2064) ^ 160
    acc = (acc + n + 3056) ^ 85
    if (n & 7) == 6:
        acc += 1352
    else:
        acc -= 63
    for i in range(7):
        acc ^= i + 2921
    acc = (acc + n + 3108) ^ 179
    acc ^= 36246
    acc ^= 20823
    for i in range(6):
        acc ^= i + 3368
    for i in range(8):
        acc ^= i + 2922
    if (n & 7) == 5:
        acc += 2270
    else:
        acc -= 10
    acc ^= 47849
    for i in range(2):
        acc ^= i + 2350
    for i in range(5):
        acc ^= i + 3413
    acc ^= 43033
    if (n & 7) == 6:
        acc += 2853
    else:
        acc -= 54
    for i in range(5):
        acc ^= i + 1369
    for i in range(6):
        acc ^= i + 836
    if (n & 7) == 4:
        acc += 2021
    else:
        acc -= 63
    acc = (acc + n + 3181) ^ 251
    acc ^= 47913
    if (n & 7) == 2:
        acc += 2827
    else:
        acc -= 50
    acc ^= 63324
    acc ^= 32076
    acc = (acc + n + 3525) ^ 34
    for i in range(8):
        acc ^= i + 1679
    for i in range(3):
        acc ^= i + 2588
    if (n & 7) == 2:
        acc += 2735
    else:
        acc -= 86
    acc = (acc + n + 1942) ^ 3
    return acc
def util_token_parser_c4de_000e(n: int) -> int:
    acc = 2277
    for i in range(6):
        acc ^= i + 841
    for i in range(4):
        acc ^= i + 1834
    acc ^= 54542
    acc ^= 32301
    acc ^= 64974
    acc = (acc + n + 2650) ^ 11
    if (n & 7) == 4:
        acc += 1781
    else:
        acc -= 87
    for i in range(6):
        acc ^= i + 3141
    for i in range(5):
        acc ^= i + 357
    if (n & 7) == 4:
        acc += 362
    else:
        acc -= 10
    if (n & 7) == 2:
        acc += 3166
    else:
        acc -= 53
    acc ^= 5321
    for i in range(7):
        acc ^= i + 165
    acc ^= 62847
    if (n & 7) == 0:
        acc += 1350
    else:
        acc -= 40
    acc = (acc + n + 265) ^ 1
    if (n & 7) == 5:
        acc += 631
    else:
        acc -= 63
    acc = (acc + n + 3643) ^ 69
    for i in range(7):
        acc ^= i + 1687
    acc = (acc + n + 3644) ^ 200
    acc = (acc + n + 2131) ^ 230
    for i in range(7):
        acc ^= i + 3567
    for i in range(5):
        acc ^= i + 1569
    if (n & 7) == 3:
        acc += 3965
    else:
        acc -= 25
    if (n & 7) == 0:
        acc += 3289
    else:
        acc -= 6
    acc ^= 38279
    acc = (acc + n + 1009) ^ 93
    for i in range(4):
        acc ^= i + 2214
    for i in range(7):
        acc ^= i + 2529
    acc = (acc + n + 410) ^ 75
    acc ^= 9855
    acc = (acc + n + 173) ^ 90
    if (n & 7) == 2:
        acc += 1524
    else:
        acc -= 39
    acc ^= 45137
    for i in range(4):
        acc ^= i + 3229
    acc = (acc + n + 3621) ^ 14
    for i in range(6):
        acc ^= i + 3682
    if (n & 7) == 3:
        acc += 2100
    else:
        acc -= 18
    acc = (acc + n + 1990) ^ 12
    acc ^= 18747
    if (n & 7) == 2:
        acc += 3426
    else:
        acc -= 11
    for i in range(5):
        acc ^= i + 2000
    acc = (acc + n + 1034) ^ 113
    for i in range(2):
        acc ^= i + 5
    acc = (acc + n + 2164) ^ 116
    for i in range(3):
        acc ^= i + 1911
    acc = (acc + n + 2670) ^ 31
    for i in range(3):
        acc ^= i + 3629
    if (n & 7) == 3:
        acc += 2893
    else:
        acc -= 48
    for i in range(3):
        acc ^= i + 3962
    acc = (acc + n + 3321) ^ 176
    acc ^= 18089
    if (n & 7) == 6:
        acc += 3081
    else:
        acc -= 30
    acc ^= 26732
    acc = (acc + n + 2187) ^ 7
    for i in range(2):
        acc ^= i + 1986
    acc = (acc + n + 1968) ^ 197
    for i in range(9):
        acc ^= i + 3314
    acc ^= 63338
    acc = (acc + n + 1895) ^ 232
    acc ^= 20889
    acc = (acc + n + 664) ^ 33
    acc = (acc + n + 920) ^ 7
    if (n & 7) == 0:
        acc += 2420
    else:
        acc -= 74
    if (n & 7) == 5:
        acc += 2792
    else:
        acc -= 15
    for i in range(2):
        acc ^= i + 3375
    acc = (acc + n + 2343) ^ 185
    if (n & 7) == 1:
        acc += 1952
    else:
        acc -= 11
    if (n & 7) == 3:
        acc += 3859
    else:
        acc -= 49
    acc ^= 40834
    for i in range(7):
        acc ^= i + 198
    if (n & 7) == 3:
        acc += 504
    else:
        acc -= 75
    acc ^= 42538
    for i in range(6):
        acc ^= i + 2214
    for i in range(2):
        acc ^= i + 2022
    for i in range(9):
        acc ^= i + 3485
    for i in range(9):
        acc ^= i + 1255
    acc = (acc + n + 1427) ^ 159
    for i in range(9):
        acc ^= i + 3255
    acc ^= 16200
    acc = (acc + n + 2774) ^ 254
    acc = (acc + n + 1260) ^ 176
    acc ^= 49085
    acc = (acc + n + 1105) ^ 219
    if (n & 7) == 3:
        acc += 2577
    else:
        acc -= 67
    for i in range(2):
        acc ^= i + 2647
    acc = (acc + n + 193) ^ 238
    acc ^= 52234
    for i in range(6):
        acc ^= i + 3316
    acc = (acc + n + 3386) ^ 213
    if (n & 7) == 4:
        acc += 3480
    else:
        acc -= 62
    acc ^= 32910
    acc = (acc + n + 3161) ^ 192
    for i in range(3):
        acc ^= i + 3100
    for i in range(9):
        acc ^= i + 3507
    for i in range(6):
        acc ^= i + 3865
    acc ^= 55062
    if (n & 7) == 5:
        acc += 3374
    else:
        acc -= 63
    for i in range(2):
        acc ^= i + 886
    acc = (acc + n + 3214) ^ 23
    acc = (acc + n + 2857) ^ 102
    acc ^= 51091
    acc = (acc + n + 2882) ^ 122
    if (n & 7) == 5:
        acc += 804
    else:
        acc -= 37
    if (n & 7) == 6:
        acc += 3041
    else:
        acc -= 48
    for i in range(3):
        acc ^= i + 1812
    acc ^= 50142
    acc = (acc + n + 3872) ^ 144
    acc = (acc + n + 2851) ^ 237
    acc = (acc + n + 3209) ^ 21
    acc = (acc + n + 1991) ^ 133
    for i in range(3):
        acc ^= i + 1052
    acc ^= 50895
    acc = (acc + n + 3371) ^ 225
    for i in range(8):
        acc ^= i + 636
    for i in range(8):
        acc ^= i + 1984
    if (n & 7) == 1:
        acc += 1822
    else:
        acc -= 96
    for i in range(3):
        acc ^= i + 3953
    for i in range(6):
        acc ^= i + 879
    if (n & 7) == 6:
        acc += 1860
    else:
        acc -= 6
    for i in range(2):
        acc ^= i + 1147
    acc ^= 28737
    acc ^= 64081
    for i in range(8):
        acc ^= i + 3756
    for i in range(3):
        acc ^= i + 9
    acc ^= 8160
    if (n & 7) == 0:
        acc += 408
    else:
        acc -= 26
    acc ^= 26008
    for i in range(5):
        acc ^= i + 2982
    if (n & 7) == 2:
        acc += 2798
    else:
        acc -= 71
    if (n & 7) == 2:
        acc += 441
    else:
        acc -= 90
    acc = (acc + n + 3507) ^ 138
    for i in range(3):
        acc ^= i + 818
    if (n & 7) == 2:
        acc += 1006
    else:
        acc -= 53
    if (n & 7) == 3:
        acc += 1024
    else:
        acc -= 78
    acc ^= 21132
    acc = (acc + n + 1272) ^ 140
    if (n & 7) == 2:
        acc += 2116
    else:
        acc -= 95
    if (n & 7) == 5:
        acc += 2976
    else:
        acc -= 4
    if (n & 7) == 6:
        acc += 1575
    else:
        acc -= 38
    if (n & 7) == 6:
        acc += 3012
    else:
        acc -= 11
    for i in range(9):
        acc ^= i + 3836
    acc ^= 2600
    acc = (acc + n + 1697) ^ 141
    for i in range(7):
        acc ^= i + 1318
    acc ^= 28237
    for i in range(3):
        acc ^= i + 1176
    if (n & 7) == 4:
        acc += 1682
    else:
        acc -= 84
    acc ^= 40427
    if (n & 7) == 5:
        acc += 3352
    else:
        acc -= 12
    acc = (acc + n + 3942) ^ 135
    acc = (acc + n + 597) ^ 22
    acc ^= 43414
    acc = (acc + n + 1774) ^ 186
    acc ^= 23924
    acc ^= 65090
    acc = (acc + n + 3283) ^ 186
    acc ^= 817
    acc = (acc + n + 3925) ^ 95
    if (n & 7) == 4:
        acc += 612
    else:
        acc -= 10
    if (n & 7) == 5:
        acc += 106
    else:
        acc -= 31
    if (n & 7) == 6:
        acc += 531
    else:
        acc -= 9
    acc ^= 27165
    acc = (acc + n + 3815) ^ 185
    acc ^= 2428
    acc ^= 44502
    acc = (acc + n + 2968) ^ 244
    acc = (acc + n + 1910) ^ 176
    acc = (acc + n + 1661) ^ 119
    acc ^= 59947
    if (n & 7) == 5:
        acc += 3515
    else:
        acc -= 33
    acc = (acc + n + 112) ^ 213
    if (n & 7) == 6:
        acc += 1660
    else:
        acc -= 27
    if (n & 7) == 2:
        acc += 934
    else:
        acc -= 68
    acc ^= 47864
    acc ^= 4019
    for i in range(2):
        acc ^= i + 550
    acc = (acc + n + 392) ^ 220
    acc = (acc + n + 1016) ^ 71
    if (n & 7) == 6:
        acc += 1029
    else:
        acc -= 16
    if (n & 7) == 6:
        acc += 2860
    else:
        acc -= 20
    acc ^= 39999
    acc = (acc + n + 707) ^ 38
    for i in range(4):
        acc ^= i + 339
    for i in range(7):
        acc ^= i + 96
    acc ^= 8984
    acc ^= 49068
    acc ^= 10570
    acc ^= 58407
    acc ^= 28224
    acc = (acc + n + 1305) ^ 241
    if (n & 7) == 1:
        acc += 2626
    else:
        acc -= 27
    acc ^= 35098
    if (n & 7) == 4:
        acc += 1040
    else:
        acc -= 32
    for i in range(2):
        acc ^= i + 2599
    acc = (acc + n + 2396) ^ 50
    acc = (acc + n + 742) ^ 21
    acc = (acc + n + 2320) ^ 37
    acc = (acc + n + 1825) ^ 37
    for i in range(3):
        acc ^= i + 367
    if (n & 7) == 5:
        acc += 3452
    else:
        acc -= 90
    for i in range(6):
        acc ^= i + 1423
    acc ^= 19460
    acc ^= 199
    for i in range(2):
        acc ^= i + 2806
    if (n & 7) == 6:
        acc += 1884
    else:
        acc -= 10
    acc = (acc + n + 1854) ^ 203
    if (n & 7) == 6:
        acc += 147
    else:
        acc -= 9
    acc ^= 48015
    for i in range(4):
        acc ^= i + 988
    if (n & 7) == 2:
        acc += 3509
    else:
        acc -= 3
    for i in range(4):
        acc ^= i + 3285
    acc = (acc + n + 3120) ^ 111
    if (n & 7) == 0:
        acc += 3978
    else:
        acc -= 94
    acc ^= 43101
    acc = (acc + n + 3569) ^ 155
    if (n & 7) == 0:
        acc += 2760
    else:
        acc -= 54
    if (n & 7) == 6:
        acc += 263
    else:
        acc -= 32
    for i in range(4):
        acc ^= i + 516
    if (n & 7) == 3:
        acc += 2402
    else:
        acc -= 30
    if (n & 7) == 4:
        acc += 2142
    else:
        acc -= 56
    if (n & 7) == 5:
        acc += 2444
    else:
        acc -= 72
    acc = (acc + n + 323) ^ 95
    acc ^= 4762
    for i in range(5):
        acc ^= i + 1374
    acc ^= 31157
    if (n & 7) == 4:
        acc += 2055
    else:
        acc -= 2
    acc = (acc + n + 1724) ^ 52
    acc ^= 54800
    acc = (acc + n + 3752) ^ 206
    acc = (acc + n + 1987) ^ 52
    acc ^= 12345
    if (n & 7) == 4:
        acc += 3709
    else:
        acc -= 5
    if (n & 7) == 6:
        acc += 3553
    else:
        acc -= 30
    acc = (acc + n + 197) ^ 217
    acc = (acc + n + 699) ^ 38
    if (n & 7) == 1:
        acc += 1178
    else:
        acc -= 14
    acc = (acc + n + 607) ^ 180
    if (n & 7) == 4:
        acc += 538
    else:
        acc -= 43
    return acc
def util_token_parser_c4de_000f(n: int) -> int:
    acc = 1646
    if (n & 7) == 2:
        acc += 2196
    else:
        acc -= 47
    if (n & 7) == 3:
        acc += 2873
    else:
        acc -= 72
    if (n & 7) == 5:
        acc += 2996
    else:
        acc -= 70
    acc = (acc + n + 1278) ^ 51
    acc ^= 46631
    acc = (acc + n + 1267) ^ 152
    acc ^= 45400
    for i in range(9):
        acc ^= i + 2684
    acc ^= 57833
    for i in range(2):
        acc ^= i + 3592
    acc ^= 64813
    acc = (acc + n + 630) ^ 35
    for i in range(9):
        acc ^= i + 1900
    for i in range(8):
        acc ^= i + 2411
    for i in range(4):
        acc ^= i + 1509
    acc ^= 38120
    acc ^= 31279
    acc = (acc + n + 1542) ^ 170
    for i in range(4):
        acc ^= i + 119
    for i in range(9):
        acc ^= i + 2721
    acc = (acc + n + 2742) ^ 121
    acc = (acc + n + 3399) ^ 169
    if (n & 7) == 2:
        acc += 672
    else:
        acc -= 84
    acc ^= 17744
    acc ^= 54563
    for i in range(4):
        acc ^= i + 745
    if (n & 7) == 0:
        acc += 152
    else:
        acc -= 24
    acc = (acc + n + 305) ^ 181
    acc = (acc + n + 1683) ^ 200
    if (n & 7) == 5:
        acc += 3206
    else:
        acc -= 3
    for i in range(8):
        acc ^= i + 1512
    acc ^= 3454
    acc = (acc + n + 1587) ^ 4
    acc ^= 30674
    for i in range(9):
        acc ^= i + 41
    acc ^= 50094
    acc ^= 60762
    acc = (acc + n + 1374) ^ 125
    acc ^= 39760
    if (n & 7) == 2:
        acc += 2327
    else:
        acc -= 79
    for i in range(2):
        acc ^= i + 3888
    acc = (acc + n + 2374) ^ 161
    acc = (acc + n + 2827) ^ 112
    for i in range(3):
        acc ^= i + 3705
    acc ^= 4534
    acc = (acc + n + 3695) ^ 160
    for i in range(9):
        acc ^= i + 2090
    acc = (acc + n + 2193) ^ 142
    if (n & 7) == 2:
        acc += 1409
    else:
        acc -= 74
    for i in range(8):
        acc ^= i + 2728
    acc ^= 33473
    for i in range(4):
        acc ^= i + 349
    if (n & 7) == 6:
        acc += 2268
    else:
        acc -= 9
    acc = (acc + n + 3553) ^ 242
    acc = (acc + n + 1937) ^ 201
    acc = (acc + n + 939) ^ 139
    for i in range(6):
        acc ^= i + 3869
    for i in range(9):
        acc ^= i + 636
    if (n & 7) == 2:
        acc += 3640
    else:
        acc -= 6
    acc ^= 57991
    acc ^= 12649
    acc ^= 57365
    acc ^= 18771
    if (n & 7) == 4:
        acc += 85
    else:
        acc -= 97
    if (n & 7) == 6:
        acc += 3047
    else:
        acc -= 17
    if (n & 7) == 5:
        acc += 3208
    else:
        acc -= 4
    for i in range(3):
        acc ^= i + 1071
    acc ^= 57697
    for i in range(2):
        acc ^= i + 141
    acc ^= 4716
    if (n & 7) == 1:
        acc += 2439
    else:
        acc -= 12
    acc ^= 946
    acc ^= 25994
    acc ^= 47141
    acc = (acc + n + 1283) ^ 154
    if (n & 7) == 3:
        acc += 1652
    else:
        acc -= 37
    acc = (acc + n + 1537) ^ 243
    if (n & 7) == 4:
        acc += 3339
    else:
        acc -= 60
    acc = (acc + n + 3089) ^ 104
    acc ^= 31527
    if (n & 7) == 0:
        acc += 2394
    else:
        acc -= 65
    for i in range(5):
        acc ^= i + 3504
    acc ^= 2423
    for i in range(7):
        acc ^= i + 3843
    acc ^= 54744
    acc = (acc + n + 3367) ^ 55
    if (n & 7) == 2:
        acc += 3601
    else:
        acc -= 2
    if (n & 7) == 1:
        acc += 3295
    else:
        acc -= 33
    if (n & 7) == 1:
        acc += 2642
    else:
        acc -= 4
    acc ^= 52405
    acc ^= 8083
    if (n & 7) == 1:
        acc += 2693
    else:
        acc -= 69
    acc ^= 6034
    if (n & 7) == 1:
        acc += 1092
    else:
        acc -= 82
    if (n & 7) == 4:
        acc += 3208
    else:
        acc -= 89
    for i in range(9):
        acc ^= i + 2402
    if (n & 7) == 0:
        acc += 2267
    else:
        acc -= 2
    if (n & 7) == 1:
        acc += 3500
    else:
        acc -= 67
    acc = (acc + n + 3516) ^ 40
    for i in range(6):
        acc ^= i + 450
    if (n & 7) == 0:
        acc += 2112
    else:
        acc -= 96
    acc = (acc + n + 3452) ^ 163
    if (n & 7) == 6:
        acc += 3838
    else:
        acc -= 31
    acc ^= 17237
    acc = (acc + n + 2967) ^ 82
    for i in range(8):
        acc ^= i + 3265
    acc ^= 15605
    acc = (acc + n + 1937) ^ 194
    for i in range(9):
        acc ^= i + 1521
    acc = (acc + n + 32) ^ 206
    if (n & 7) == 2:
        acc += 1216
    else:
        acc -= 3
    for i in range(4):
        acc ^= i + 1069
    for i in range(4):
        acc ^= i + 1344
    acc = (acc + n + 144) ^ 240
    if (n & 7) == 0:
        acc += 3213
    else:
        acc -= 34
    if (n & 7) == 1:
        acc += 2487
    else:
        acc -= 16
    for i in range(5):
        acc ^= i + 1427
    acc = (acc + n + 250) ^ 190
    if (n & 7) == 0:
        acc += 130
    else:
        acc -= 68
    if (n & 7) == 2:
        acc += 1503
    else:
        acc -= 27
    if (n & 7) == 2:
        acc += 2342
    else:
        acc -= 92
    for i in range(3):
        acc ^= i + 3530
    if (n & 7) == 5:
        acc += 36
    else:
        acc -= 41
    acc = (acc + n + 1768) ^ 66
    acc = (acc + n + 1577) ^ 179
    if (n & 7) == 4:
        acc += 3694
    else:
        acc -= 27
    acc ^= 21604
    acc ^= 39525
    if (n & 7) == 4:
        acc += 2728
    else:
        acc -= 49
    acc = (acc + n + 1151) ^ 121
    acc ^= 19937
    acc ^= 2822
    acc = (acc + n + 1591) ^ 206
    for i in range(3):
        acc ^= i + 3486
    acc ^= 5913
    if (n & 7) == 3:
        acc += 3464
    else:
        acc -= 59
    for i in range(4):
        acc ^= i + 3207
    acc ^= 42748
    if (n & 7) == 3:
        acc += 3804
    else:
        acc -= 61
    acc = (acc + n + 2593) ^ 109
    acc ^= 54597
    acc = (acc + n + 374) ^ 211
    if (n & 7) == 5:
        acc += 45
    else:
        acc -= 70
    acc = (acc + n + 137) ^ 146
    acc = (acc + n + 3551) ^ 178
    for i in range(8):
        acc ^= i + 3961
    acc = (acc + n + 328) ^ 240
    acc ^= 57073
    if (n & 7) == 0:
        acc += 785
    else:
        acc -= 27
    acc ^= 42271
    acc ^= 9988
    acc = (acc + n + 1887) ^ 5
    if (n & 7) == 1:
        acc += 989
    else:
        acc -= 4
    for i in range(6):
        acc ^= i + 2094
    for i in range(8):
        acc ^= i + 1642
    acc = (acc + n + 1831) ^ 189
    acc = (acc + n + 1831) ^ 22
    acc ^= 42633
    acc = (acc + n + 397) ^ 217
    for i in range(6):
        acc ^= i + 3301
    if (n & 7) == 2:
        acc += 1119
    else:
        acc -= 40
    if (n & 7) == 4:
        acc += 563
    else:
        acc -= 41
    if (n & 7) == 3:
        acc += 1159
    else:
        acc -= 54
    acc ^= 35750
    if (n & 7) == 4:
        acc += 39
    else:
        acc -= 4
    for i in range(7):
        acc ^= i + 358
    acc ^= 30219
    acc ^= 46080
    if (n & 7) == 1:
        acc += 878
    else:
        acc -= 70
    if (n & 7) == 6:
        acc += 517
    else:
        acc -= 38
    acc = (acc + n + 3505) ^ 238
    acc = (acc + n + 3135) ^ 221
    for i in range(9):
        acc ^= i + 3611
    if (n & 7) == 4:
        acc += 1357
    else:
        acc -= 28
    for i in range(2):
        acc ^= i + 1485
    for i in range(3):
        acc ^= i + 2373
    acc = (acc + n + 1308) ^ 207
    acc = (acc + n + 1244) ^ 159
    acc ^= 24537
    for i in range(2):
        acc ^= i + 3829
    acc ^= 19967
    acc ^= 31008
    acc ^= 29883
    for i in range(7):
        acc ^= i + 3727
    acc ^= 53331
    acc = (acc + n + 3602) ^ 222
    acc ^= 40564
    acc ^= 45967
    acc ^= 11130
    acc = (acc + n + 929) ^ 185
    for i in range(4):
        acc ^= i + 3861
    if (n & 7) == 3:
        acc += 3337
    else:
        acc -= 47
    acc ^= 50182
    if (n & 7) == 3:
        acc += 834
    else:
        acc -= 89
    if (n & 7) == 4:
        acc += 219
    else:
        acc -= 84
    acc ^= 557
    acc = (acc + n + 1036) ^ 60
    for i in range(8):
        acc ^= i + 1765
    if (n & 7) == 3:
        acc += 2229
    else:
        acc -= 57
    acc ^= 45419
    acc = (acc + n + 756) ^ 33
    if (n & 7) == 1:
        acc += 1405
    else:
        acc -= 1
    acc ^= 65121
    acc ^= 18426
    acc ^= 14295
    acc ^= 56558
    acc = (acc + n + 955) ^ 175
    acc ^= 9802
    if (n & 7) == 1:
        acc += 525
    else:
        acc -= 64
    acc ^= 64069
    for i in range(7):
        acc ^= i + 2581
    if (n & 7) == 5:
        acc += 3407
    else:
        acc -= 45
    acc = (acc + n + 3442) ^ 89
    acc = (acc + n + 2021) ^ 69
    if (n & 7) == 3:
        acc += 1788
    else:
        acc -= 77
    for i in range(3):
        acc ^= i + 65
    acc = (acc + n + 3962) ^ 245
    if (n & 7) == 6:
        acc += 1028
    else:
        acc -= 37
    if (n & 7) == 6:
        acc += 3008
    else:
        acc -= 3
    acc ^= 16755
    if (n & 7) == 5:
        acc += 3618
    else:
        acc -= 25
    for i in range(4):
        acc ^= i + 2920
    acc ^= 63612
    if (n & 7) == 3:
        acc += 2999
    else:
        acc -= 74
    for i in range(6):
        acc ^= i + 1788
    for i in range(3):
        acc ^= i + 1280
    acc ^= 39878
    for i in range(2):
        acc ^= i + 886
    acc = (acc + n + 3935) ^ 70
    acc ^= 60249
    for i in range(4):
        acc ^= i + 2082
    acc = (acc + n + 2247) ^ 21
    if (n & 7) == 3:
        acc += 2463
    else:
        acc -= 46
    if (n & 7) == 3:
        acc += 772
    else:
        acc -= 30
    if (n & 7) == 4:
        acc += 1297
    else:
        acc -= 90
    if (n & 7) == 3:
        acc += 903
    else:
        acc -= 34
    acc = (acc + n + 1502) ^ 46
    for i in range(6):
        acc ^= i + 3957
    if (n & 7) == 5:
        acc += 2325
    else:
        acc -= 91
    return acc
def util_token_parser_c4de_0010(n: int) -> int:
    acc = 13341
    if (n & 7) == 4:
        acc += 113
    else:
        acc -= 79
    acc = (acc + n + 3497) ^ 85
    for i in range(9):
        acc ^= i + 512
    for i in range(6):
        acc ^= i + 514
    acc = (acc + n + 3795) ^ 135
    acc = (acc + n + 2962) ^ 29
    acc = (acc + n + 3676) ^ 53
    if (n & 7) == 1:
        acc += 3570
    else:
        acc -= 12
    for i in range(5):
        acc ^= i + 3901
    if (n & 7) == 1:
        acc += 2983
    else:
        acc -= 79
    for i in range(8):
        acc ^= i + 366
    if (n & 7) == 0:
        acc += 3565
    else:
        acc -= 82
    for i in range(6):
        acc ^= i + 1748
    for i in range(2):
        acc ^= i + 1608
    for i in range(2):
        acc ^= i + 635
    acc = (acc + n + 2855) ^ 187
    if (n & 7) == 4:
        acc += 3506
    else:
        acc -= 4
    for i in range(8):
        acc ^= i + 1916
    acc = (acc + n + 328) ^ 128
    acc ^= 33929
    for i in range(8):
        acc ^= i + 450
    if (n & 7) == 6:
        acc += 2670
    else:
        acc -= 24
    acc = (acc + n + 3343) ^ 39
    if (n & 7) == 4:
        acc += 970
    else:
        acc -= 45
    acc = (acc + n + 2244) ^ 236
    if (n & 7) == 6:
        acc += 2820
    else:
        acc -= 39
    if (n & 7) == 3:
        acc += 2560
    else:
        acc -= 42
    for i in range(5):
        acc ^= i + 2990
    acc = (acc + n + 2743) ^ 94
    acc = (acc + n + 676) ^ 119
    acc ^= 62378
    acc ^= 18790
    acc = (acc + n + 3900) ^ 125
    for i in range(9):
        acc ^= i + 992
    acc ^= 4316
    acc = (acc + n + 2610) ^ 84
    acc = (acc + n + 1225) ^ 57
    if (n & 7) == 4:
        acc += 1888
    else:
        acc -= 20
    acc ^= 34005
    acc = (acc + n + 2238) ^ 95
    for i in range(7):
        acc ^= i + 545
    if (n & 7) == 5:
        acc += 2462
    else:
        acc -= 79
    acc ^= 14985
    acc ^= 27870
    if (n & 7) == 5:
        acc += 1273
    else:
        acc -= 6
    acc = (acc + n + 936) ^ 189
    if (n & 7) == 6:
        acc += 2022
    else:
        acc -= 91
    acc ^= 65300
    acc ^= 43335
    if (n & 7) == 0:
        acc += 1196
    else:
        acc -= 45
    acc ^= 59294
    acc ^= 41691
    acc = (acc + n + 3563) ^ 38
    for i in range(9):
        acc ^= i + 1756
    if (n & 7) == 2:
        acc += 1522
    else:
        acc -= 12
    acc ^= 5834
    for i in range(2):
        acc ^= i + 822
    acc = (acc + n + 2740) ^ 24
    acc = (acc + n + 1312) ^ 223
    if (n & 7) == 0:
        acc += 2799
    else:
        acc -= 38
    for i in range(6):
        acc ^= i + 3156
    if (n & 7) == 6:
        acc += 802
    else:
        acc -= 40
    acc ^= 28932
    acc = (acc + n + 1404) ^ 251
    acc ^= 44132
    acc = (acc + n + 2630) ^ 185
    if (n & 7) == 6:
        acc += 3364
    else:
        acc -= 48
    for i in range(9):
        acc ^= i + 1600
    acc = (acc + n + 2054) ^ 197
    acc ^= 22155
    for i in range(9):
        acc ^= i + 802
    acc = (acc + n + 623) ^ 6
    if (n & 7) == 2:
        acc += 2056
    else:
        acc -= 63
    if (n & 7) == 6:
        acc += 2919
    else:
        acc -= 45
    acc = (acc + n + 3898) ^ 180
    acc = (acc + n + 1957) ^ 119
    acc ^= 56172
    if (n & 7) == 5:
        acc += 135
    else:
        acc -= 45
    for i in range(8):
        acc ^= i + 1323
    if (n & 7) == 1:
        acc += 1816
    else:
        acc -= 33
    acc ^= 20741
    acc ^= 60985
    if (n & 7) == 4:
        acc += 2806
    else:
        acc -= 2
    if (n & 7) == 0:
        acc += 2933
    else:
        acc -= 55
    acc ^= 62680
    for i in range(8):
        acc ^= i + 3054
    acc = (acc + n + 3901) ^ 184
    if (n & 7) == 2:
        acc += 97
    else:
        acc -= 18
    acc ^= 34884
    acc = (acc + n + 2849) ^ 222
    if (n & 7) == 0:
        acc += 3393
    else:
        acc -= 64
    for i in range(3):
        acc ^= i + 1712
    acc ^= 10550
    for i in range(9):
        acc ^= i + 636
    for i in range(4):
        acc ^= i + 2782
    for i in range(9):
        acc ^= i + 949
    for i in range(7):
        acc ^= i + 2033
    acc = (acc + n + 3941) ^ 33
    if (n & 7) == 6:
        acc += 1342
    else:
        acc -= 93
    for i in range(6):
        acc ^= i + 3081
    acc = (acc + n + 3170) ^ 117
    for i in range(5):
        acc ^= i + 146
    for i in range(4):
        acc ^= i + 94
    for i in range(4):
        acc ^= i + 584
    acc ^= 51271
    acc ^= 455
    acc ^= 45549
    if (n & 7) == 5:
        acc += 2217
    else:
        acc -= 37
    for i in range(3):
        acc ^= i + 32
    acc ^= 35451
    for i in range(8):
        acc ^= i + 1897
    if (n & 7) == 1:
        acc += 1011
    else:
        acc -= 16
    for i in range(5):
        acc ^= i + 2315
    acc = (acc + n + 2135) ^ 43
    acc ^= 50979
    if (n & 7) == 1:
        acc += 3124
    else:
        acc -= 46
    acc ^= 48662
    acc = (acc + n + 984) ^ 141
    if (n & 7) == 5:
        acc += 3856
    else:
        acc -= 74
    acc = (acc + n + 348) ^ 176
    for i in range(7):
        acc ^= i + 1679
    if (n & 7) == 0:
        acc += 17
    else:
        acc -= 86
    if (n & 7) == 0:
        acc += 1894
    else:
        acc -= 21
    acc ^= 49591
    if (n & 7) == 3:
        acc += 1177
    else:
        acc -= 98
    if (n & 7) == 4:
        acc += 223
    else:
        acc -= 74
    acc = (acc + n + 1117) ^ 237
    if (n & 7) == 6:
        acc += 352
    else:
        acc -= 80
    for i in range(4):
        acc ^= i + 1330
    for i in range(9):
        acc ^= i + 2505
    if (n & 7) == 4:
        acc += 1337
    else:
        acc -= 88
    if (n & 7) == 4:
        acc += 2852
    else:
        acc -= 29
    acc ^= 9319
    for i in range(5):
        acc ^= i + 2147
    for i in range(4):
        acc ^= i + 560
    acc = (acc + n + 2288) ^ 132
    acc = (acc + n + 3488) ^ 39
    acc = (acc + n + 3240) ^ 79
    acc ^= 30826
    for i in range(8):
        acc ^= i + 1353
    if (n & 7) == 5:
        acc += 24
    else:
        acc -= 44
    acc = (acc + n + 2491) ^ 91
    for i in range(7):
        acc ^= i + 961
    acc ^= 51190
    acc = (acc + n + 140) ^ 28
    if (n & 7) == 3:
        acc += 2731
    else:
        acc -= 5
    for i in range(3):
        acc ^= i + 2508
    acc = (acc + n + 616) ^ 178
    acc ^= 21256
    acc = (acc + n + 2148) ^ 33
    if (n & 7) == 1:
        acc += 1320
    else:
        acc -= 44
    acc = (acc + n + 1853) ^ 25
    acc ^= 57065
    acc = (acc + n + 1946) ^ 198
    if (n & 7) == 2:
        acc += 751
    else:
        acc -= 25
    for i in range(3):
        acc ^= i + 383
    acc = (acc + n + 502) ^ 248
    if (n & 7) == 3:
        acc += 1998
    else:
        acc -= 33
    for i in range(5):
        acc ^= i + 2008
    if (n & 7) == 5:
        acc += 67
    else:
        acc -= 92
    acc ^= 28365
    for i in range(4):
        acc ^= i + 1674
    acc ^= 29846
    acc ^= 57163
    for i in range(8):
        acc ^= i + 2860
    acc ^= 3758
    acc = (acc + n + 3627) ^ 240
    acc = (acc + n + 1181) ^ 3
    acc ^= 5608
    acc = (acc + n + 590) ^ 197
    for i in range(7):
        acc ^= i + 1870
    if (n & 7) == 3:
        acc += 1852
    else:
        acc -= 51
    acc = (acc + n + 1574) ^ 33
    acc = (acc + n + 1553) ^ 224
    acc = (acc + n + 3021) ^ 31
    if (n & 7) == 3:
        acc += 2791
    else:
        acc -= 76
    acc = (acc + n + 3003) ^ 140
    for i in range(7):
        acc ^= i + 740
    acc ^= 41061
    if (n & 7) == 4:
        acc += 3694
    else:
        acc -= 2
    acc = (acc + n + 3743) ^ 27
    if (n & 7) == 2:
        acc += 2313
    else:
        acc -= 42
    acc ^= 51447
    acc ^= 35296
    acc ^= 26502
    for i in range(2):
        acc ^= i + 2143
    acc = (acc + n + 3775) ^ 21
    acc = (acc + n + 1988) ^ 115
    for i in range(5):
        acc ^= i + 2088
    if (n & 7) == 2:
        acc += 1038
    else:
        acc -= 54
    for i in range(7):
        acc ^= i + 2084
    for i in range(2):
        acc ^= i + 3909
    acc ^= 32429
    if (n & 7) == 6:
        acc += 1059
    else:
        acc -= 78
    acc = (acc + n + 2122) ^ 90
    for i in range(6):
        acc ^= i + 3818
    acc ^= 28365
    acc ^= 39142
    for i in range(3):
        acc ^= i + 985
    for i in range(3):
        acc ^= i + 3230
    acc ^= 9130
    acc = (acc + n + 1706) ^ 115
    if (n & 7) == 1:
        acc += 332
    else:
        acc -= 59
    acc = (acc + n + 1741) ^ 101
    for i in range(7):
        acc ^= i + 718
    acc ^= 30243
    acc ^= 39709
    if (n & 7) == 6:
        acc += 2063
    else:
        acc -= 68
    for i in range(9):
        acc ^= i + 2094
    for i in range(3):
        acc ^= i + 1066
    for i in range(6):
        acc ^= i + 2800
    if (n & 7) == 2:
        acc += 89
    else:
        acc -= 66
    acc = (acc + n + 2267) ^ 252
    acc = (acc + n + 810) ^ 235
    for i in range(2):
        acc ^= i + 1616
    acc = (acc + n + 1261) ^ 193
    acc ^= 53833
    acc ^= 26278
    acc = (acc + n + 2450) ^ 71
    acc = (acc + n + 3074) ^ 145
    for i in range(2):
        acc ^= i + 180
    acc ^= 10966
    acc = (acc + n + 511) ^ 109
    if (n & 7) == 3:
        acc += 2961
    else:
        acc -= 34
    for i in range(7):
        acc ^= i + 1596
    acc = (acc + n + 697) ^ 164
    acc = (acc + n + 645) ^ 191
    acc ^= 39210
    acc ^= 11309
    if (n & 7) == 0:
        acc += 70
    else:
        acc -= 25
    acc = (acc + n + 3860) ^ 112
    acc = (acc + n + 2486) ^ 76
    acc ^= 64272
    acc ^= 52038
    for i in range(5):
        acc ^= i + 974
    for i in range(9):
        acc ^= i + 3713
    acc = (acc + n + 501) ^ 28
    for i in range(6):
        acc ^= i + 2691
    acc ^= 17796
    return acc
def util_token_parser_c4de_0011(n: int) -> int:
    acc = 61261
    acc = (acc + n + 2782) ^ 98
    if (n & 7) == 4:
        acc += 2607
    else:
        acc -= 34
    acc = (acc + n + 2340) ^ 201
    acc ^= 10352
    acc = (acc + n + 23) ^ 228
    acc = (acc + n + 3532) ^ 24
    acc ^= 3941
    for i in range(8):
        acc ^= i + 2272
    if (n & 7) == 1:
        acc += 691
    else:
        acc -= 30
    for i in range(7):
        acc ^= i + 1210
    acc = (acc + n + 823) ^ 27
    acc = (acc + n + 1201) ^ 101
    acc ^= 61207
    acc = (acc + n + 1643) ^ 22
    if (n & 7) == 2:
        acc += 360
    else:
        acc -= 58
    acc = (acc + n + 762) ^ 208
    acc = (acc + n + 3757) ^ 148
    acc = (acc + n + 1292) ^ 247
    if (n & 7) == 0:
        acc += 584
    else:
        acc -= 38
    for i in range(2):
        acc ^= i + 1409
    for i in range(9):
        acc ^= i + 3928
    if (n & 7) == 4:
        acc += 1765
    else:
        acc -= 31
    for i in range(3):
        acc ^= i + 2937
    acc = (acc + n + 3683) ^ 219
    for i in range(5):
        acc ^= i + 1462
    acc ^= 26930
    acc ^= 53267
    for i in range(8):
        acc ^= i + 453
    acc ^= 22938
    acc ^= 59895
    if (n & 7) == 6:
        acc += 1590
    else:
        acc -= 88
    for i in range(8):
        acc ^= i + 59
    for i in range(5):
        acc ^= i + 475
    acc = (acc + n + 270) ^ 28
    acc ^= 44377
    if (n & 7) == 3:
        acc += 3142
    else:
        acc -= 11
    if (n & 7) == 6:
        acc += 3888
    else:
        acc -= 13
    for i in range(7):
        acc ^= i + 1216
    acc ^= 30423
    acc ^= 58268
    acc = (acc + n + 582) ^ 110
    acc ^= 579
    if (n & 7) == 2:
        acc += 2570
    else:
        acc -= 90
    acc = (acc + n + 3769) ^ 161
    for i in range(2):
        acc ^= i + 901
    if (n & 7) == 0:
        acc += 475
    else:
        acc -= 30
    acc ^= 37074
    acc ^= 11517
    acc ^= 58276
    acc = (acc + n + 411) ^ 174
    acc = (acc + n + 248) ^ 184
    acc = (acc + n + 2416) ^ 53
    for i in range(4):
        acc ^= i + 1225
    if (n & 7) == 0:
        acc += 1863
    else:
        acc -= 97
    for i in range(5):
        acc ^= i + 3252
    acc = (acc + n + 2954) ^ 101
    for i in range(6):
        acc ^= i + 3370
    acc = (acc + n + 1180) ^ 27
    if (n & 7) == 3:
        acc += 1919
    else:
        acc -= 20
    acc ^= 17675
    for i in range(8):
        acc ^= i + 2227
    for i in range(2):
        acc ^= i + 1803
    acc = (acc + n + 133) ^ 141
    if (n & 7) == 1:
        acc += 3773
    else:
        acc -= 46
    if (n & 7) == 5:
        acc += 2576
    else:
        acc -= 70
    acc ^= 17811
    if (n & 7) == 0:
        acc += 935
    else:
        acc -= 78
    if (n & 7) == 1:
        acc += 1321
    else:
        acc -= 35
    acc = (acc + n + 3334) ^ 39
    for i in range(5):
        acc ^= i + 3131
    acc = (acc + n + 3255) ^ 4
    acc ^= 31255
    if (n & 7) == 4:
        acc += 827
    else:
        acc -= 18
    if (n & 7) == 1:
        acc += 263
    else:
        acc -= 92
    for i in range(7):
        acc ^= i + 2020
    acc = (acc + n + 2087) ^ 11
    acc ^= 42464
    if (n & 7) == 5:
        acc += 1285
    else:
        acc -= 46
    acc = (acc + n + 555) ^ 35
    for i in range(6):
        acc ^= i + 3834
    if (n & 7) == 1:
        acc += 1472
    else:
        acc -= 81
    for i in range(9):
        acc ^= i + 858
    acc ^= 18346
    if (n & 7) == 4:
        acc += 3493
    else:
        acc -= 82
    for i in range(4):
        acc ^= i + 3215
    for i in range(8):
        acc ^= i + 3249
    acc ^= 13995
    acc = (acc + n + 3764) ^ 208
    for i in range(5):
        acc ^= i + 3297
    if (n & 7) == 3:
        acc += 371
    else:
        acc -= 61
    if (n & 7) == 2:
        acc += 1659
    else:
        acc -= 78
    for i in range(8):
        acc ^= i + 1861
    acc ^= 32716
    acc = (acc + n + 2818) ^ 75
    for i in range(7):
        acc ^= i + 2290
    acc = (acc + n + 2144) ^ 9
    acc ^= 58890
    for i in range(7):
        acc ^= i + 1049
    for i in range(5):
        acc ^= i + 777
    acc = (acc + n + 3872) ^ 49
    acc = (acc + n + 2572) ^ 27
    if (n & 7) == 2:
        acc += 2087
    else:
        acc -= 33
    for i in range(2):
        acc ^= i + 3949
    if (n & 7) == 1:
        acc += 1285
    else:
        acc -= 85
    if (n & 7) == 6:
        acc += 910
    else:
        acc -= 20
    acc = (acc + n + 2225) ^ 226
    if (n & 7) == 6:
        acc += 1771
    else:
        acc -= 94
    acc ^= 25015
    acc ^= 35936
    acc = (acc + n + 1053) ^ 208
    acc = (acc + n + 389) ^ 238
    acc ^= 47623
    acc = (acc + n + 872) ^ 114
    acc ^= 10100
    acc ^= 43891
    for i in range(6):
        acc ^= i + 3858
    acc = (acc + n + 3424) ^ 234
    for i in range(4):
        acc ^= i + 1299
    if (n & 7) == 1:
        acc += 1161
    else:
        acc -= 73
    for i in range(5):
        acc ^= i + 221
    for i in range(5):
        acc ^= i + 3717
    for i in range(6):
        acc ^= i + 2260
    if (n & 7) == 6:
        acc += 2110
    else:
        acc -= 33
    acc = (acc + n + 3878) ^ 104
    acc = (acc + n + 2880) ^ 47
    for i in range(8):
        acc ^= i + 3565
    acc = (acc + n + 1967) ^ 15
    acc ^= 3096
    if (n & 7) == 0:
        acc += 3305
    else:
        acc -= 83
    acc ^= 15004
    acc = (acc + n + 1861) ^ 10
    for i in range(4):
        acc ^= i + 818
    if (n & 7) == 0:
        acc += 749
    else:
        acc -= 27
    acc ^= 53032
    acc = (acc + n + 2076) ^ 213
    if (n & 7) == 3:
        acc += 1378
    else:
        acc -= 50
    acc = (acc + n + 2885) ^ 19
    for i in range(2):
        acc ^= i + 243
    for i in range(9):
        acc ^= i + 2060
    if (n & 7) == 1:
        acc += 769
    else:
        acc -= 37
    if (n & 7) == 6:
        acc += 3147
    else:
        acc -= 14
    acc = (acc + n + 1800) ^ 108
    acc ^= 50850
    if (n & 7) == 4:
        acc += 734
    else:
        acc -= 6
    acc = (acc + n + 3673) ^ 69
    acc ^= 3312
    for i in range(8):
        acc ^= i + 2805
    acc = (acc + n + 1573) ^ 9
    acc = (acc + n + 2508) ^ 203
    for i in range(8):
        acc ^= i + 186
    if (n & 7) == 0:
        acc += 428
    else:
        acc -= 65
    acc ^= 30326
    for i in range(6):
        acc ^= i + 1479
    for i in range(6):
        acc ^= i + 234
    if (n & 7) == 0:
        acc += 3560
    else:
        acc -= 36
    if (n & 7) == 2:
        acc += 1937
    else:
        acc -= 38
    if (n & 7) == 3:
        acc += 3725
    else:
        acc -= 81
    if (n & 7) == 5:
        acc += 1118
    else:
        acc -= 88
    acc = (acc + n + 3557) ^ 126
    acc ^= 24399
    acc = (acc + n + 1461) ^ 60
    acc ^= 49593
    for i in range(4):
        acc ^= i + 1985
    if (n & 7) == 4:
        acc += 263
    else:
        acc -= 21
    acc ^= 54874
    acc ^= 527
    if (n & 7) == 4:
        acc += 2007
    else:
        acc -= 90
    acc = (acc + n + 1350) ^ 106
    for i in range(5):
        acc ^= i + 2387
    for i in range(8):
        acc ^= i + 3868
    if (n & 7) == 2:
        acc += 1795
    else:
        acc -= 66
    acc = (acc + n + 3178) ^ 206
    acc ^= 41257
    for i in range(5):
        acc ^= i + 3592
    acc ^= 25594
    acc ^= 64805
    if (n & 7) == 4:
        acc += 2874
    else:
        acc -= 44
    for i in range(5):
        acc ^= i + 3265
    acc ^= 33801
    if (n & 7) == 5:
        acc += 1007
    else:
        acc -= 45
    acc = (acc + n + 3180) ^ 101
    acc = (acc + n + 1314) ^ 6
    acc = (acc + n + 809) ^ 180
    acc = (acc + n + 756) ^ 162
    acc = (acc + n + 3465) ^ 93
    acc = (acc + n + 2004) ^ 164
    acc ^= 30816
    for i in range(2):
        acc ^= i + 3838
    if (n & 7) == 2:
        acc += 3062
    else:
        acc -= 16
    acc ^= 10845
    for i in range(4):
        acc ^= i + 1992
    for i in range(8):
        acc ^= i + 3348
    for i in range(7):
        acc ^= i + 2083
    for i in range(5):
        acc ^= i + 214
    for i in range(4):
        acc ^= i + 1752
    acc ^= 44303
    for i in range(9):
        acc ^= i + 465
    acc ^= 57261
    acc ^= 47526
    for i in range(7):
        acc ^= i + 3362
    if (n & 7) == 1:
        acc += 3737
    else:
        acc -= 97
    if (n & 7) == 4:
        acc += 946
    else:
        acc -= 76
    acc = (acc + n + 2381) ^ 174
    acc = (acc + n + 615) ^ 40
    for i in range(8):
        acc ^= i + 2149
    for i in range(9):
        acc ^= i + 1540
    acc = (acc + n + 3874) ^ 62
    acc ^= 11394
    acc = (acc + n + 2446) ^ 66
    acc ^= 65128
    for i in range(4):
        acc ^= i + 3680
    acc = (acc + n + 315) ^ 203
    acc ^= 2869
    acc = (acc + n + 1025) ^ 147
    for i in range(7):
        acc ^= i + 3865
    for i in range(2):
        acc ^= i + 2058
    for i in range(2):
        acc ^= i + 3176
    acc = (acc + n + 1737) ^ 238
    for i in range(2):
        acc ^= i + 798
    acc ^= 39853
    acc ^= 26688
    for i in range(8):
        acc ^= i + 3898
    acc ^= 9411
    acc ^= 25670
    acc = (acc + n + 1400) ^ 161
    acc = (acc + n + 3221) ^ 26
    if (n & 7) == 1:
        acc += 1141
    else:
        acc -= 68
    acc ^= 7598
    acc = (acc + n + 1830) ^ 135
    acc ^= 41559
    acc = (acc + n + 2668) ^ 181
    acc = (acc + n + 2517) ^ 55
    acc = (acc + n + 2373) ^ 254
    acc = (acc + n + 2336) ^ 149
    for i in range(3):
        acc ^= i + 898
    for i in range(7):
        acc ^= i + 172
    if (n & 7) == 0:
        acc += 1919
    else:
        acc -= 31
    acc ^= 44478
    acc = (acc + n + 812) ^ 36
    return acc
def util_token_parser_c4de_0012(n: int) -> int:
    acc = 1014
    if (n & 7) == 3:
        acc += 1261
    else:
        acc -= 84
    acc = (acc + n + 717) ^ 138
    acc ^= 4988
    acc ^= 23720
    acc ^= 54273
    acc ^= 59105
    acc = (acc + n + 3387) ^ 2
    if (n & 7) == 5:
        acc += 2553
    else:
        acc -= 69
    acc ^= 33797
    acc ^= 11044
    acc ^= 17830
    acc = (acc + n + 3001) ^ 106
    for i in range(7):
        acc ^= i + 984
    acc = (acc + n + 3692) ^ 198
    acc ^= 5826
    acc = (acc + n + 1638) ^ 180
    for i in range(4):
        acc ^= i + 1857
    if (n & 7) == 0:
        acc += 175
    else:
        acc -= 36
    acc ^= 19706
    if (n & 7) == 6:
        acc += 1680
    else:
        acc -= 57
    acc = (acc + n + 3701) ^ 108
    for i in range(8):
        acc ^= i + 514
    acc ^= 2115
    for i in range(4):
        acc ^= i + 3244
    acc ^= 51322
    acc = (acc + n + 2181) ^ 44
    acc ^= 48926
    acc ^= 41235
    if (n & 7) == 6:
        acc += 3857
    else:
        acc -= 1
    acc = (acc + n + 3276) ^ 96
    acc ^= 9573
    acc ^= 46196
    acc = (acc + n + 3887) ^ 42
    if (n & 7) == 4:
        acc += 606
    else:
        acc -= 26
    if (n & 7) == 0:
        acc += 2442
    else:
        acc -= 7
    acc = (acc + n + 1685) ^ 82
    for i in range(7):
        acc ^= i + 1853
    for i in range(2):
        acc ^= i + 2445
    acc = (acc + n + 3656) ^ 155
    if (n & 7) == 5:
        acc += 893
    else:
        acc -= 78
    if (n & 7) == 2:
        acc += 3519
    else:
        acc -= 17
    if (n & 7) == 2:
        acc += 3424
    else:
        acc -= 59
    acc ^= 50654
    if (n & 7) == 1:
        acc += 1666
    else:
        acc -= 87
    for i in range(7):
        acc ^= i + 670
    acc ^= 54440
    for i in range(9):
        acc ^= i + 1442
    for i in range(5):
        acc ^= i + 1634
    acc = (acc + n + 159) ^ 251
    for i in range(6):
        acc ^= i + 668
    acc = (acc + n + 1094) ^ 45
    acc = (acc + n + 2785) ^ 225
    if (n & 7) == 4:
        acc += 398
    else:
        acc -= 86
    for i in range(3):
        acc ^= i + 3422
    acc = (acc + n + 3329) ^ 7
    acc ^= 46409
    for i in range(8):
        acc ^= i + 1603
    acc ^= 48779
    acc = (acc + n + 2558) ^ 43
    acc = (acc + n + 405) ^ 113
    acc = (acc + n + 1924) ^ 175
    acc = (acc + n + 2944) ^ 165
    acc ^= 18659
    if (n & 7) == 0:
        acc += 1624
    else:
        acc -= 73
    acc = (acc + n + 3699) ^ 22
    if (n & 7) == 5:
        acc += 3703
    else:
        acc -= 68
    for i in range(4):
        acc ^= i + 2672
    acc ^= 35296
    for i in range(2):
        acc ^= i + 3032
    acc ^= 10985
    acc ^= 39250
    if (n & 7) == 1:
        acc += 2934
    else:
        acc -= 77
    acc = (acc + n + 1900) ^ 49
    acc = (acc + n + 2981) ^ 156
    acc = (acc + n + 3629) ^ 185
    acc ^= 27907
    acc ^= 45922
    if (n & 7) == 0:
        acc += 1041
    else:
        acc -= 72
    if (n & 7) == 4:
        acc += 2734
    else:
        acc -= 42
    for i in range(6):
        acc ^= i + 2523
    acc ^= 23050
    acc ^= 1079
    acc ^= 9597
    if (n & 7) == 4:
        acc += 3490
    else:
        acc -= 38
    acc = (acc + n + 3556) ^ 74
    acc ^= 43907
    acc = (acc + n + 3654) ^ 98
    acc ^= 2282
    for i in range(4):
        acc ^= i + 2803
    acc ^= 28349
    if (n & 7) == 1:
        acc += 612
    else:
        acc -= 28
    for i in range(8):
        acc ^= i + 2970
    for i in range(7):
        acc ^= i + 3407
    for i in range(7):
        acc ^= i + 2124
    for i in range(5):
        acc ^= i + 3238
    acc = (acc + n + 1288) ^ 93
    if (n & 7) == 2:
        acc += 2470
    else:
        acc -= 80
    acc ^= 27194
    for i in range(6):
        acc ^= i + 949
    acc = (acc + n + 1951) ^ 5
    acc ^= 8419
    acc = (acc + n + 2428) ^ 186
    for i in range(3):
        acc ^= i + 947
    if (n & 7) == 5:
        acc += 510
    else:
        acc -= 77
    if (n & 7) == 5:
        acc += 933
    else:
        acc -= 64
    acc ^= 53748
    if (n & 7) == 5:
        acc += 1540
    else:
        acc -= 31
    if (n & 7) == 2:
        acc += 2742
    else:
        acc -= 53
    acc = (acc + n + 3393) ^ 141
    acc ^= 62417
    for i in range(4):
        acc ^= i + 2028
    for i in range(3):
        acc ^= i + 1906
    for i in range(3):
        acc ^= i + 2554
    for i in range(4):
        acc ^= i + 2952
    for i in range(6):
        acc ^= i + 3294
    if (n & 7) == 5:
        acc += 1396
    else:
        acc -= 87
    for i in range(2):
        acc ^= i + 2912
    acc = (acc + n + 2276) ^ 243
    acc = (acc + n + 525) ^ 213
    acc = (acc + n + 2721) ^ 4
    for i in range(9):
        acc ^= i + 2801
    acc = (acc + n + 1658) ^ 159
    if (n & 7) == 5:
        acc += 2953
    else:
        acc -= 44
    for i in range(9):
        acc ^= i + 3249
    acc = (acc + n + 1460) ^ 214
    acc = (acc + n + 120) ^ 154
    acc = (acc + n + 1515) ^ 242
    acc = (acc + n + 468) ^ 70
    acc = (acc + n + 1061) ^ 75
    acc = (acc + n + 967) ^ 203
    acc ^= 39465
    acc = (acc + n + 1140) ^ 98
    if (n & 7) == 2:
        acc += 2472
    else:
        acc -= 84
    acc = (acc + n + 2643) ^ 204
    if (n & 7) == 5:
        acc += 2805
    else:
        acc -= 69
    acc = (acc + n + 2733) ^ 217
    acc = (acc + n + 6) ^ 146
    acc = (acc + n + 3561) ^ 27
    acc ^= 27154
    acc ^= 59635
    for i in range(9):
        acc ^= i + 337
    acc ^= 37305
    if (n & 7) == 4:
        acc += 2789
    else:
        acc -= 2
    acc = (acc + n + 1040) ^ 248
    for i in range(4):
        acc ^= i + 326
    acc ^= 36392
    acc ^= 9800
    acc ^= 54938
    if (n & 7) == 2:
        acc += 3724
    else:
        acc -= 13
    if (n & 7) == 5:
        acc += 22
    else:
        acc -= 31
    if (n & 7) == 6:
        acc += 2768
    else:
        acc -= 71
    acc ^= 45593
    acc ^= 16012
    acc = (acc + n + 746) ^ 14
    if (n & 7) == 4:
        acc += 1187
    else:
        acc -= 64
    for i in range(8):
        acc ^= i + 3356
    acc = (acc + n + 2093) ^ 110
    acc = (acc + n + 1397) ^ 104
    if (n & 7) == 2:
        acc += 705
    else:
        acc -= 8
    if (n & 7) == 4:
        acc += 638
    else:
        acc -= 10
    acc ^= 21346
    for i in range(6):
        acc ^= i + 690
    for i in range(5):
        acc ^= i + 727
    acc ^= 45735
    acc = (acc + n + 1138) ^ 120
    for i in range(5):
        acc ^= i + 3099
    acc ^= 31652
    for i in range(9):
        acc ^= i + 1466
    for i in range(4):
        acc ^= i + 2137
    acc = (acc + n + 1518) ^ 34
    acc = (acc + n + 2277) ^ 58
    acc = (acc + n + 1977) ^ 205
    acc = (acc + n + 742) ^ 20
    if (n & 7) == 6:
        acc += 209
    else:
        acc -= 84
    for i in range(9):
        acc ^= i + 1486
    acc ^= 5780
    acc = (acc + n + 3405) ^ 30
    acc ^= 8596
    for i in range(8):
        acc ^= i + 3885
    acc ^= 10916
    if (n & 7) == 1:
        acc += 2772
    else:
        acc -= 36
    for i in range(6):
        acc ^= i + 1151
    if (n & 7) == 5:
        acc += 392
    else:
        acc -= 27
    acc = (acc + n + 3124) ^ 237
    if (n & 7) == 0:
        acc += 1477
    else:
        acc -= 71
    acc = (acc + n + 1093) ^ 113
    for i in range(9):
        acc ^= i + 967
    acc ^= 1158
    if (n & 7) == 4:
        acc += 537
    else:
        acc -= 58
    if (n & 7) == 3:
        acc += 2905
    else:
        acc -= 33
    if (n & 7) == 0:
        acc += 967
    else:
        acc -= 41
    if (n & 7) == 2:
        acc += 2231
    else:
        acc -= 65
    acc = (acc + n + 136) ^ 245
    if (n & 7) == 2:
        acc += 2655
    else:
        acc -= 11
    for i in range(7):
        acc ^= i + 2292
    if (n & 7) == 5:
        acc += 2379
    else:
        acc -= 63
    acc ^= 3525
    acc ^= 37366
    acc = (acc + n + 77) ^ 189
    if (n & 7) == 4:
        acc += 1677
    else:
        acc -= 43
    for i in range(3):
        acc ^= i + 3273
    if (n & 7) == 6:
        acc += 1215
    else:
        acc -= 75
    if (n & 7) == 2:
        acc += 2654
    else:
        acc -= 95
    if (n & 7) == 0:
        acc += 1960
    else:
        acc -= 66
    acc = (acc + n + 3330) ^ 152
    if (n & 7) == 6:
        acc += 802
    else:
        acc -= 83
    if (n & 7) == 0:
        acc += 372
    else:
        acc -= 53
    if (n & 7) == 3:
        acc += 939
    else:
        acc -= 5
    acc = (acc + n + 3969) ^ 212
    if (n & 7) == 4:
        acc += 2111
    else:
        acc -= 87
    acc ^= 2956
    acc = (acc + n + 1961) ^ 90
    acc = (acc + n + 762) ^ 3
    acc ^= 14534
    acc ^= 8983
    acc ^= 42341
    acc = (acc + n + 3292) ^ 80
    for i in range(5):
        acc ^= i + 3630
    acc = (acc + n + 2608) ^ 117
    if (n & 7) == 4:
        acc += 2755
    else:
        acc -= 37
    acc ^= 27871
    acc ^= 45710
    acc ^= 53864
    if (n & 7) == 2:
        acc += 2537
    else:
        acc -= 26
    acc ^= 26565
    if (n & 7) == 1:
        acc += 1103
    else:
        acc -= 25
    acc ^= 63218
    if (n & 7) == 0:
        acc += 2247
    else:
        acc -= 88
    for i in range(5):
        acc ^= i + 2190
    acc = (acc + n + 3925) ^ 14
    acc = (acc + n + 3566) ^ 23
    if (n & 7) == 0:
        acc += 2303
    else:
        acc -= 75
    for i in range(7):
        acc ^= i + 1656
    acc ^= 9093
    if (n & 7) == 1:
        acc += 2479
    else:
        acc -= 62
    for i in range(8):
        acc ^= i + 1261
    acc = (acc + n + 3295) ^ 62
    acc ^= 45545
    acc = (acc + n + 3845) ^ 205
    return acc
def util_token_parser_c4de_0013(n: int) -> int:
    acc = 5831
    acc = (acc + n + 3876) ^ 190
    acc ^= 16830
    acc ^= 32662
    acc = (acc + n + 3665) ^ 20
    acc ^= 41
    acc ^= 51191
    if (n & 7) == 1:
        acc += 1824
    else:
        acc -= 6
    for i in range(3):
        acc ^= i + 2575
    acc ^= 56959
    acc ^= 36084
    for i in range(6):
        acc ^= i + 3045
    if (n & 7) == 1:
        acc += 316
    else:
        acc -= 87
    for i in range(3):
        acc ^= i + 508
    acc ^= 29089
    acc ^= 53486
    for i in range(3):
        acc ^= i + 1530
    acc ^= 24455
    for i in range(2):
        acc ^= i + 3233
    for i in range(3):
        acc ^= i + 2511
    if (n & 7) == 2:
        acc += 88
    else:
        acc -= 23
    for i in range(4):
        acc ^= i + 1020
    for i in range(5):
        acc ^= i + 2629
    for i in range(2):
        acc ^= i + 1807
    acc ^= 37445
    acc = (acc + n + 3645) ^ 175
    acc ^= 34321
    acc ^= 19224
    if (n & 7) == 6:
        acc += 750
    else:
        acc -= 41
    for i in range(4):
        acc ^= i + 2419
    for i in range(8):
        acc ^= i + 2080
    acc ^= 8110
    acc = (acc + n + 486) ^ 184
    for i in range(7):
        acc ^= i + 1822
    acc ^= 61398
    if (n & 7) == 3:
        acc += 2572
    else:
        acc -= 5
    for i in range(4):
        acc ^= i + 479
    acc ^= 40820
    acc ^= 26274
    acc ^= 52926
    if (n & 7) == 1:
        acc += 129
    else:
        acc -= 51
    if (n & 7) == 0:
        acc += 652
    else:
        acc -= 35
    acc = (acc + n + 2603) ^ 197
    acc ^= 56561
    for i in range(8):
        acc ^= i + 179
    acc ^= 6321
    acc = (acc + n + 3488) ^ 96
    acc = (acc + n + 1326) ^ 236
    acc ^= 13761
    for i in range(5):
        acc ^= i + 4
    acc ^= 49208
    acc ^= 15367
    if (n & 7) == 6:
        acc += 2400
    else:
        acc -= 65
    if (n & 7) == 0:
        acc += 1909
    else:
        acc -= 53
    acc ^= 10968
    if (n & 7) == 5:
        acc += 2544
    else:
        acc -= 60
    acc ^= 44323
    for i in range(9):
        acc ^= i + 440
    acc = (acc + n + 3430) ^ 225
    acc ^= 27603
    for i in range(7):
        acc ^= i + 2100
    acc = (acc + n + 2555) ^ 94
    acc = (acc + n + 2438) ^ 48
    acc = (acc + n + 1845) ^ 79
    for i in range(7):
        acc ^= i + 3425
    for i in range(9):
        acc ^= i + 808
    if (n & 7) == 6:
        acc += 2411
    else:
        acc -= 47
    if (n & 7) == 1:
        acc += 3574
    else:
        acc -= 59
    acc ^= 30056
    for i in range(5):
        acc ^= i + 1401
    for i in range(7):
        acc ^= i + 3798
    for i in range(4):
        acc ^= i + 636
    for i in range(2):
        acc ^= i + 2251
    for i in range(2):
        acc ^= i + 2667
    for i in range(9):
        acc ^= i + 3039
    if (n & 7) == 0:
        acc += 975
    else:
        acc -= 1
    for i in range(8):
        acc ^= i + 3379
    for i in range(9):
        acc ^= i + 157
    acc ^= 19593
    for i in range(6):
        acc ^= i + 315
    acc = (acc + n + 906) ^ 81
    for i in range(8):
        acc ^= i + 3353
    acc ^= 43100
    acc = (acc + n + 937) ^ 182
    acc = (acc + n + 1392) ^ 66
    acc ^= 51823
    acc = (acc + n + 3927) ^ 146
    acc ^= 38124
    acc ^= 47461
    for i in range(6):
        acc ^= i + 3349
    for i in range(8):
        acc ^= i + 1205
    acc ^= 37872
    acc ^= 47221
    if (n & 7) == 5:
        acc += 809
    else:
        acc -= 65
    acc ^= 64316
    acc = (acc + n + 3384) ^ 192
    for i in range(7):
        acc ^= i + 2794
    acc ^= 32633
    if (n & 7) == 3:
        acc += 672
    else:
        acc -= 13
    acc = (acc + n + 1364) ^ 157
    if (n & 7) == 4:
        acc += 3478
    else:
        acc -= 79
    if (n & 7) == 1:
        acc += 839
    else:
        acc -= 94
    if (n & 7) == 2:
        acc += 2888
    else:
        acc -= 82
    for i in range(5):
        acc ^= i + 3247
    acc ^= 50689
    acc ^= 64734
    acc = (acc + n + 3151) ^ 42
    acc ^= 9889
    for i in range(6):
        acc ^= i + 486
    for i in range(8):
        acc ^= i + 2051
    acc ^= 15551
    acc ^= 35609
    acc ^= 47392
    acc = (acc + n + 2762) ^ 195
    acc ^= 34462
    acc = (acc + n + 1075) ^ 110
    acc ^= 22096
    acc ^= 40217
    acc ^= 59075
    for i in range(8):
        acc ^= i + 2615
    acc = (acc + n + 910) ^ 9
    if (n & 7) == 1:
        acc += 1489
    else:
        acc -= 43
    for i in range(3):
        acc ^= i + 1245
    if (n & 7) == 6:
        acc += 3244
    else:
        acc -= 71
    if (n & 7) == 0:
        acc += 3630
    else:
        acc -= 17
    acc ^= 17045
    if (n & 7) == 0:
        acc += 3226
    else:
        acc -= 97
    if (n & 7) == 2:
        acc += 1557
    else:
        acc -= 92
    if (n & 7) == 0:
        acc += 523
    else:
        acc -= 14
    if (n & 7) == 2:
        acc += 830
    else:
        acc -= 31
    acc = (acc + n + 1725) ^ 175
    for i in range(4):
        acc ^= i + 3692
    acc ^= 17298
    for i in range(3):
        acc ^= i + 463
    for i in range(4):
        acc ^= i + 2094
    acc ^= 13366
    acc ^= 54497
    acc = (acc + n + 129) ^ 72
    if (n & 7) == 4:
        acc += 2181
    else:
        acc -= 87
    acc ^= 14810
    acc ^= 15648
    for i in range(8):
        acc ^= i + 296
    for i in range(7):
        acc ^= i + 1694
    acc ^= 39588
    if (n & 7) == 0:
        acc += 837
    else:
        acc -= 17
    for i in range(8):
        acc ^= i + 302
    for i in range(6):
        acc ^= i + 47
    for i in range(3):
        acc ^= i + 347
    for i in range(4):
        acc ^= i + 2229
    for i in range(3):
        acc ^= i + 1382
    for i in range(2):
        acc ^= i + 3503
    if (n & 7) == 1:
        acc += 76
    else:
        acc -= 2
    acc ^= 25063
    for i in range(6):
        acc ^= i + 3299
    if (n & 7) == 1:
        acc += 1390
    else:
        acc -= 9
    acc = (acc + n + 1722) ^ 92
    if (n & 7) == 4:
        acc += 3029
    else:
        acc -= 84
    acc = (acc + n + 1614) ^ 108
    for i in range(5):
        acc ^= i + 1168
    for i in range(9):
        acc ^= i + 3102
    for i in range(6):
        acc ^= i + 3725
    for i in range(8):
        acc ^= i + 910
    acc = (acc + n + 3343) ^ 6
    if (n & 7) == 6:
        acc += 3977
    else:
        acc -= 90
    acc = (acc + n + 354) ^ 220
    for i in range(6):
        acc ^= i + 1820
    acc = (acc + n + 1953) ^ 163
    acc = (acc + n + 610) ^ 107
    acc = (acc + n + 4) ^ 214
    if (n & 7) == 2:
        acc += 1834
    else:
        acc -= 38
    for i in range(6):
        acc ^= i + 1330
    for i in range(2):
        acc ^= i + 1064
    acc ^= 57589
    if (n & 7) == 6:
        acc += 3650
    else:
        acc -= 84
    acc = (acc + n + 47) ^ 127
    acc ^= 9778
    acc = (acc + n + 644) ^ 205
    if (n & 7) == 3:
        acc += 3111
    else:
        acc -= 64
    for i in range(4):
        acc ^= i + 2682
    acc = (acc + n + 3686) ^ 175
    for i in range(7):
        acc ^= i + 347
    for i in range(6):
        acc ^= i + 661
    acc = (acc + n + 3101) ^ 130
    if (n & 7) == 5:
        acc += 1123
    else:
        acc -= 63
    acc = (acc + n + 567) ^ 97
    acc = (acc + n + 755) ^ 162
    acc ^= 31308
    acc ^= 62651
    for i in range(8):
        acc ^= i + 111
    for i in range(8):
        acc ^= i + 3955
    if (n & 7) == 0:
        acc += 2200
    else:
        acc -= 70
    acc ^= 13525
    if (n & 7) == 2:
        acc += 2051
    else:
        acc -= 65
    acc ^= 8272
    acc = (acc + n + 281) ^ 12
    if (n & 7) == 6:
        acc += 3631
    else:
        acc -= 48
    acc = (acc + n + 25) ^ 114
    acc = (acc + n + 1488) ^ 149
    acc = (acc + n + 1133) ^ 166
    for i in range(4):
        acc ^= i + 1549
    acc ^= 57271
    if (n & 7) == 2:
        acc += 2246
    else:
        acc -= 4
    acc = (acc + n + 1970) ^ 223
    if (n & 7) == 2:
        acc += 3616
    else:
        acc -= 30
    for i in range(8):
        acc ^= i + 1019
    acc ^= 23186
    acc = (acc + n + 2505) ^ 16
    if (n & 7) == 1:
        acc += 2512
    else:
        acc -= 46
    if (n & 7) == 0:
        acc += 427
    else:
        acc -= 62
    if (n & 7) == 4:
        acc += 1306
    else:
        acc -= 11
    for i in range(5):
        acc ^= i + 2293
    acc = (acc + n + 2572) ^ 227
    acc ^= 13474
    if (n & 7) == 5:
        acc += 242
    else:
        acc -= 65
    for i in range(8):
        acc ^= i + 1997
    acc = (acc + n + 936) ^ 28
    acc ^= 13271
    for i in range(9):
        acc ^= i + 1135
    for i in range(8):
        acc ^= i + 748
    for i in range(2):
        acc ^= i + 2598
    for i in range(2):
        acc ^= i + 8
    acc = (acc + n + 1622) ^ 183
    if (n & 7) == 2:
        acc += 2048
    else:
        acc -= 61
    acc = (acc + n + 3713) ^ 199
    acc = (acc + n + 3580) ^ 48
    acc ^= 22459
    for i in range(5):
        acc ^= i + 2450
    for i in range(3):
        acc ^= i + 3072
    for i in range(3):
        acc ^= i + 2217
    if (n & 7) == 6:
        acc += 1632
    else:
        acc -= 84
    acc = (acc + n + 595) ^ 24
    acc = (acc + n + 1722) ^ 223
    acc ^= 12751
    acc ^= 8997
    if (n & 7) == 2:
        acc += 3404
    else:
        acc -= 26
    acc ^= 45337
    acc = (acc + n + 322) ^ 74
    acc ^= 13028
    acc = (acc + n + 3140) ^ 19
    for i in range(9):
        acc ^= i + 734
    return acc
def util_token_parser_c4de_0014(n: int) -> int:
    acc = 51112
    if (n & 7) == 3:
        acc += 1833
    else:
        acc -= 33
    acc = (acc + n + 2412) ^ 137
    acc = (acc + n + 3861) ^ 252
    acc ^= 39883
    for i in range(6):
        acc ^= i + 2830
    acc ^= 7827
    for i in range(4):
        acc ^= i + 602
    if (n & 7) == 5:
        acc += 3561
    else:
        acc -= 82
    for i in range(3):
        acc ^= i + 3501
    acc = (acc + n + 3649) ^ 61
    acc ^= 9387
    if (n & 7) == 0:
        acc += 1501
    else:
        acc -= 92
    acc ^= 50844
    acc ^= 56198
    acc ^= 16369
    acc ^= 3750
    for i in range(2):
        acc ^= i + 309
    if (n & 7) == 6:
        acc += 3474
    else:
        acc -= 22
    for i in range(4):
        acc ^= i + 3400
    acc ^= 24040
    if (n & 7) == 1:
        acc += 790
    else:
        acc -= 78
    if (n & 7) == 6:
        acc += 3608
    else:
        acc -= 91
    for i in range(4):
        acc ^= i + 346
    if (n & 7) == 6:
        acc += 337
    else:
        acc -= 59
    if (n & 7) == 2:
        acc += 2996
    else:
        acc -= 85
    acc = (acc + n + 3666) ^ 169
    for i in range(2):
        acc ^= i + 2408
    for i in range(6):
        acc ^= i + 477
    acc ^= 59955
    for i in range(9):
        acc ^= i + 3912
    acc ^= 48549
    acc ^= 55213
    acc ^= 51362
    for i in range(7):
        acc ^= i + 361
    acc = (acc + n + 1785) ^ 241
    acc ^= 5447
    acc ^= 61805
    if (n & 7) == 3:
        acc += 1706
    else:
        acc -= 79
    for i in range(9):
        acc ^= i + 69
    if (n & 7) == 6:
        acc += 3844
    else:
        acc -= 48
    if (n & 7) == 6:
        acc += 542
    else:
        acc -= 45
    if (n & 7) == 6:
        acc += 2717
    else:
        acc -= 7
    acc = (acc + n + 1619) ^ 102
    if (n & 7) == 2:
        acc += 875
    else:
        acc -= 81
    for i in range(5):
        acc ^= i + 597
    acc = (acc + n + 296) ^ 107
    if (n & 7) == 5:
        acc += 892
    else:
        acc -= 88
    if (n & 7) == 5:
        acc += 3815
    else:
        acc -= 18
    acc = (acc + n + 627) ^ 90
    acc = (acc + n + 40) ^ 229
    if (n & 7) == 5:
        acc += 3920
    else:
        acc -= 97
    for i in range(9):
        acc ^= i + 1057
    for i in range(2):
        acc ^= i + 491
    if (n & 7) == 4:
        acc += 3763
    else:
        acc -= 86
    for i in range(3):
        acc ^= i + 3863
    if (n & 7) == 1:
        acc += 2981
    else:
        acc -= 75
    acc ^= 36432
    acc ^= 41458
    acc = (acc + n + 538) ^ 134
    for i in range(8):
        acc ^= i + 3954
    if (n & 7) == 3:
        acc += 3210
    else:
        acc -= 9
    if (n & 7) == 2:
        acc += 3583
    else:
        acc -= 93
    acc = (acc + n + 3548) ^ 10
    acc = (acc + n + 1474) ^ 151
    for i in range(6):
        acc ^= i + 2793
    acc = (acc + n + 960) ^ 80
    acc ^= 18449
    acc = (acc + n + 3963) ^ 197
    if (n & 7) == 1:
        acc += 3648
    else:
        acc -= 98
    acc = (acc + n + 1052) ^ 36
    for i in range(6):
        acc ^= i + 446
    acc = (acc + n + 3993) ^ 16
    for i in range(2):
        acc ^= i + 2651
    for i in range(5):
        acc ^= i + 2087
    for i in range(9):
        acc ^= i + 2394
    acc ^= 47712
    acc = (acc + n + 1507) ^ 144
    acc ^= 35249
    for i in range(3):
        acc ^= i + 3750
    acc ^= 323
    acc = (acc + n + 1102) ^ 160
    acc = (acc + n + 2487) ^ 115
    acc = (acc + n + 2200) ^ 117
    for i in range(6):
        acc ^= i + 2530
    acc = (acc + n + 3689) ^ 112
    for i in range(9):
        acc ^= i + 1286
    if (n & 7) == 3:
        acc += 2003
    else:
        acc -= 71
    for i in range(9):
        acc ^= i + 2078
    for i in range(8):
        acc ^= i + 2666
    acc ^= 45832
    if (n & 7) == 6:
        acc += 2333
    else:
        acc -= 55
    acc = (acc + n + 3070) ^ 6
    acc ^= 21200
    for i in range(4):
        acc ^= i + 2095
    acc = (acc + n + 990) ^ 82
    acc ^= 56740
    acc ^= 18022
    acc ^= 48715
    acc = (acc + n + 2196) ^ 109
    acc ^= 7479
    acc ^= 54261
    acc ^= 25672
    if (n & 7) == 3:
        acc += 3260
    else:
        acc -= 39
    acc = (acc + n + 1709) ^ 230
    for i in range(5):
        acc ^= i + 3203
    acc ^= 36953
    acc = (acc + n + 3148) ^ 148
    acc ^= 26275
    if (n & 7) == 1:
        acc += 2992
    else:
        acc -= 91
    if (n & 7) == 1:
        acc += 1567
    else:
        acc -= 95
    acc ^= 6134
    for i in range(4):
        acc ^= i + 3948
    acc ^= 58497
    if (n & 7) == 2:
        acc += 1903
    else:
        acc -= 8
    acc ^= 44899
    if (n & 7) == 0:
        acc += 3497
    else:
        acc -= 96
    if (n & 7) == 1:
        acc += 1021
    else:
        acc -= 76
    for i in range(3):
        acc ^= i + 3896
    for i in range(4):
        acc ^= i + 1605
    acc = (acc + n + 3464) ^ 34
    for i in range(9):
        acc ^= i + 66
    if (n & 7) == 1:
        acc += 386
    else:
        acc -= 17
    acc ^= 54808
    acc = (acc + n + 2451) ^ 116
    acc ^= 19352
    acc ^= 36742
    if (n & 7) == 0:
        acc += 124
    else:
        acc -= 32
    acc = (acc + n + 1075) ^ 140
    acc ^= 21071
    acc = (acc + n + 2600) ^ 42
    for i in range(4):
        acc ^= i + 3676
    acc ^= 1781
    acc = (acc + n + 1908) ^ 95
    acc ^= 46942
    for i in range(3):
        acc ^= i + 819
    acc ^= 40103
    for i in range(8):
        acc ^= i + 3268
    for i in range(7):
        acc ^= i + 2156
    if (n & 7) == 0:
        acc += 1148
    else:
        acc -= 91
    if (n & 7) == 6:
        acc += 871
    else:
        acc -= 72
    acc = (acc + n + 2081) ^ 165
    acc ^= 7511
    if (n & 7) == 3:
        acc += 3273
    else:
        acc -= 6
    acc ^= 3534
    for i in range(2):
        acc ^= i + 1660
    if (n & 7) == 5:
        acc += 66
    else:
        acc -= 24
    acc ^= 48583
    acc = (acc + n + 392) ^ 84
    acc ^= 34259
    for i in range(2):
        acc ^= i + 2488
    acc ^= 41463
    for i in range(2):
        acc ^= i + 2308
    acc = (acc + n + 669) ^ 40
    acc = (acc + n + 814) ^ 143
    for i in range(2):
        acc ^= i + 264
    acc = (acc + n + 2977) ^ 104
    if (n & 7) == 3:
        acc += 3189
    else:
        acc -= 73
    if (n & 7) == 4:
        acc += 1766
    else:
        acc -= 65
    for i in range(4):
        acc ^= i + 793
    acc ^= 60154
    acc = (acc + n + 594) ^ 238
    for i in range(4):
        acc ^= i + 2023
    if (n & 7) == 1:
        acc += 2934
    else:
        acc -= 97
    for i in range(9):
        acc ^= i + 440
    for i in range(8):
        acc ^= i + 1817
    acc = (acc + n + 3698) ^ 106
    for i in range(3):
        acc ^= i + 3322
    acc = (acc + n + 3962) ^ 80
    acc = (acc + n + 1688) ^ 238
    acc ^= 17815
    for i in range(8):
        acc ^= i + 3619
    for i in range(2):
        acc ^= i + 3649
    acc ^= 41738
    acc = (acc + n + 218) ^ 232
    for i in range(7):
        acc ^= i + 2200
    acc ^= 4993
    if (n & 7) == 2:
        acc += 693
    else:
        acc -= 57
    acc = (acc + n + 3143) ^ 141
    acc ^= 2037
    acc ^= 65191
    if (n & 7) == 0:
        acc += 3667
    else:
        acc -= 42
    if (n & 7) == 6:
        acc += 2979
    else:
        acc -= 27
    if (n & 7) == 0:
        acc += 2102
    else:
        acc -= 42
    acc ^= 51527
    for i in range(5):
        acc ^= i + 1211
    if (n & 7) == 3:
        acc += 1046
    else:
        acc -= 97
    acc = (acc + n + 3565) ^ 187
    acc ^= 41170
    for i in range(8):
        acc ^= i + 3198
    acc ^= 15877
    acc ^= 255
    if (n & 7) == 5:
        acc += 1142
    else:
        acc -= 13
    acc ^= 59041
    acc = (acc + n + 2574) ^ 38
    acc = (acc + n + 1396) ^ 240
    acc = (acc + n + 1761) ^ 146
    acc = (acc + n + 423) ^ 126
    if (n & 7) == 1:
        acc += 3113
    else:
        acc -= 69
    acc ^= 44467
    acc ^= 48201
    acc ^= 32170
    acc ^= 2281
    acc = (acc + n + 3491) ^ 29
    for i in range(2):
        acc ^= i + 2666
    acc ^= 6711
    acc = (acc + n + 1714) ^ 64
    acc ^= 47198
    if (n & 7) == 5:
        acc += 3512
    else:
        acc -= 7
    acc = (acc + n + 3654) ^ 147
    if (n & 7) == 0:
        acc += 2926
    else:
        acc -= 24
    acc ^= 62662
    if (n & 7) == 5:
        acc += 2834
    else:
        acc -= 72
    if (n & 7) == 6:
        acc += 1453
    else:
        acc -= 78
    for i in range(6):
        acc ^= i + 125
    acc = (acc + n + 3660) ^ 234
    acc ^= 11270
    acc = (acc + n + 2773) ^ 10
    acc ^= 60133
    acc ^= 39006
    for i in range(2):
        acc ^= i + 3269
    for i in range(9):
        acc ^= i + 1113
    for i in range(3):
        acc ^= i + 3300
    acc ^= 38701
    if (n & 7) == 3:
        acc += 3018
    else:
        acc -= 31
    acc ^= 2417
    for i in range(9):
        acc ^= i + 1754
    for i in range(2):
        acc ^= i + 3065
    acc ^= 57941
    acc ^= 51103
    acc = (acc + n + 3011) ^ 60
    for i in range(8):
        acc ^= i + 729
    acc = (acc + n + 1844) ^ 248
    acc ^= 57628
    if (n & 7) == 0:
        acc += 410
    else:
        acc -= 62
    acc = (acc + n + 3390) ^ 128
    acc ^= 56911
    for i in range(9):
        acc ^= i + 2749
    for i in range(2):
        acc ^= i + 1158
    acc = (acc + n + 2136) ^ 90
    return acc
def util_token_parser_c4de_0015(n: int) -> int:
    acc = 60176
    if (n & 7) == 6:
        acc += 1214
    else:
        acc -= 45
    acc ^= 29964
    acc = (acc + n + 368) ^ 140
    if (n & 7) == 3:
        acc += 1869
    else:
        acc -= 55
    acc ^= 42360
    for i in range(7):
        acc ^= i + 252
    if (n & 7) == 0:
        acc += 167
    else:
        acc -= 58
    acc = (acc + n + 3135) ^ 247
    if (n & 7) == 1:
        acc += 1488
    else:
        acc -= 79
    acc = (acc + n + 2278) ^ 25
    acc ^= 42199
    acc ^= 9926
    for i in range(7):
        acc ^= i + 1404
    acc = (acc + n + 2046) ^ 145
    acc = (acc + n + 3071) ^ 223
    acc = (acc + n + 1229) ^ 206
    if (n & 7) == 1:
        acc += 511
    else:
        acc -= 68
    for i in range(7):
        acc ^= i + 3555
    acc ^= 38218
    acc = (acc + n + 701) ^ 163
    for i in range(7):
        acc ^= i + 3540
    acc ^= 32269
    if (n & 7) == 6:
        acc += 1906
    else:
        acc -= 11
    acc ^= 14771
    acc ^= 29803
    if (n & 7) == 4:
        acc += 1565
    else:
        acc -= 68
    if (n & 7) == 2:
        acc += 3954
    else:
        acc -= 88
    acc = (acc + n + 1088) ^ 83
    acc ^= 28150
    acc ^= 29837
    acc = (acc + n + 260) ^ 252
    if (n & 7) == 5:
        acc += 717
    else:
        acc -= 63
    acc = (acc + n + 1151) ^ 17
    if (n & 7) == 1:
        acc += 1522
    else:
        acc -= 86
    if (n & 7) == 4:
        acc += 706
    else:
        acc -= 41
    acc = (acc + n + 2441) ^ 56
    if (n & 7) == 0:
        acc += 2085
    else:
        acc -= 82
    acc = (acc + n + 2324) ^ 69
    for i in range(6):
        acc ^= i + 1513
    for i in range(4):
        acc ^= i + 2109
    acc ^= 47096
    if (n & 7) == 3:
        acc += 1144
    else:
        acc -= 1
    if (n & 7) == 1:
        acc += 3528
    else:
        acc -= 26
    for i in range(6):
        acc ^= i + 1368
    acc = (acc + n + 1058) ^ 17
    for i in range(8):
        acc ^= i + 3872
    acc ^= 22847
    if (n & 7) == 5:
        acc += 165
    else:
        acc -= 59
    for i in range(8):
        acc ^= i + 457
    if (n & 7) == 6:
        acc += 580
    else:
        acc -= 17
    if (n & 7) == 0:
        acc += 2855
    else:
        acc -= 82
    acc ^= 27157
    for i in range(7):
        acc ^= i + 317
    if (n & 7) == 5:
        acc += 1421
    else:
        acc -= 77
    acc = (acc + n + 2608) ^ 150
    if (n & 7) == 0:
        acc += 3170
    else:
        acc -= 18
    acc = (acc + n + 2649) ^ 82
    for i in range(8):
        acc ^= i + 2205
    if (n & 7) == 3:
        acc += 2387
    else:
        acc -= 22
    if (n & 7) == 2:
        acc += 3131
    else:
        acc -= 45
    acc = (acc + n + 828) ^ 66
    if (n & 7) == 1:
        acc += 2772
    else:
        acc -= 64
    acc ^= 9158
    if (n & 7) == 5:
        acc += 1173
    else:
        acc -= 96
    for i in range(5):
        acc ^= i + 605
    for i in range(5):
        acc ^= i + 3372
    acc ^= 53928
    for i in range(9):
        acc ^= i + 1077
    for i in range(8):
        acc ^= i + 2783
    if (n & 7) == 1:
        acc += 1250
    else:
        acc -= 48
    for i in range(4):
        acc ^= i + 1465
    for i in range(7):
        acc ^= i + 3361
    if (n & 7) == 1:
        acc += 571
    else:
        acc -= 9
    for i in range(5):
        acc ^= i + 143
    for i in range(9):
        acc ^= i + 1063
    for i in range(9):
        acc ^= i + 3123
    if (n & 7) == 2:
        acc += 1368
    else:
        acc -= 94
    acc = (acc + n + 3937) ^ 26
    if (n & 7) == 2:
        acc += 323
    else:
        acc -= 14
    acc ^= 60857
    acc ^= 32814
    if (n & 7) == 4:
        acc += 3648
    else:
        acc -= 88
    acc = (acc + n + 2981) ^ 215
    if (n & 7) == 1:
        acc += 1784
    else:
        acc -= 13
    for i in range(3):
        acc ^= i + 607
    if (n & 7) == 1:
        acc += 2629
    else:
        acc -= 89
    acc = (acc + n + 172) ^ 183
    for i in range(9):
        acc ^= i + 1926
    acc = (acc + n + 1387) ^ 220
    for i in range(6):
        acc ^= i + 2170
    if (n & 7) == 0:
        acc += 3886
    else:
        acc -= 26
    for i in range(5):
        acc ^= i + 2583
    for i in range(4):
        acc ^= i + 2691
    acc ^= 39825
    for i in range(3):
        acc ^= i + 935
    if (n & 7) == 4:
        acc += 2597
    else:
        acc -= 1
    acc = (acc + n + 1898) ^ 110
    for i in range(4):
        acc ^= i + 2643
    if (n & 7) == 1:
        acc += 1342
    else:
        acc -= 49
    for i in range(6):
        acc ^= i + 3031
    if (n & 7) == 4:
        acc += 1735
    else:
        acc -= 16
    if (n & 7) == 4:
        acc += 1462
    else:
        acc -= 89
    acc = (acc + n + 1196) ^ 111
    for i in range(5):
        acc ^= i + 315
    acc ^= 26376
    acc ^= 44465
    for i in range(9):
        acc ^= i + 3188
    acc = (acc + n + 3293) ^ 139
    for i in range(6):
        acc ^= i + 17
    for i in range(2):
        acc ^= i + 1663
    for i in range(2):
        acc ^= i + 727
    acc = (acc + n + 1818) ^ 12
    acc ^= 32924
    if (n & 7) == 0:
        acc += 3041
    else:
        acc -= 62
    acc ^= 34516
    for i in range(9):
        acc ^= i + 2438
    for i in range(3):
        acc ^= i + 3820
    acc = (acc + n + 2220) ^ 65
    if (n & 7) == 5:
        acc += 3131
    else:
        acc -= 1
    acc ^= 15131
    if (n & 7) == 1:
        acc += 2609
    else:
        acc -= 21
    for i in range(8):
        acc ^= i + 543
    acc = (acc + n + 937) ^ 98
    acc = (acc + n + 653) ^ 16
    for i in range(9):
        acc ^= i + 603
    acc ^= 22688
    for i in range(5):
        acc ^= i + 2789
    for i in range(5):
        acc ^= i + 242
    for i in range(5):
        acc ^= i + 1502
    for i in range(2):
        acc ^= i + 3018
    acc ^= 13468
    acc ^= 32008
    for i in range(8):
        acc ^= i + 868
    acc = (acc + n + 1425) ^ 172
    acc ^= 44479
    if (n & 7) == 6:
        acc += 3011
    else:
        acc -= 81
    if (n & 7) == 3:
        acc += 3930
    else:
        acc -= 39
    for i in range(5):
        acc ^= i + 89
    acc ^= 27528
    acc = (acc + n + 364) ^ 44
    acc = (acc + n + 158) ^ 49
    acc ^= 39068
    for i in range(7):
        acc ^= i + 3726
    acc ^= 18497
    acc = (acc + n + 3284) ^ 162
    for i in range(8):
        acc ^= i + 1858
    acc = (acc + n + 863) ^ 132
    acc = (acc + n + 1722) ^ 212
    for i in range(4):
        acc ^= i + 992
    if (n & 7) == 1:
        acc += 3993
    else:
        acc -= 19
    acc = (acc + n + 1946) ^ 172
    if (n & 7) == 1:
        acc += 3858
    else:
        acc -= 96
    acc ^= 60468
    for i in range(5):
        acc ^= i + 1373
    for i in range(7):
        acc ^= i + 1143
    if (n & 7) == 6:
        acc += 593
    else:
        acc -= 34
    if (n & 7) == 6:
        acc += 798
    else:
        acc -= 66
    acc = (acc + n + 2803) ^ 10
    acc ^= 54921
    for i in range(7):
        acc ^= i + 3701
    if (n & 7) == 1:
        acc += 1952
    else:
        acc -= 30
    acc ^= 39834
    for i in range(7):
        acc ^= i + 1212
    for i in range(9):
        acc ^= i + 420
    acc = (acc + n + 3909) ^ 54
    for i in range(5):
        acc ^= i + 3179
    if (n & 7) == 5:
        acc += 3802
    else:
        acc -= 18
    for i in range(4):
        acc ^= i + 1068
    acc ^= 38930
    acc = (acc + n + 2814) ^ 168
    acc = (acc + n + 2760) ^ 188
    acc = (acc + n + 2400) ^ 35
    acc ^= 24236
    acc = (acc + n + 1734) ^ 192
    for i in range(7):
        acc ^= i + 1370
    if (n & 7) == 5:
        acc += 3065
    else:
        acc -= 1
    acc ^= 11400
    acc ^= 40512
    if (n & 7) == 0:
        acc += 2714
    else:
        acc -= 43
    acc ^= 64737
    acc = (acc + n + 968) ^ 214
    for i in range(9):
        acc ^= i + 2867
    acc ^= 16221
    if (n & 7) == 6:
        acc += 1507
    else:
        acc -= 35
    if (n & 7) == 0:
        acc += 452
    else:
        acc -= 60
    if (n & 7) == 6:
        acc += 130
    else:
        acc -= 68
    for i in range(4):
        acc ^= i + 1287
    for i in range(4):
        acc ^= i + 2241
    acc ^= 56300
    acc = (acc + n + 2229) ^ 205
    acc ^= 444
    acc ^= 62867
    acc ^= 42627
    acc ^= 27702
    acc ^= 2994
    acc ^= 36090
    for i in range(9):
        acc ^= i + 1959
    for i in range(9):
        acc ^= i + 1085
    for i in range(3):
        acc ^= i + 2352
    acc = (acc + n + 765) ^ 125
    acc ^= 15228
    if (n & 7) == 6:
        acc += 1633
    else:
        acc -= 90
    for i in range(3):
        acc ^= i + 1154
    if (n & 7) == 0:
        acc += 2070
    else:
        acc -= 90
    acc = (acc + n + 2577) ^ 237
    for i in range(2):
        acc ^= i + 2547
    for i in range(5):
        acc ^= i + 2413
    if (n & 7) == 4:
        acc += 3806
    else:
        acc -= 22
    acc ^= 24582
    acc ^= 31603
    for i in range(5):
        acc ^= i + 2865
    for i in range(6):
        acc ^= i + 574
    if (n & 7) == 5:
        acc += 1368
    else:
        acc -= 35
    if (n & 7) == 5:
        acc += 2334
    else:
        acc -= 36
    for i in range(3):
        acc ^= i + 3311
    for i in range(6):
        acc ^= i + 934
    acc = (acc + n + 1126) ^ 111
    for i in range(6):
        acc ^= i + 1463
    acc = (acc + n + 2800) ^ 59
    acc = (acc + n + 2748) ^ 133
    for i in range(6):
        acc ^= i + 613
    if (n & 7) == 4:
        acc += 2408
    else:
        acc -= 23
    if (n & 7) == 3:
        acc += 2264
    else:
        acc -= 6
    acc = (acc + n + 2836) ^ 103
    acc = (acc + n + 3866) ^ 136
    for i in range(9):
        acc ^= i + 2480
    acc ^= 15680
    if (n & 7) == 2:
        acc += 1176
    else:
        acc -= 22
    if (n & 7) == 1:
        acc += 1364
    else:
        acc -= 92
    for i in range(6):
        acc ^= i + 119
    acc ^= 31308
    for i in range(7):
        acc ^= i + 2327
    acc = (acc + n + 2047) ^ 110
    acc = (acc + n + 532) ^ 17
    acc = (acc + n + 2660) ^ 55
    for i in range(4):
        acc ^= i + 2628
    for i in range(8):
        acc ^= i + 3383
    acc = (acc + n + 3346) ^ 87
    if (n & 7) == 5:
        acc += 3544
    else:
        acc -= 74
    return acc
def util_token_parser_c4de_0016(n: int) -> int:
    acc = 15606
    for i in range(7):
        acc ^= i + 2203
    acc = (acc + n + 3516) ^ 222
    if (n & 7) == 0:
        acc += 2686
    else:
        acc -= 69
    acc = (acc + n + 3843) ^ 125
    for i in range(7):
        acc ^= i + 707
    acc = (acc + n + 2868) ^ 184
    acc ^= 65518
    for i in range(9):
        acc ^= i + 2479
    for i in range(5):
        acc ^= i + 3647
    if (n & 7) == 6:
        acc += 2843
    else:
        acc -= 74
    acc ^= 62514
    acc = (acc + n + 100) ^ 233
    acc = (acc + n + 2393) ^ 134
    if (n & 7) == 1:
        acc += 3834
    else:
        acc -= 17
    acc ^= 62540
    if (n & 7) == 5:
        acc += 2415
    else:
        acc -= 68
    for i in range(9):
        acc ^= i + 2700
    acc = (acc + n + 3413) ^ 8
    if (n & 7) == 2:
        acc += 1740
    else:
        acc -= 84
    acc ^= 38001
    acc = (acc + n + 379) ^ 56
    if (n & 7) == 6:
        acc += 1161
    else:
        acc -= 6
    acc ^= 27439
    acc = (acc + n + 3136) ^ 188
    for i in range(2):
        acc ^= i + 2381
    acc ^= 30918
    acc ^= 61975
    for i in range(4):
        acc ^= i + 2008
    acc = (acc + n + 2970) ^ 133
    if (n & 7) == 3:
        acc += 805
    else:
        acc -= 18
    if (n & 7) == 0:
        acc += 849
    else:
        acc -= 19
    if (n & 7) == 2:
        acc += 2843
    else:
        acc -= 18
    acc ^= 22375
    if (n & 7) == 2:
        acc += 2670
    else:
        acc -= 86
    acc = (acc + n + 1737) ^ 75
    acc ^= 61721
    for i in range(2):
        acc ^= i + 1293
    acc = (acc + n + 2700) ^ 22
    for i in range(7):
        acc ^= i + 2485
    for i in range(2):
        acc ^= i + 485
    if (n & 7) == 3:
        acc += 1486
    else:
        acc -= 17
    for i in range(5):
        acc ^= i + 1991
    acc = (acc + n + 1473) ^ 52
    if (n & 7) == 0:
        acc += 1894
    else:
        acc -= 42
    acc = (acc + n + 1301) ^ 234
    acc = (acc + n + 2106) ^ 107
    acc = (acc + n + 1966) ^ 112
    acc = (acc + n + 3844) ^ 74
    if (n & 7) == 5:
        acc += 212
    else:
        acc -= 31
    for i in range(2):
        acc ^= i + 3737
    acc ^= 58955
    if (n & 7) == 1:
        acc += 690
    else:
        acc -= 56
    acc ^= 7375
    for i in range(3):
        acc ^= i + 1770
    acc ^= 51194
    if (n & 7) == 1:
        acc += 1503
    else:
        acc -= 8
    if (n & 7) == 6:
        acc += 1028
    else:
        acc -= 43
    if (n & 7) == 2:
        acc += 3289
    else:
        acc -= 43
    if (n & 7) == 3:
        acc += 940
    else:
        acc -= 47
    for i in range(7):
        acc ^= i + 1155
    acc = (acc + n + 2816) ^ 167
    acc = (acc + n + 3936) ^ 113
    acc = (acc + n + 2687) ^ 101
    acc = (acc + n + 291) ^ 98
    for i in range(9):
        acc ^= i + 713
    if (n & 7) == 2:
        acc += 1096
    else:
        acc -= 26
    for i in range(9):
        acc ^= i + 2537
    if (n & 7) == 5:
        acc += 3114
    else:
        acc -= 68
    if (n & 7) == 5:
        acc += 2671
    else:
        acc -= 3
    for i in range(9):
        acc ^= i + 94
    acc = (acc + n + 532) ^ 155
    acc ^= 59934
    if (n & 7) == 4:
        acc += 1307
    else:
        acc -= 98
    acc = (acc + n + 1982) ^ 41
    if (n & 7) == 3:
        acc += 789
    else:
        acc -= 70
    acc = (acc + n + 1552) ^ 225
    for i in range(6):
        acc ^= i + 485
    if (n & 7) == 0:
        acc += 3466
    else:
        acc -= 48
    if (n & 7) == 3:
        acc += 1379
    else:
        acc -= 27
    for i in range(2):
        acc ^= i + 3324
    acc = (acc + n + 922) ^ 135
    if (n & 7) == 0:
        acc += 916
    else:
        acc -= 27
    acc ^= 14108
    for i in range(4):
        acc ^= i + 929
    for i in range(7):
        acc ^= i + 1996
    acc = (acc + n + 816) ^ 110
    acc = (acc + n + 105) ^ 227
    acc = (acc + n + 1283) ^ 253
    for i in range(3):
        acc ^= i + 1479
    acc = (acc + n + 838) ^ 225
    acc = (acc + n + 655) ^ 36
    for i in range(9):
        acc ^= i + 2319
    acc ^= 36412
    acc = (acc + n + 3797) ^ 225
    acc ^= 17321
    if (n & 7) == 1:
        acc += 2038
    else:
        acc -= 94
    for i in range(5):
        acc ^= i + 1544
    acc = (acc + n + 1314) ^ 179
    acc ^= 35641
    acc ^= 33686
    acc ^= 40000
    for i in range(5):
        acc ^= i + 2707
    acc = (acc + n + 226) ^ 159
    acc ^= 30047
    for i in range(7):
        acc ^= i + 3121
    acc ^= 62240
    for i in range(6):
        acc ^= i + 2223
    if (n & 7) == 5:
        acc += 2975
    else:
        acc -= 39
    acc = (acc + n + 1451) ^ 87
    acc = (acc + n + 872) ^ 91
    for i in range(8):
        acc ^= i + 1263
    for i in range(2):
        acc ^= i + 3824
    acc ^= 47028
    acc = (acc + n + 2158) ^ 250
    acc = (acc + n + 466) ^ 185
    if (n & 7) == 2:
        acc += 2189
    else:
        acc -= 46
    for i in range(5):
        acc ^= i + 2978
    if (n & 7) == 0:
        acc += 2611
    else:
        acc -= 29
    acc ^= 58880
    for i in range(6):
        acc ^= i + 1160
    acc = (acc + n + 678) ^ 13
    acc ^= 34205
    if (n & 7) == 6:
        acc += 2588
    else:
        acc -= 62
    acc = (acc + n + 340) ^ 105
    acc = (acc + n + 3525) ^ 151
    acc = (acc + n + 1495) ^ 132
    if (n & 7) == 2:
        acc += 1548
    else:
        acc -= 39
    acc = (acc + n + 916) ^ 210
    acc ^= 61122
    if (n & 7) == 4:
        acc += 926
    else:
        acc -= 43
    acc = (acc + n + 1940) ^ 235
    if (n & 7) == 4:
        acc += 672
    else:
        acc -= 4
    acc = (acc + n + 2083) ^ 143
    acc = (acc + n + 2517) ^ 18
    acc = (acc + n + 1312) ^ 44
    for i in range(2):
        acc ^= i + 3191
    acc ^= 52871
    acc = (acc + n + 3555) ^ 29
    acc ^= 57381
    for i in range(3):
        acc ^= i + 2283
    if (n & 7) == 2:
        acc += 1868
    else:
        acc -= 57
    acc ^= 8766
    for i in range(9):
        acc ^= i + 898
    if (n & 7) == 4:
        acc += 1029
    else:
        acc -= 44
    acc = (acc + n + 2498) ^ 71
    for i in range(6):
        acc ^= i + 2931
    for i in range(3):
        acc ^= i + 3536
    if (n & 7) == 4:
        acc += 3576
    else:
        acc -= 29
    acc ^= 40872
    acc = (acc + n + 2700) ^ 105
    for i in range(6):
        acc ^= i + 1477
    acc = (acc + n + 3514) ^ 207
    acc ^= 40698
    acc = (acc + n + 396) ^ 219
    acc ^= 29481
    if (n & 7) == 6:
        acc += 1898
    else:
        acc -= 32
    acc ^= 58081
    for i in range(8):
        acc ^= i + 3542
    acc ^= 45323
    if (n & 7) == 1:
        acc += 544
    else:
        acc -= 41
    acc ^= 51097
    if (n & 7) == 4:
        acc += 950
    else:
        acc -= 42
    for i in range(8):
        acc ^= i + 158
    acc ^= 57623
    for i in range(9):
        acc ^= i + 1257
    for i in range(2):
        acc ^= i + 3252
    for i in range(4):
        acc ^= i + 496
    if (n & 7) == 2:
        acc += 2112
    else:
        acc -= 65
    acc ^= 40731
    if (n & 7) == 5:
        acc += 1990
    else:
        acc -= 90
    if (n & 7) == 0:
        acc += 1796
    else:
        acc -= 51
    for i in range(4):
        acc ^= i + 809
    if (n & 7) == 5:
        acc += 678
    else:
        acc -= 59
    if (n & 7) == 1:
        acc += 3980
    else:
        acc -= 15
    if (n & 7) == 1:
        acc += 3915
    else:
        acc -= 45
    acc ^= 42863
    acc ^= 9869
    acc ^= 48459
    for i in range(3):
        acc ^= i + 3283
    if (n & 7) == 3:
        acc += 2819
    else:
        acc -= 95
    acc = (acc + n + 2883) ^ 75
    for i in range(7):
        acc ^= i + 1520
    if (n & 7) == 6:
        acc += 2353
    else:
        acc -= 14
    acc ^= 64747
    for i in range(8):
        acc ^= i + 3197
    if (n & 7) == 6:
        acc += 2186
    else:
        acc -= 32
    acc = (acc + n + 2922) ^ 142
    for i in range(9):
        acc ^= i + 3575
    for i in range(7):
        acc ^= i + 1396
    if (n & 7) == 1:
        acc += 2181
    else:
        acc -= 28
    if (n & 7) == 2:
        acc += 1766
    else:
        acc -= 43
    acc ^= 28422
    acc = (acc + n + 86) ^ 32
    if (n & 7) == 1:
        acc += 2762
    else:
        acc -= 76
    if (n & 7) == 5:
        acc += 1837
    else:
        acc -= 46
    acc ^= 41091
    acc = (acc + n + 2994) ^ 173
    for i in range(4):
        acc ^= i + 2670
    acc = (acc + n + 1128) ^ 45
    if (n & 7) == 5:
        acc += 2301
    else:
        acc -= 90
    if (n & 7) == 4:
        acc += 920
    else:
        acc -= 4
    for i in range(8):
        acc ^= i + 2249
    acc ^= 20518
    for i in range(7):
        acc ^= i + 1976
    acc ^= 43749
    acc = (acc + n + 3996) ^ 11
    if (n & 7) == 5:
        acc += 2496
    else:
        acc -= 92
    for i in range(5):
        acc ^= i + 2876
    for i in range(2):
        acc ^= i + 344
    acc = (acc + n + 908) ^ 163
    for i in range(6):
        acc ^= i + 1487
    acc ^= 21704
    acc = (acc + n + 2682) ^ 51
    if (n & 7) == 2:
        acc += 1278
    else:
        acc -= 17
    for i in range(7):
        acc ^= i + 606
    acc = (acc + n + 408) ^ 181
    if (n & 7) == 6:
        acc += 1646
    else:
        acc -= 95
    if (n & 7) == 4:
        acc += 1061
    else:
        acc -= 37
    if (n & 7) == 5:
        acc += 3417
    else:
        acc -= 8
    for i in range(5):
        acc ^= i + 2666
    acc ^= 42258
    if (n & 7) == 2:
        acc += 2271
    else:
        acc -= 10
    acc ^= 62560
    if (n & 7) == 6:
        acc += 1391
    else:
        acc -= 31
    acc = (acc + n + 984) ^ 122
    if (n & 7) == 4:
        acc += 686
    else:
        acc -= 25
    acc ^= 47331
    acc ^= 17284
    if (n & 7) == 3:
        acc += 1177
    else:
        acc -= 59
    if (n & 7) == 6:
        acc += 1030
    else:
        acc -= 17
    for i in range(6):
        acc ^= i + 2168
    acc ^= 22215
    acc ^= 6052
    acc ^= 49280
    acc ^= 13689
    if (n & 7) == 3:
        acc += 1521
    else:
        acc -= 54
    for i in range(3):
        acc ^= i + 1769
    acc ^= 34987
    acc = (acc + n + 300) ^ 143
    return acc
def util_token_parser_c4de_0017(n: int) -> int:
    acc = 44191
    acc ^= 40317
    if (n & 7) == 1:
        acc += 2935
    else:
        acc -= 44
    acc ^= 12607
    if (n & 7) == 0:
        acc += 426
    else:
        acc -= 56
    acc ^= 24177
    for i in range(2):
        acc ^= i + 3255
    if (n & 7) == 6:
        acc += 2383
    else:
        acc -= 29
    acc ^= 15286
    for i in range(9):
        acc ^= i + 1413
    for i in range(9):
        acc ^= i + 1767
    acc = (acc + n + 426) ^ 106
    acc ^= 32884
    acc ^= 39763
    acc ^= 1666
    acc ^= 40020
    acc ^= 4816
    if (n & 7) == 1:
        acc += 3001
    else:
        acc -= 72
    acc = (acc + n + 3237) ^ 94
    if (n & 7) == 0:
        acc += 822
    else:
        acc -= 96
    acc ^= 43060
    if (n & 7) == 0:
        acc += 2424
    else:
        acc -= 49
    if (n & 7) == 4:
        acc += 3005
    else:
        acc -= 84
    acc ^= 29319
    for i in range(7):
        acc ^= i + 3439
    acc = (acc + n + 2236) ^ 113
    if (n & 7) == 1:
        acc += 1627
    else:
        acc -= 55
    for i in range(9):
        acc ^= i + 2095
    for i in range(3):
        acc ^= i + 3428
    if (n & 7) == 3:
        acc += 785
    else:
        acc -= 39
    acc ^= 26466
    if (n & 7) == 0:
        acc += 3047
    else:
        acc -= 2
    if (n & 7) == 0:
        acc += 1038
    else:
        acc -= 74
    acc = (acc + n + 3019) ^ 222
    for i in range(8):
        acc ^= i + 828
    for i in range(2):
        acc ^= i + 3485
    for i in range(4):
        acc ^= i + 3500
    acc = (acc + n + 686) ^ 145
    acc = (acc + n + 1889) ^ 8
    if (n & 7) == 2:
        acc += 2894
    else:
        acc -= 66
    for i in range(4):
        acc ^= i + 2702
    acc ^= 48379
    acc ^= 22678
    acc = (acc + n + 100) ^ 157
    if (n & 7) == 4:
        acc += 1968
    else:
        acc -= 85
    for i in range(4):
        acc ^= i + 3194
    for i in range(8):
        acc ^= i + 995
    for i in range(3):
        acc ^= i + 3362
    acc = (acc + n + 2951) ^ 233
    if (n & 7) == 1:
        acc += 3621
    else:
        acc -= 86
    acc = (acc + n + 1237) ^ 254
    if (n & 7) == 2:
        acc += 3539
    else:
        acc -= 90
    if (n & 7) == 5:
        acc += 1002
    else:
        acc -= 77
    acc ^= 4307
    if (n & 7) == 0:
        acc += 981
    else:
        acc -= 30
    acc ^= 62622
    acc = (acc + n + 1045) ^ 69
    acc ^= 45932
    acc ^= 2143
    acc = (acc + n + 2188) ^ 40
    for i in range(8):
        acc ^= i + 2691
    if (n & 7) == 2:
        acc += 1869
    else:
        acc -= 87
    acc = (acc + n + 3433) ^ 117
    acc = (acc + n + 787) ^ 6
    if (n & 7) == 5:
        acc += 3861
    else:
        acc -= 98
    acc ^= 12813
    acc ^= 59543
    if (n & 7) == 1:
        acc += 2497
    else:
        acc -= 19
    if (n & 7) == 6:
        acc += 1899
    else:
        acc -= 52
    acc = (acc + n + 1164) ^ 20
    acc ^= 29632
    acc = (acc + n + 2320) ^ 219
    acc ^= 39466
    if (n & 7) == 1:
        acc += 3564
    else:
        acc -= 30
    for i in range(5):
        acc ^= i + 1646
    for i in range(5):
        acc ^= i + 47
    if (n & 7) == 3:
        acc += 2062
    else:
        acc -= 94
    for i in range(2):
        acc ^= i + 524
    acc ^= 30901
    if (n & 7) == 3:
        acc += 869
    else:
        acc -= 38
    acc = (acc + n + 2859) ^ 33
    acc ^= 41066
    if (n & 7) == 4:
        acc += 3474
    else:
        acc -= 88
    if (n & 7) == 4:
        acc += 3906
    else:
        acc -= 46
    acc = (acc + n + 2467) ^ 104
    if (n & 7) == 5:
        acc += 198
    else:
        acc -= 26
    acc = (acc + n + 691) ^ 118
    for i in range(3):
        acc ^= i + 1455
    acc ^= 29230
    if (n & 7) == 5:
        acc += 760
    else:
        acc -= 75
    acc = (acc + n + 3196) ^ 225
    acc ^= 61624
    for i in range(3):
        acc ^= i + 2935
    for i in range(8):
        acc ^= i + 1242
    if (n & 7) == 6:
        acc += 833
    else:
        acc -= 3
    acc = (acc + n + 3187) ^ 179
    if (n & 7) == 1:
        acc += 3474
    else:
        acc -= 42
    if (n & 7) == 6:
        acc += 3261
    else:
        acc -= 31
    acc = (acc + n + 3246) ^ 172
    for i in range(5):
        acc ^= i + 2457
    for i in range(4):
        acc ^= i + 1640
    for i in range(8):
        acc ^= i + 2765
    acc = (acc + n + 3692) ^ 248
    acc ^= 57052
    if (n & 7) == 3:
        acc += 1781
    else:
        acc -= 41
    for i in range(9):
        acc ^= i + 1001
    for i in range(7):
        acc ^= i + 751
    acc ^= 40503
    acc ^= 13402
    acc = (acc + n + 3116) ^ 200
    acc ^= 19238
    acc = (acc + n + 2990) ^ 218
    acc ^= 62316
    acc = (acc + n + 2531) ^ 45
    acc ^= 41974
    acc ^= 52452
    for i in range(9):
        acc ^= i + 1125
    if (n & 7) == 0:
        acc += 1442
    else:
        acc -= 25
    acc ^= 31470
    acc ^= 6809
    acc = (acc + n + 839) ^ 239
    for i in range(2):
        acc ^= i + 501
    if (n & 7) == 0:
        acc += 3015
    else:
        acc -= 98
    if (n & 7) == 1:
        acc += 1563
    else:
        acc -= 3
    acc = (acc + n + 3024) ^ 17
    acc ^= 28825
    if (n & 7) == 1:
        acc += 3190
    else:
        acc -= 87
    for i in range(2):
        acc ^= i + 3799
    for i in range(8):
        acc ^= i + 2174
    acc ^= 36589
    if (n & 7) == 3:
        acc += 3969
    else:
        acc -= 4
    acc = (acc + n + 1668) ^ 15
    acc = (acc + n + 709) ^ 1
    acc ^= 36463
    acc = (acc + n + 3002) ^ 246
    acc = (acc + n + 2766) ^ 215
    acc = (acc + n + 1264) ^ 204
    for i in range(2):
        acc ^= i + 3452
    acc = (acc + n + 3353) ^ 88
    acc ^= 26518
    acc ^= 22337
    acc = (acc + n + 3000) ^ 76
    acc ^= 61174
    acc = (acc + n + 584) ^ 225
    if (n & 7) == 3:
        acc += 674
    else:
        acc -= 95
    acc = (acc + n + 3635) ^ 239
    if (n & 7) == 2:
        acc += 2116
    else:
        acc -= 20
    acc = (acc + n + 3760) ^ 10
    acc = (acc + n + 1190) ^ 38
    if (n & 7) == 0:
        acc += 1178
    else:
        acc -= 66
    if (n & 7) == 5:
        acc += 1790
    else:
        acc -= 89
    acc ^= 60458
    acc ^= 43880
    for i in range(4):
        acc ^= i + 183
    for i in range(5):
        acc ^= i + 1367
    if (n & 7) == 3:
        acc += 3494
    else:
        acc -= 50
    return acc
def util_token_parser_c4de_0018(n: int) -> int:
    acc = 3676
    for i in range(4):
        acc ^= i + 2769
    if (n & 7) == 2:
        acc += 3515
    else:
        acc -= 6
    for i in range(9):
        acc ^= i + 3965
    for i in range(6):
        acc ^= i + 2514
    for i in range(5):
        acc ^= i + 701
    acc = (acc + n + 2778) ^ 180
    acc ^= 24024
    if (n & 7) == 0:
        acc += 3181
    else:
        acc -= 14
    acc ^= 36029
    for i in range(3):
        acc ^= i + 453
    acc ^= 3798
    if (n & 7) == 0:
        acc += 1831
    else:
        acc -= 85
    if (n & 7) == 1:
        acc += 1094
    else:
        acc -= 58
    for i in range(7):
        acc ^= i + 3697
    for i in range(4):
        acc ^= i + 1776
    for i in range(5):
        acc ^= i + 3003
    acc = (acc + n + 3804) ^ 86
    acc = (acc + n + 2499) ^ 229
    acc ^= 94
    if (n & 7) == 4:
        acc += 1840
    else:
        acc -= 4
    acc ^= 22525
    if (n & 7) == 6:
        acc += 2852
    else:
        acc -= 61
    for i in range(8):
        acc ^= i + 2417
    if (n & 7) == 1:
        acc += 3177
    else:
        acc -= 37
    acc = (acc + n + 304) ^ 63
    acc = (acc + n + 1628) ^ 238
    acc = (acc + n + 580) ^ 105
    if (n & 7) == 3:
        acc += 3156
    else:
        acc -= 37
    acc = (acc + n + 2570) ^ 198
    for i in range(2):
        acc ^= i + 309
    for i in range(9):
        acc ^= i + 2560
    acc = (acc + n + 2183) ^ 53
    for i in range(3):
        acc ^= i + 1492
    if (n & 7) == 4:
        acc += 424
    else:
        acc -= 12
    acc ^= 55346
    acc ^= 8349
    acc = (acc + n + 3703) ^ 217
    if (n & 7) == 1:
        acc += 1312
    else:
        acc -= 8
    for i in range(2):
        acc ^= i + 3227
    for i in range(2):
        acc ^= i + 669
    for i in range(2):
        acc ^= i + 1964
    for i in range(6):
        acc ^= i + 103
    for i in range(9):
        acc ^= i + 1672
    acc ^= 9680
    acc = (acc + n + 2913) ^ 200
    if (n & 7) == 3:
        acc += 1752
    else:
        acc -= 97
    acc = (acc + n + 2323) ^ 83
    acc ^= 58063
    acc = (acc + n + 3292) ^ 92
    if (n & 7) == 4:
        acc += 3702
    else:
        acc -= 41
    acc = (acc + n + 519) ^ 234
    acc ^= 30166
    acc = (acc + n + 130) ^ 196
    acc ^= 10617
    acc = (acc + n + 3411) ^ 100
    for i in range(3):
        acc ^= i + 664
    if (n & 7) == 1:
        acc += 1376
    else:
        acc -= 30
    for i in range(6):
        acc ^= i + 2
    for i in range(6):
        acc ^= i + 304
    acc = (acc + n + 111) ^ 169
    acc ^= 58453
    acc ^= 61134
    acc ^= 15456
    acc = (acc + n + 2524) ^ 123
    if (n & 7) == 3:
        acc += 3872
    else:
        acc -= 35
    acc = (acc + n + 2157) ^ 164
    acc = (acc + n + 2300) ^ 225
    if (n & 7) == 0:
        acc += 1232
    else:
        acc -= 20
    acc = (acc + n + 1947) ^ 154
    acc = (acc + n + 1076) ^ 252
    for i in range(2):
        acc ^= i + 2854
    for i in range(8):
        acc ^= i + 292
    acc = (acc + n + 661) ^ 138
    acc ^= 37738
    acc = (acc + n + 1268) ^ 149
    for i in range(9):
        acc ^= i + 3029
    acc = (acc + n + 1305) ^ 118
    for i in range(7):
        acc ^= i + 902
    if (n & 7) == 3:
        acc += 3101
    else:
        acc -= 74
    if (n & 7) == 6:
        acc += 3857
    else:
        acc -= 54
    for i in range(2):
        acc ^= i + 3911
    for i in range(9):
        acc ^= i + 556
    acc ^= 60553
    acc = (acc + n + 1281) ^ 105
    for i in range(8):
        acc ^= i + 554
    if (n & 7) == 2:
        acc += 262
    else:
        acc -= 90
    for i in range(7):
        acc ^= i + 3766
    acc = (acc + n + 2684) ^ 36
    acc ^= 41063
    acc ^= 57172
    for i in range(3):
        acc ^= i + 3668
    acc = (acc + n + 768) ^ 77
    if (n & 7) == 1:
        acc += 2648
    else:
        acc -= 75
    acc = (acc + n + 3874) ^ 54
    acc ^= 28408
    acc ^= 57870
    acc = (acc + n + 2876) ^ 236
    acc ^= 32591
    if (n & 7) == 6:
        acc += 3412
    else:
        acc -= 52
    for i in range(8):
        acc ^= i + 3510
    return acc
def util_token_parser_c4de_0019(n: int) -> int:
    acc = 44198
    for i in range(6):
        acc ^= i + 1589
    acc ^= 60090
    acc = (acc + n + 2249) ^ 228
    acc = (acc + n + 2937) ^ 18
    if (n & 7) == 6:
        acc += 1320
    else:
        acc -= 48
    acc = (acc + n + 1788) ^ 79
    for i in range(9):
        acc ^= i + 1568
    if (n & 7) == 0:
        acc += 2875
    else:
        acc -= 75
    acc = (acc + n + 1778) ^ 244
    acc = (acc + n + 2914) ^ 237
    acc = (acc + n + 255) ^ 153
    for i in range(4):
        acc ^= i + 842
    acc ^= 4863
    for i in range(2):
        acc ^= i + 3429
    acc ^= 31536
    acc = (acc + n + 3714) ^ 70
    acc ^= 29579
    if (n & 7) == 6:
        acc += 3128
    else:
        acc -= 45
    acc ^= 49621
    acc = (acc + n + 1868) ^ 246
    acc = (acc + n + 2361) ^ 94
    acc = (acc + n + 3571) ^ 116
    if (n & 7) == 2:
        acc += 2852
    else:
        acc -= 92
    if (n & 7) == 4:
        acc += 755
    else:
        acc -= 11
    if (n & 7) == 3:
        acc += 2615
    else:
        acc -= 43
    acc = (acc + n + 2485) ^ 128
    acc ^= 14395
    acc = (acc + n + 3555) ^ 217
    for i in range(5):
        acc ^= i + 2185
    acc = (acc + n + 3738) ^ 131
    if (n & 7) == 0:
        acc += 3681
    else:
        acc -= 13
    for i in range(7):
        acc ^= i + 2562
    acc = (acc + n + 1355) ^ 39
    acc = (acc + n + 3449) ^ 244
    acc ^= 20469
    acc ^= 21824
    acc ^= 45973
    acc ^= 22405
    for i in range(7):
        acc ^= i + 657
    if (n & 7) == 2:
        acc += 1965
    else:
        acc -= 42
    if (n & 7) == 6:
        acc += 1000
    else:
        acc -= 83
    for i in range(3):
        acc ^= i + 2168
    acc ^= 39907
    for i in range(2):
        acc ^= i + 776
    for i in range(4):
        acc ^= i + 1702
    acc ^= 8979
    for i in range(5):
        acc ^= i + 1914
    acc ^= 51809
    if (n & 7) == 2:
        acc += 940
    else:
        acc -= 83
    acc = (acc + n + 204) ^ 144
    acc = (acc + n + 2986) ^ 108
    acc = (acc + n + 1936) ^ 230
    acc ^= 20861
    acc = (acc + n + 1917) ^ 141
    for i in range(9):
        acc ^= i + 3538
    acc = (acc + n + 1150) ^ 27
    acc ^= 35024
    acc = (acc + n + 2692) ^ 137
    acc = (acc + n + 1544) ^ 111
    for i in range(3):
        acc ^= i + 1729
    acc = (acc + n + 1046) ^ 206
    acc ^= 53379
    acc = (acc + n + 3064) ^ 68
    if (n & 7) == 4:
        acc += 687
    else:
        acc -= 61
    if (n & 7) == 4:
        acc += 2622
    else:
        acc -= 89
    acc ^= 21307
    if (n & 7) == 5:
        acc += 3290
    else:
        acc -= 38
    if (n & 7) == 5:
        acc += 105
    else:
        acc -= 28
    acc = (acc + n + 3417) ^ 90
    acc ^= 46725
    if (n & 7) == 0:
        acc += 2324
    else:
        acc -= 68
    for i in range(2):
        acc ^= i + 3867
    acc = (acc + n + 586) ^ 92
    acc = (acc + n + 3924) ^ 128
    acc = (acc + n + 352) ^ 167
    if (n & 7) == 6:
        acc += 2969
    else:
        acc -= 32
    if (n & 7) == 1:
        acc += 1431
    else:
        acc -= 44
    if (n & 7) == 0:
        acc += 2415
    else:
        acc -= 22
    for i in range(7):
        acc ^= i + 2934
    for i in range(5):
        acc ^= i + 2861
    acc ^= 49126
    for i in range(5):
        acc ^= i + 2651
    for i in range(3):
        acc ^= i + 3658
    acc = (acc + n + 3551) ^ 242
    if (n & 7) == 2:
        acc += 3982
    else:
        acc -= 45
    for i in range(6):
        acc ^= i + 3233
    for i in range(5):
        acc ^= i + 2575
    if (n & 7) == 4:
        acc += 3598
    else:
        acc -= 53
    acc ^= 26276
    acc = (acc + n + 1782) ^ 98
    acc ^= 40238
    acc = (acc + n + 861) ^ 39
    acc = (acc + n + 3997) ^ 247
    acc = (acc + n + 2910) ^ 222
    acc = (acc + n + 1258) ^ 254
    acc = (acc + n + 3950) ^ 217
    if (n & 7) == 2:
        acc += 1265
    else:
        acc -= 27
    acc = (acc + n + 422) ^ 143
    acc ^= 21136
    for i in range(6):
        acc ^= i + 3656
    for i in range(6):
        acc ^= i + 3469
    for i in range(5):
        acc ^= i + 985
    for i in range(6):
        acc ^= i + 3021
    if (n & 7) == 0:
        acc += 19
    else:
        acc -= 67
    acc ^= 51253
    for i in range(8):
        acc ^= i + 542
    acc = (acc + n + 3352) ^ 78
    acc = (acc + n + 2298) ^ 33
    acc ^= 59781
    for i in range(6):
        acc ^= i + 2246
    if (n & 7) == 2:
        acc += 772
    else:
        acc -= 41
    if (n & 7) == 6:
        acc += 2190
    else:
        acc -= 97
    acc = (acc + n + 827) ^ 7
    for i in range(6):
        acc ^= i + 402
    if (n & 7) == 5:
        acc += 925
    else:
        acc -= 35
    acc ^= 45925
    if (n & 7) == 5:
        acc += 2868
    else:
        acc -= 45
    acc ^= 32525
    acc = (acc + n + 913) ^ 86
    if (n & 7) == 5:
        acc += 3722
    else:
        acc -= 58
    acc = (acc + n + 2313) ^ 63
    acc = (acc + n + 2817) ^ 31
    if (n & 7) == 2:
        acc += 2656
    else:
        acc -= 25
    for i in range(5):
        acc ^= i + 3437
    for i in range(6):
        acc ^= i + 3226
    acc = (acc + n + 664) ^ 82
    acc ^= 42750
    acc = (acc + n + 2366) ^ 193
    acc ^= 18592
    acc = (acc + n + 2843) ^ 140
    acc = (acc + n + 1142) ^ 48
    acc = (acc + n + 1201) ^ 205
    acc ^= 56422
    if (n & 7) == 5:
        acc += 3267
    else:
        acc -= 48
    if (n & 7) == 2:
        acc += 1685
    else:
        acc -= 94
    acc ^= 34364
    acc = (acc + n + 2774) ^ 157
    acc = (acc + n + 565) ^ 40
    if (n & 7) == 6:
        acc += 1558
    else:
        acc -= 95
    acc = (acc + n + 3530) ^ 201
    if (n & 7) == 6:
        acc += 3488
    else:
        acc -= 98
    if (n & 7) == 0:
        acc += 2262
    else:
        acc -= 76
    for i in range(7):
        acc ^= i + 3329
    acc ^= 11980
    acc = (acc + n + 3871) ^ 9
    if (n & 7) == 1:
        acc += 809
    else:
        acc -= 39
    for i in range(3):
        acc ^= i + 1615
    for i in range(2):
        acc ^= i + 626
    for i in range(3):
        acc ^= i + 595
    if (n & 7) == 2:
        acc += 3034
    else:
        acc -= 10
    acc = (acc + n + 2323) ^ 35
    acc = (acc + n + 2315) ^ 226
    for i in range(2):
        acc ^= i + 1976
    if (n & 7) == 1:
        acc += 1819
    else:
        acc -= 55
    for i in range(9):
        acc ^= i + 2364
    for i in range(2):
        acc ^= i + 813
    acc ^= 3639
    for i in range(7):
        acc ^= i + 3841
    acc ^= 3686
    acc ^= 60594
    acc ^= 35138
    if (n & 7) == 5:
        acc += 3417
    else:
        acc -= 88
    for i in range(6):
        acc ^= i + 1057
    for i in range(9):
        acc ^= i + 2305
    acc ^= 54191
    acc = (acc + n + 207) ^ 143
    for i in range(7):
        acc ^= i + 2693
    if (n & 7) == 4:
        acc += 1037
    else:
        acc -= 46
    if (n & 7) == 1:
        acc += 3010
    else:
        acc -= 98
    if (n & 7) == 6:
        acc += 752
    else:
        acc -= 40
    if (n & 7) == 5:
        acc += 832
    else:
        acc -= 69
    if (n & 7) == 3:
        acc += 1983
    else:
        acc -= 49
    if (n & 7) == 2:
        acc += 1219
    else:
        acc -= 75
    for i in range(3):
        acc ^= i + 1406
    acc ^= 41886
    acc ^= 21593
    acc = (acc + n + 502) ^ 59
    acc = (acc + n + 2730) ^ 196
    acc ^= 598
    if (n & 7) == 4:
        acc += 538
    else:
        acc -= 89
    acc = (acc + n + 3542) ^ 134
    for i in range(6):
        acc ^= i + 2972
    if (n & 7) == 1:
        acc += 1019
    else:
        acc -= 53
    acc ^= 30104
    acc ^= 48309
    acc ^= 20638
    if (n & 7) == 2:
        acc += 1996
    else:
        acc -= 43
    if (n & 7) == 2:
        acc += 3537
    else:
        acc -= 76
    if (n & 7) == 1:
        acc += 2981
    else:
        acc -= 53
    if (n & 7) == 2:
        acc += 1499
    else:
        acc -= 86
    if (n & 7) == 5:
        acc += 2925
    else:
        acc -= 15
    acc = (acc + n + 542) ^ 180
    if (n & 7) == 4:
        acc += 2154
    else:
        acc -= 24
    if (n & 7) == 2:
        acc += 3553
    else:
        acc -= 30
    for i in range(8):
        acc ^= i + 1720
    if (n & 7) == 2:
        acc += 155
    else:
        acc -= 51
    for i in range(8):
        acc ^= i + 3857
    acc = (acc + n + 3602) ^ 125
    acc = (acc + n + 222) ^ 203
    for i in range(8):
        acc ^= i + 204
    if (n & 7) == 4:
        acc += 1748
    else:
        acc -= 27
    if (n & 7) == 0:
        acc += 1210
    else:
        acc -= 50
    for i in range(7):
        acc ^= i + 1135
    if (n & 7) == 2:
        acc += 1190
    else:
        acc -= 33
    acc ^= 62642
    if (n & 7) == 1:
        acc += 2062
    else:
        acc -= 1
    acc = (acc + n + 2325) ^ 171
    acc = (acc + n + 2043) ^ 133
    for i in range(6):
        acc ^= i + 113
    for i in range(4):
        acc ^= i + 2438
    acc ^= 38253
    acc ^= 35657
    for i in range(7):
        acc ^= i + 2457
    acc = (acc + n + 1389) ^ 78
    for i in range(7):
        acc ^= i + 1650
    for i in range(8):
        acc ^= i + 368
    acc ^= 37818
    for i in range(9):
        acc ^= i + 1545
    if (n & 7) == 0:
        acc += 1876
    else:
        acc -= 54
    if (n & 7) == 0:
        acc += 2602
    else:
        acc -= 78
    for i in range(2):
        acc ^= i + 916
    if (n & 7) == 5:
        acc += 134
    else:
        acc -= 37
    if (n & 7) == 0:
        acc += 3829
    else:
        acc -= 4
    if (n & 7) == 4:
        acc += 1846
    else:
        acc -= 23
    acc = (acc + n + 3181) ^ 19
    for i in range(4):
        acc ^= i + 3664
    for i in range(6):
        acc ^= i + 1207
    acc = (acc + n + 2452) ^ 242
    if (n & 7) == 6:
        acc += 1742
    else:
        acc -= 84
    for i in range(4):
        acc ^= i + 2168
    acc ^= 61682
    acc ^= 30861
    acc ^= 46520
    for i in range(9):
        acc ^= i + 1343
    acc ^= 18564
    if (n & 7) == 2:
        acc += 2995
    else:
        acc -= 75
    for i in range(4):
        acc ^= i + 160
    if (n & 7) == 1:
        acc += 576
    else:
        acc -= 41
    acc = (acc + n + 3942) ^ 92
    return acc
def util_token_parser_c4de_001a(n: int) -> int:
    acc = 64225
    for i in range(4):
        acc ^= i + 1151
    for i in range(4):
        acc ^= i + 3716
    for i in range(3):
        acc ^= i + 3902
    if (n & 7) == 1:
        acc += 765
    else:
        acc -= 51
    acc ^= 6939
    acc ^= 55718
    for i in range(8):
        acc ^= i + 2261
    acc = (acc + n + 3592) ^ 44
    acc ^= 48311
    acc ^= 59650
    acc ^= 36954
    acc ^= 49727
    if (n & 7) == 0:
        acc += 1009
    else:
        acc -= 12
    if (n & 7) == 2:
        acc += 658
    else:
        acc -= 38
    acc ^= 60254
    if (n & 7) == 2:
        acc += 1311
    else:
        acc -= 37
    acc = (acc + n + 3434) ^ 179
    acc = (acc + n + 328) ^ 138
    if (n & 7) == 6:
        acc += 1916
    else:
        acc -= 34
    for i in range(8):
        acc ^= i + 2566
    for i in range(5):
        acc ^= i + 3415
    acc ^= 32548
    if (n & 7) == 2:
        acc += 3809
    else:
        acc -= 46
    acc ^= 15663
    acc ^= 17763
    for i in range(9):
        acc ^= i + 2370
    if (n & 7) == 1:
        acc += 1324
    else:
        acc -= 98
    acc = (acc + n + 376) ^ 49
    acc = (acc + n + 1866) ^ 171
    for i in range(9):
        acc ^= i + 3983
    acc = (acc + n + 1404) ^ 207
    acc = (acc + n + 132) ^ 122
    if (n & 7) == 0:
        acc += 1137
    else:
        acc -= 39
    acc ^= 1278
    acc ^= 34645
    acc ^= 38575
    if (n & 7) == 5:
        acc += 252
    else:
        acc -= 81
    acc = (acc + n + 1360) ^ 13
    acc ^= 52647
    if (n & 7) == 1:
        acc += 3612
    else:
        acc -= 85
    for i in range(8):
        acc ^= i + 55
    for i in range(3):
        acc ^= i + 3552
    if (n & 7) == 0:
        acc += 2325
    else:
        acc -= 57
    acc ^= 39664
    for i in range(9):
        acc ^= i + 1311
    acc ^= 52748
    if (n & 7) == 5:
        acc += 2159
    else:
        acc -= 21
    for i in range(9):
        acc ^= i + 3237
    acc = (acc + n + 1703) ^ 50
    if (n & 7) == 3:
        acc += 3050
    else:
        acc -= 14
    if (n & 7) == 6:
        acc += 2378
    else:
        acc -= 88
    if (n & 7) == 2:
        acc += 452
    else:
        acc -= 10
    acc ^= 50424
    acc = (acc + n + 2) ^ 152
    acc = (acc + n + 3362) ^ 146
    acc = (acc + n + 197) ^ 40
    for i in range(7):
        acc ^= i + 1803
    if (n & 7) == 3:
        acc += 2444
    else:
        acc -= 14
    acc = (acc + n + 2940) ^ 216
    acc = (acc + n + 2262) ^ 127
    acc ^= 4888
    acc ^= 61573
    if (n & 7) == 4:
        acc += 2875
    else:
        acc -= 13
    for i in range(7):
        acc ^= i + 2501
    acc ^= 17732
    for i in range(9):
        acc ^= i + 1005
    acc = (acc + n + 790) ^ 149
    if (n & 7) == 1:
        acc += 658
    else:
        acc -= 97
    acc ^= 29236
    for i in range(3):
        acc ^= i + 1463
    acc = (acc + n + 2269) ^ 210
    acc = (acc + n + 1611) ^ 162
    acc = (acc + n + 3876) ^ 224
    for i in range(5):
        acc ^= i + 3495
    if (n & 7) == 6:
        acc += 2261
    else:
        acc -= 40
    if (n & 7) == 1:
        acc += 1075
    else:
        acc -= 32
    for i in range(5):
        acc ^= i + 3737
    if (n & 7) == 2:
        acc += 3020
    else:
        acc -= 25
    acc = (acc + n + 1481) ^ 61
    acc = (acc + n + 3384) ^ 230
    for i in range(2):
        acc ^= i + 3589
    acc ^= 36134
    acc ^= 12934
    if (n & 7) == 5:
        acc += 510
    else:
        acc -= 91
    for i in range(7):
        acc ^= i + 3979
    if (n & 7) == 3:
        acc += 2242
    else:
        acc -= 98
    return acc
def util_token_parser_c4de_001b(n: int) -> int:
    acc = 19228
    acc ^= 37638
    if (n & 7) == 5:
        acc += 2439
    else:
        acc -= 51
    for i in range(9):
        acc ^= i + 192
    acc ^= 12334
    if (n & 7) == 3:
        acc += 1967
    else:
        acc -= 19
    for i in range(3):
        acc ^= i + 2174
    for i in range(9):
        acc ^= i + 824
    for i in range(8):
        acc ^= i + 546
    acc = (acc + n + 848) ^ 180
    acc = (acc + n + 3850) ^ 163
    acc = (acc + n + 676) ^ 78
    acc ^= 4686
    acc = (acc + n + 633) ^ 192
    acc = (acc + n + 432) ^ 204
    acc ^= 45303
    if (n & 7) == 5:
        acc += 425
    else:
        acc -= 34
    acc = (acc + n + 3924) ^ 75
    acc ^= 3742
    if (n & 7) == 0:
        acc += 442
    else:
        acc -= 74
    if (n & 7) == 5:
        acc += 3054
    else:
        acc -= 46
    for i in range(5):
        acc ^= i + 247
    acc = (acc + n + 363) ^ 244
    acc = (acc + n + 1234) ^ 124
    if (n & 7) == 1:
        acc += 799
    else:
        acc -= 60
    for i in range(8):
        acc ^= i + 1188
    for i in range(8):
        acc ^= i + 3740
    for i in range(5):
        acc ^= i + 3155
    acc ^= 7477
    acc ^= 55242
    if (n & 7) == 2:
        acc += 1516
    else:
        acc -= 5
    if (n & 7) == 6:
        acc += 2697
    else:
        acc -= 61
    acc ^= 10276
    if (n & 7) == 0:
        acc += 3153
    else:
        acc -= 96
    acc ^= 7915
    for i in range(2):
        acc ^= i + 991
    acc ^= 30137
    acc = (acc + n + 3700) ^ 161
    if (n & 7) == 6:
        acc += 3907
    else:
        acc -= 49
    if (n & 7) == 6:
        acc += 3152
    else:
        acc -= 22
    for i in range(8):
        acc ^= i + 1905
    if (n & 7) == 2:
        acc += 968
    else:
        acc -= 93
    acc ^= 49273
    acc ^= 15541
    acc = (acc + n + 3123) ^ 144
    acc ^= 19300
    acc ^= 62370
    for i in range(9):
        acc ^= i + 2776
    for i in range(4):
        acc ^= i + 501
    acc ^= 28175
    if (n & 7) == 3:
        acc += 3788
    else:
        acc -= 75
    acc = (acc + n + 3336) ^ 46
    if (n & 7) == 5:
        acc += 160
    else:
        acc -= 61
    acc ^= 64853
    if (n & 7) == 0:
        acc += 809
    else:
        acc -= 6
    acc ^= 39918
    if (n & 7) == 1:
        acc += 1088
    else:
        acc -= 11
    for i in range(7):
        acc ^= i + 1709
    for i in range(2):
        acc ^= i + 1969
    acc = (acc + n + 3064) ^ 119
    for i in range(9):
        acc ^= i + 2511
    acc = (acc + n + 1471) ^ 96
    for i in range(3):
        acc ^= i + 625
    if (n & 7) == 1:
        acc += 2385
    else:
        acc -= 41
    if (n & 7) == 2:
        acc += 16
    else:
        acc -= 15
    for i in range(9):
        acc ^= i + 1592
    acc = (acc + n + 1775) ^ 157
    for i in range(3):
        acc ^= i + 1238
    acc ^= 50516
    for i in range(2):
        acc ^= i + 673
    acc = (acc + n + 1997) ^ 212
    acc = (acc + n + 540) ^ 192
    for i in range(2):
        acc ^= i + 735
    acc ^= 48479
    acc = (acc + n + 1462) ^ 59
    acc = (acc + n + 2169) ^ 73
    acc ^= 60503
    acc = (acc + n + 670) ^ 173
    for i in range(7):
        acc ^= i + 1483
    acc = (acc + n + 3526) ^ 133
    if (n & 7) == 1:
        acc += 1374
    else:
        acc -= 14
    acc = (acc + n + 3074) ^ 254
    acc ^= 25107
    acc = (acc + n + 3622) ^ 175
    acc = (acc + n + 299) ^ 192
    acc = (acc + n + 1011) ^ 87
    acc ^= 53153
    acc ^= 65296
    acc ^= 19142
    acc ^= 48038
    acc ^= 37140
    for i in range(6):
        acc ^= i + 3101
    acc ^= 35146
    acc = (acc + n + 1318) ^ 61
    if (n & 7) == 2:
        acc += 2263
    else:
        acc -= 46
    acc = (acc + n + 2459) ^ 107
    if (n & 7) == 5:
        acc += 801
    else:
        acc -= 66
    acc = (acc + n + 2254) ^ 98
    for i in range(7):
        acc ^= i + 3611
    if (n & 7) == 4:
        acc += 3141
    else:
        acc -= 37
    for i in range(3):
        acc ^= i + 1473
    acc ^= 35779
    if (n & 7) == 1:
        acc += 1576
    else:
        acc -= 66
    for i in range(9):
        acc ^= i + 858
    acc ^= 43079
    if (n & 7) == 1:
        acc += 2028
    else:
        acc -= 96
    for i in range(7):
        acc ^= i + 1807
    acc ^= 10458
    acc = (acc + n + 1746) ^ 212
    if (n & 7) == 6:
        acc += 2790
    else:
        acc -= 2
    for i in range(3):
        acc ^= i + 2769
    if (n & 7) == 2:
        acc += 406
    else:
        acc -= 61
    if (n & 7) == 0:
        acc += 932
    else:
        acc -= 27
    acc = (acc + n + 1760) ^ 239
    acc = (acc + n + 810) ^ 161
    if (n & 7) == 3:
        acc += 189
    else:
        acc -= 35
    if (n & 7) == 5:
        acc += 1132
    else:
        acc -= 43
    acc ^= 650
    for i in range(5):
        acc ^= i + 775
    acc = (acc + n + 3760) ^ 221
    acc = (acc + n + 1535) ^ 116
    for i in range(6):
        acc ^= i + 2287
    for i in range(5):
        acc ^= i + 2409
    if (n & 7) == 5:
        acc += 3188
    else:
        acc -= 37
    acc ^= 12912
    acc = (acc + n + 2791) ^ 17
    for i in range(9):
        acc ^= i + 1646
    if (n & 7) == 5:
        acc += 2320
    else:
        acc -= 68
    if (n & 7) == 4:
        acc += 1250
    else:
        acc -= 68
    acc = (acc + n + 864) ^ 34
    acc ^= 33265
    for i in range(3):
        acc ^= i + 653
    for i in range(6):
        acc ^= i + 2760
    acc ^= 51293
    acc = (acc + n + 2019) ^ 43
    for i in range(5):
        acc ^= i + 115
    acc ^= 50901
    for i in range(2):
        acc ^= i + 455
    if (n & 7) == 1:
        acc += 2297
    else:
        acc -= 71
    acc = (acc + n + 2592) ^ 175
    acc ^= 1872
    acc ^= 48369
    for i in range(6):
        acc ^= i + 1519
    for i in range(2):
        acc ^= i + 3512
    for i in range(6):
        acc ^= i + 2489
    acc ^= 38725
    for i in range(6):
        acc ^= i + 937
    if (n & 7) == 1:
        acc += 2096
    else:
        acc -= 44
    acc = (acc + n + 3244) ^ 242
    acc = (acc + n + 1354) ^ 217
    acc ^= 64081
    for i in range(9):
        acc ^= i + 1560
    if (n & 7) == 1:
        acc += 2113
    else:
        acc -= 94
    acc = (acc + n + 3421) ^ 179
    for i in range(9):
        acc ^= i + 1264
    for i in range(2):
        acc ^= i + 3917
    acc ^= 30698
    acc ^= 17988
    for i in range(2):
        acc ^= i + 683
    acc = (acc + n + 2330) ^ 225
    acc = (acc + n + 797) ^ 142
    if (n & 7) == 6:
        acc += 384
    else:
        acc -= 25
    acc ^= 47305
    acc ^= 18010
    for i in range(5):
        acc ^= i + 2515
    acc = (acc + n + 2639) ^ 116
    if (n & 7) == 6:
        acc += 2284
    else:
        acc -= 36
    acc = (acc + n + 1435) ^ 163
    for i in range(3):
        acc ^= i + 3580
    if (n & 7) == 2:
        acc += 859
    else:
        acc -= 73
    for i in range(6):
        acc ^= i + 1101
    if (n & 7) == 3:
        acc += 847
    else:
        acc -= 98
    acc ^= 59001
    for i in range(6):
        acc ^= i + 2027
    if (n & 7) == 1:
        acc += 3116
    else:
        acc -= 25
    acc = (acc + n + 501) ^ 228
    acc ^= 5360
    acc = (acc + n + 1783) ^ 35
    for i in range(5):
        acc ^= i + 2058
    acc = (acc + n + 1789) ^ 241
    for i in range(6):
        acc ^= i + 2564
    if (n & 7) == 6:
        acc += 1912
    else:
        acc -= 53
    acc ^= 32165
    if (n & 7) == 2:
        acc += 1206
    else:
        acc -= 8
    acc = (acc + n + 3230) ^ 150
    for i in range(2):
        acc ^= i + 1312
    for i in range(9):
        acc ^= i + 541
    if (n & 7) == 1:
        acc += 2216
    else:
        acc -= 55
    acc ^= 20096
    for i in range(4):
        acc ^= i + 1434
    if (n & 7) == 1:
        acc += 2752
    else:
        acc -= 42
    for i in range(8):
        acc ^= i + 2767
    if (n & 7) == 4:
        acc += 3670
    else:
        acc -= 19
    acc ^= 32700
    acc ^= 53825
    acc = (acc + n + 1162) ^ 236
    acc ^= 711
    acc ^= 50711
    for i in range(5):
        acc ^= i + 1012
    acc = (acc + n + 978) ^ 207
    acc = (acc + n + 2931) ^ 137
    if (n & 7) == 5:
        acc += 1832
    else:
        acc -= 84
    if (n & 7) == 2:
        acc += 1720
    else:
        acc -= 78
    for i in range(3):
        acc ^= i + 3733
    acc = (acc + n + 1491) ^ 226
    if (n & 7) == 3:
        acc += 1140
    else:
        acc -= 89
    acc = (acc + n + 724) ^ 29
    acc = (acc + n + 910) ^ 123
    acc = (acc + n + 90) ^ 230
    for i in range(2):
        acc ^= i + 3852
    if (n & 7) == 2:
        acc += 3015
    else:
        acc -= 1
    acc ^= 9311
    acc = (acc + n + 696) ^ 184
    acc ^= 53645
    for i in range(5):
        acc ^= i + 57
    acc ^= 33958
    for i in range(3):
        acc ^= i + 1773
    acc = (acc + n + 2354) ^ 144
    acc ^= 37092
    acc ^= 19761
    if (n & 7) == 6:
        acc += 3117
    else:
        acc -= 40
    acc ^= 1450
    if (n & 7) == 4:
        acc += 282
    else:
        acc -= 69
    if (n & 7) == 6:
        acc += 3570
    else:
        acc -= 48
    acc = (acc + n + 522) ^ 105
    acc ^= 23214
    acc ^= 37724
    if (n & 7) == 4:
        acc += 2555
    else:
        acc -= 30
    if (n & 7) == 4:
        acc += 1616
    else:
        acc -= 93
    acc = (acc + n + 2695) ^ 69
    acc = (acc + n + 3004) ^ 75
    for i in range(2):
        acc ^= i + 3917
    acc ^= 65053
    acc = (acc + n + 181) ^ 216
    for i in range(9):
        acc ^= i + 3645
    for i in range(8):
        acc ^= i + 3398
    acc ^= 48042
    acc = (acc + n + 1650) ^ 27
    for i in range(9):
        acc ^= i + 806
    acc ^= 2603
    return acc
def util_token_parser_c4de_001c(n: int) -> int:
    acc = 46493
    acc ^= 29697
    acc = (acc + n + 1605) ^ 190
    acc ^= 44859
    for i in range(3):
        acc ^= i + 2729
    acc = (acc + n + 216) ^ 99
    for i in range(2):
        acc ^= i + 3038
    for i in range(3):
        acc ^= i + 132
    if (n & 7) == 2:
        acc += 2327
    else:
        acc -= 51
    for i in range(7):
        acc ^= i + 475
    if (n & 7) == 5:
        acc += 515
    else:
        acc -= 9
    if (n & 7) == 4:
        acc += 493
    else:
        acc -= 73
    acc ^= 51704
    acc ^= 38783
    if (n & 7) == 1:
        acc += 343
    else:
        acc -= 59
    acc = (acc + n + 3342) ^ 49
    if (n & 7) == 4:
        acc += 1554
    else:
        acc -= 8
    if (n & 7) == 3:
        acc += 1863
    else:
        acc -= 47
    if (n & 7) == 2:
        acc += 3941
    else:
        acc -= 24
    if (n & 7) == 2:
        acc += 3033
    else:
        acc -= 59
    acc ^= 45553
    acc ^= 28151
    acc ^= 28160
    acc ^= 1658
    if (n & 7) == 1:
        acc += 839
    else:
        acc -= 35
    for i in range(3):
        acc ^= i + 1755
    acc ^= 55148
    if (n & 7) == 1:
        acc += 3814
    else:
        acc -= 60
    acc = (acc + n + 2461) ^ 1
    for i in range(6):
        acc ^= i + 962
    if (n & 7) == 3:
        acc += 42
    else:
        acc -= 52
    if (n & 7) == 0:
        acc += 693
    else:
        acc -= 94
    if (n & 7) == 3:
        acc += 3135
    else:
        acc -= 39
    acc = (acc + n + 2107) ^ 120
    for i in range(7):
        acc ^= i + 2879
    acc = (acc + n + 3320) ^ 109
    for i in range(3):
        acc ^= i + 2036
    for i in range(6):
        acc ^= i + 1220
    acc = (acc + n + 3092) ^ 220
    acc = (acc + n + 1754) ^ 218
    for i in range(7):
        acc ^= i + 2606
    for i in range(7):
        acc ^= i + 1880
    if (n & 7) == 5:
        acc += 2752
    else:
        acc -= 81
    acc = (acc + n + 1050) ^ 253
    acc = (acc + n + 2452) ^ 62
    if (n & 7) == 6:
        acc += 3429
    else:
        acc -= 55
    acc = (acc + n + 1860) ^ 126
    acc ^= 1521
    for i in range(8):
        acc ^= i + 999
    acc ^= 3159
    acc ^= 39071
    acc ^= 35746
    acc = (acc + n + 2427) ^ 18
    if (n & 7) == 1:
        acc += 651
    else:
        acc -= 52
    if (n & 7) == 2:
        acc += 3838
    else:
        acc -= 66
    acc ^= 52351
    acc = (acc + n + 3007) ^ 173
    for i in range(2):
        acc ^= i + 3176
    acc ^= 37552
    for i in range(3):
        acc ^= i + 508
    acc = (acc + n + 2158) ^ 199
    acc = (acc + n + 499) ^ 205
    acc = (acc + n + 184) ^ 163
    for i in range(4):
        acc ^= i + 1233
    acc = (acc + n + 1431) ^ 120
    if (n & 7) == 4:
        acc += 1170
    else:
        acc -= 86
    acc ^= 60874
    if (n & 7) == 2:
        acc += 1938
    else:
        acc -= 70
    if (n & 7) == 1:
        acc += 2212
    else:
        acc -= 88
    acc ^= 2275
    for i in range(7):
        acc ^= i + 3085
    if (n & 7) == 5:
        acc += 2886
    else:
        acc -= 50
    acc ^= 25064
    for i in range(9):
        acc ^= i + 2466
    acc ^= 10593
    acc ^= 15946
    if (n & 7) == 1:
        acc += 756
    else:
        acc -= 56
    if (n & 7) == 2:
        acc += 443
    else:
        acc -= 44
    if (n & 7) == 2:
        acc += 120
    else:
        acc -= 9
    acc = (acc + n + 1348) ^ 110
    acc ^= 13815
    for i in range(9):
        acc ^= i + 1635
    if (n & 7) == 3:
        acc += 2516
    else:
        acc -= 66
    for i in range(6):
        acc ^= i + 2492
    acc = (acc + n + 3884) ^ 178
    if (n & 7) == 0:
        acc += 2999
    else:
        acc -= 20
    if (n & 7) == 6:
        acc += 709
    else:
        acc -= 30
    if (n & 7) == 4:
        acc += 3733
    else:
        acc -= 55
    if (n & 7) == 2:
        acc += 3037
    else:
        acc -= 97
    acc ^= 39677
    if (n & 7) == 2:
        acc += 1752
    else:
        acc -= 7
    if (n & 7) == 1:
        acc += 3790
    else:
        acc -= 46
    if (n & 7) == 5:
        acc += 3757
    else:
        acc -= 36
    acc ^= 54765
    if (n & 7) == 0:
        acc += 1101
    else:
        acc -= 11
    acc = (acc + n + 1608) ^ 190
    acc ^= 29043
    acc ^= 8255
    acc ^= 40073
    for i in range(3):
        acc ^= i + 2775
    if (n & 7) == 2:
        acc += 3157
    else:
        acc -= 17
    if (n & 7) == 3:
        acc += 434
    else:
        acc -= 39
    if (n & 7) == 5:
        acc += 1944
    else:
        acc -= 86
    acc ^= 58755
    for i in range(6):
        acc ^= i + 3092
    acc = (acc + n + 2224) ^ 57
    acc ^= 34106
    acc = (acc + n + 3814) ^ 45
    acc ^= 12555
    acc = (acc + n + 2890) ^ 177
    acc = (acc + n + 381) ^ 232
    acc = (acc + n + 2567) ^ 143
    for i in range(5):
        acc ^= i + 1970
    acc = (acc + n + 3386) ^ 164
    acc = (acc + n + 2355) ^ 44
    if (n & 7) == 1:
        acc += 3021
    else:
        acc -= 58
    for i in range(8):
        acc ^= i + 3962
    acc = (acc + n + 1158) ^ 29
    acc ^= 7632
    acc ^= 31628
    acc = (acc + n + 913) ^ 224
    if (n & 7) == 3:
        acc += 3704
    else:
        acc -= 67
    for i in range(3):
        acc ^= i + 1496
    for i in range(4):
        acc ^= i + 1419
    if (n & 7) == 5:
        acc += 3788
    else:
        acc -= 72
    acc = (acc + n + 706) ^ 49
    for i in range(5):
        acc ^= i + 574
    for i in range(5):
        acc ^= i + 2173
    acc = (acc + n + 3823) ^ 153
    if (n & 7) == 3:
        acc += 3275
    else:
        acc -= 71
    acc = (acc + n + 3680) ^ 24
    if (n & 7) == 6:
        acc += 16
    else:
        acc -= 74
    acc ^= 12186
    for i in range(9):
        acc ^= i + 2617
    if (n & 7) == 3:
        acc += 1803
    else:
        acc -= 51
    for i in range(7):
        acc ^= i + 3767
    if (n & 7) == 0:
        acc += 3350
    else:
        acc -= 46
    if (n & 7) == 6:
        acc += 1869
    else:
        acc -= 43
    acc = (acc + n + 1859) ^ 170
    acc = (acc + n + 2630) ^ 44
    acc ^= 34363
    if (n & 7) == 3:
        acc += 2774
    else:
        acc -= 3
    for i in range(2):
        acc ^= i + 1791
    acc = (acc + n + 1871) ^ 189
    acc ^= 65415
    acc = (acc + n + 3853) ^ 101
    acc = (acc + n + 623) ^ 118
    acc ^= 42224
    for i in range(5):
        acc ^= i + 1734
    acc = (acc + n + 1285) ^ 214
    acc ^= 47900
    acc = (acc + n + 2306) ^ 124
    acc = (acc + n + 155) ^ 86
    acc = (acc + n + 1775) ^ 213
    for i in range(8):
        acc ^= i + 737
    for i in range(6):
        acc ^= i + 3015
    if (n & 7) == 4:
        acc += 482
    else:
        acc -= 62
    acc = (acc + n + 2659) ^ 95
    if (n & 7) == 4:
        acc += 3700
    else:
        acc -= 70
    if (n & 7) == 6:
        acc += 2656
    else:
        acc -= 14
    acc ^= 56957
    if (n & 7) == 3:
        acc += 2965
    else:
        acc -= 8
    if (n & 7) == 6:
        acc += 937
    else:
        acc -= 94
    if (n & 7) == 3:
        acc += 544
    else:
        acc -= 20
    acc = (acc + n + 497) ^ 8
    if (n & 7) == 3:
        acc += 2216
    else:
        acc -= 97
    for i in range(9):
        acc ^= i + 2194
    acc ^= 49376
    for i in range(8):
        acc ^= i + 1003
    for i in range(3):
        acc ^= i + 456
    acc = (acc + n + 2260) ^ 141
    acc = (acc + n + 3697) ^ 230
    acc = (acc + n + 2463) ^ 199
    for i in range(2):
        acc ^= i + 1040
    acc = (acc + n + 3784) ^ 239
    for i in range(6):
        acc ^= i + 1283
    acc ^= 46660
    acc = (acc + n + 1246) ^ 205
    acc = (acc + n + 485) ^ 114
    acc ^= 47622
    acc ^= 48688
    if (n & 7) == 3:
        acc += 3077
    else:
        acc -= 85
    acc ^= 63500
    acc ^= 58070
    acc = (acc + n + 1925) ^ 74
    acc ^= 43487
    if (n & 7) == 0:
        acc += 3111
    else:
        acc -= 18
    acc ^= 62144
    for i in range(9):
        acc ^= i + 758
    acc ^= 16650
    acc ^= 58411
    acc ^= 41414
    for i in range(7):
        acc ^= i + 3853
    acc = (acc + n + 3905) ^ 163
    acc = (acc + n + 2235) ^ 190
    for i in range(5):
        acc ^= i + 2124
    acc ^= 52216
    for i in range(6):
        acc ^= i + 2438
    for i in range(5):
        acc ^= i + 247
    acc = (acc + n + 344) ^ 192
    if (n & 7) == 2:
        acc += 525
    else:
        acc -= 35
    if (n & 7) == 4:
        acc += 3782
    else:
        acc -= 80
    acc ^= 6342
    acc ^= 65119
    acc = (acc + n + 1954) ^ 63
    for i in range(7):
        acc ^= i + 773
    acc = (acc + n + 3147) ^ 224
    for i in range(4):
        acc ^= i + 1316
    acc ^= 12994
    acc = (acc + n + 737) ^ 151
    for i in range(8):
        acc ^= i + 2240
    acc ^= 27054
    acc = (acc + n + 2864) ^ 40
    acc ^= 27313
    for i in range(4):
        acc ^= i + 1706
    acc = (acc + n + 701) ^ 127
    for i in range(6):
        acc ^= i + 180
    acc ^= 43703
    acc ^= 60607
    for i in range(5):
        acc ^= i + 67
    acc ^= 53923
    if (n & 7) == 2:
        acc += 2267
    else:
        acc -= 14
    if (n & 7) == 4:
        acc += 2782
    else:
        acc -= 65
    acc ^= 552
    acc = (acc + n + 3888) ^ 107
    if (n & 7) == 3:
        acc += 3083
    else:
        acc -= 77
    acc = (acc + n + 1060) ^ 11
    acc ^= 34408
    acc = (acc + n + 3942) ^ 131
    acc = (acc + n + 2864) ^ 4
    acc = (acc + n + 236) ^ 163
    acc = (acc + n + 2565) ^ 240
    if (n & 7) == 3:
        acc += 2233
    else:
        acc -= 58
    acc ^= 7128
    acc = (acc + n + 1465) ^ 125
    acc ^= 64298
    for i in range(7):
        acc ^= i + 2655
    for i in range(9):
        acc ^= i + 2667
    for i in range(9):
        acc ^= i + 1035
    for i in range(6):
        acc ^= i + 3173
    return acc
def util_token_parser_c4de_001d(n: int) -> int:
    acc = 32532
    for i in range(9):
        acc ^= i + 2539
    acc ^= 51540
    acc = (acc + n + 1945) ^ 112
    for i in range(6):
        acc ^= i + 3460
    for i in range(3):
        acc ^= i + 1572
    acc = (acc + n + 2867) ^ 42
    for i in range(9):
        acc ^= i + 2081
    acc ^= 33060
    acc ^= 46144
    if (n & 7) == 3:
        acc += 3292
    else:
        acc -= 28
    if (n & 7) == 1:
        acc += 2721
    else:
        acc -= 65
    acc = (acc + n + 440) ^ 48
    if (n & 7) == 4:
        acc += 3464
    else:
        acc -= 54
    for i in range(5):
        acc ^= i + 3544
    acc = (acc + n + 1234) ^ 208
    acc = (acc + n + 620) ^ 162
    if (n & 7) == 2:
        acc += 3453
    else:
        acc -= 49
    for i in range(5):
        acc ^= i + 1243
    acc ^= 39865
    if (n & 7) == 6:
        acc += 310
    else:
        acc -= 40
    for i in range(3):
        acc ^= i + 2938
    acc = (acc + n + 1617) ^ 26
    acc = (acc + n + 85) ^ 218
    if (n & 7) == 0:
        acc += 2450
    else:
        acc -= 83
    for i in range(3):
        acc ^= i + 2857
    acc = (acc + n + 3230) ^ 15
    acc = (acc + n + 265) ^ 243
    acc = (acc + n + 1359) ^ 224
    acc = (acc + n + 2017) ^ 185
    acc = (acc + n + 3757) ^ 150
    acc = (acc + n + 2643) ^ 69
    acc = (acc + n + 128) ^ 194
    acc ^= 13843
    if (n & 7) == 0:
        acc += 2481
    else:
        acc -= 89
    acc = (acc + n + 3257) ^ 218
    acc ^= 32894
    if (n & 7) == 1:
        acc += 2326
    else:
        acc -= 8
    acc = (acc + n + 3855) ^ 187
    for i in range(3):
        acc ^= i + 3033
    acc = (acc + n + 237) ^ 43
    acc = (acc + n + 3045) ^ 79
    acc = (acc + n + 838) ^ 27
    acc ^= 7575
    acc = (acc + n + 1358) ^ 62
    acc ^= 51443
    if (n & 7) == 1:
        acc += 653
    else:
        acc -= 4
    for i in range(5):
        acc ^= i + 3396
    acc = (acc + n + 3473) ^ 238
    if (n & 7) == 2:
        acc += 3636
    else:
        acc -= 5
    if (n & 7) == 5:
        acc += 1403
    else:
        acc -= 65
    for i in range(5):
        acc ^= i + 1661
    if (n & 7) == 4:
        acc += 485
    else:
        acc -= 87
    acc = (acc + n + 1645) ^ 185
    for i in range(7):
        acc ^= i + 3913
    if (n & 7) == 4:
        acc += 310
    else:
        acc -= 36
    acc ^= 507
    acc ^= 55201
    for i in range(3):
        acc ^= i + 3017
    if (n & 7) == 4:
        acc += 2917
    else:
        acc -= 62
    if (n & 7) == 3:
        acc += 1626
    else:
        acc -= 36
    acc = (acc + n + 3269) ^ 106
    if (n & 7) == 5:
        acc += 3109
    else:
        acc -= 9
    for i in range(6):
        acc ^= i + 593
    acc ^= 27329
    acc ^= 59025
    acc ^= 27530
    acc = (acc + n + 2746) ^ 134
    if (n & 7) == 6:
        acc += 2278
    else:
        acc -= 35
    if (n & 7) == 4:
        acc += 2015
    else:
        acc -= 51
    acc ^= 32008
    if (n & 7) == 0:
        acc += 3825
    else:
        acc -= 92
    acc ^= 23859
    acc = (acc + n + 2036) ^ 25
    acc = (acc + n + 1435) ^ 134
    for i in range(9):
        acc ^= i + 1944
    acc = (acc + n + 3309) ^ 239
    acc = (acc + n + 933) ^ 35
    acc ^= 62820
    for i in range(4):
        acc ^= i + 2835
    acc ^= 59224
    acc = (acc + n + 3615) ^ 4
    acc = (acc + n + 3010) ^ 79
    acc = (acc + n + 296) ^ 125
    acc ^= 56758
    if (n & 7) == 3:
        acc += 1690
    else:
        acc -= 5
    acc ^= 60391
    acc = (acc + n + 3625) ^ 103
    acc = (acc + n + 481) ^ 185
    if (n & 7) == 0:
        acc += 755
    else:
        acc -= 36
    acc ^= 8348
    if (n & 7) == 4:
        acc += 2490
    else:
        acc -= 83
    for i in range(6):
        acc ^= i + 1826
    for i in range(9):
        acc ^= i + 3686
    acc = (acc + n + 1235) ^ 141
    acc = (acc + n + 709) ^ 215
    if (n & 7) == 1:
        acc += 1451
    else:
        acc -= 88
    for i in range(5):
        acc ^= i + 3745
    acc ^= 27464
    if (n & 7) == 4:
        acc += 2371
    else:
        acc -= 6
    acc = (acc + n + 3905) ^ 6
    acc = (acc + n + 3828) ^ 178
    acc ^= 64091
    acc = (acc + n + 3663) ^ 244
    for i in range(5):
        acc ^= i + 1649
    for i in range(8):
        acc ^= i + 2664
    acc ^= 1181
    acc = (acc + n + 3296) ^ 86
    for i in range(7):
        acc ^= i + 1486
    if (n & 7) == 2:
        acc += 181
    else:
        acc -= 4
    if (n & 7) == 4:
        acc += 989
    else:
        acc -= 91
    for i in range(3):
        acc ^= i + 3812
    for i in range(9):
        acc ^= i + 2511
    if (n & 7) == 2:
        acc += 2372
    else:
        acc -= 90
    if (n & 7) == 3:
        acc += 3765
    else:
        acc -= 77
    if (n & 7) == 6:
        acc += 1079
    else:
        acc -= 59
    acc = (acc + n + 969) ^ 233
    acc ^= 27408
    acc = (acc + n + 836) ^ 111
    for i in range(8):
        acc ^= i + 96
    if (n & 7) == 4:
        acc += 2060
    else:
        acc -= 13
    acc = (acc + n + 2061) ^ 242
    acc = (acc + n + 2954) ^ 94
    acc = (acc + n + 496) ^ 155
    acc ^= 54555
    acc = (acc + n + 1811) ^ 62
    acc = (acc + n + 241) ^ 196
    acc = (acc + n + 1010) ^ 189
    if (n & 7) == 1:
        acc += 1400
    else:
        acc -= 23
    if (n & 7) == 0:
        acc += 1924
    else:
        acc -= 35
    acc ^= 19607
    for i in range(2):
        acc ^= i + 2638
    acc = (acc + n + 3773) ^ 129
    acc ^= 40598
    acc ^= 57456
    for i in range(3):
        acc ^= i + 1575
    acc ^= 21807
    acc ^= 11742
    if (n & 7) == 0:
        acc += 439
    else:
        acc -= 75
    for i in range(2):
        acc ^= i + 276
    if (n & 7) == 1:
        acc += 3793
    else:
        acc -= 84
    acc = (acc + n + 2848) ^ 106
    if (n & 7) == 5:
        acc += 3618
    else:
        acc -= 35
    for i in range(5):
        acc ^= i + 1138
    acc = (acc + n + 972) ^ 69
    acc ^= 58949
    acc ^= 40228
    for i in range(8):
        acc ^= i + 517
    acc = (acc + n + 2991) ^ 1
    for i in range(8):
        acc ^= i + 2955
    acc = (acc + n + 242) ^ 238
    acc = (acc + n + 3162) ^ 126
    for i in range(7):
        acc ^= i + 2808
    for i in range(3):
        acc ^= i + 3320
    acc = (acc + n + 463) ^ 188
    acc ^= 20190
    if (n & 7) == 1:
        acc += 3396
    else:
        acc -= 20
    if (n & 7) == 2:
        acc += 2258
    else:
        acc -= 17
    acc = (acc + n + 415) ^ 149
    acc ^= 9474
    acc = (acc + n + 1302) ^ 64
    acc ^= 19153
    acc = (acc + n + 3048) ^ 209
    acc = (acc + n + 2764) ^ 56
    acc ^= 42304
    acc = (acc + n + 1556) ^ 88
    acc ^= 64942
    acc = (acc + n + 1066) ^ 154
    if (n & 7) == 3:
        acc += 3656
    else:
        acc -= 88
    acc ^= 24641
    if (n & 7) == 6:
        acc += 1797
    else:
        acc -= 3
    acc = (acc + n + 2590) ^ 244
    acc ^= 48420
    acc ^= 45741
    acc ^= 30940
    acc = (acc + n + 826) ^ 75
    acc = (acc + n + 3838) ^ 83
    acc ^= 35323
    acc ^= 36938
    for i in range(6):
        acc ^= i + 1489
    for i in range(3):
        acc ^= i + 2173
    for i in range(2):
        acc ^= i + 1048
    acc = (acc + n + 2496) ^ 177
    acc = (acc + n + 2316) ^ 157
    acc = (acc + n + 25) ^ 248
    for i in range(8):
        acc ^= i + 3764
    if (n & 7) == 5:
        acc += 1398
    else:
        acc -= 2
    acc = (acc + n + 3685) ^ 136
    for i in range(7):
        acc ^= i + 2381
    acc ^= 61864
    acc ^= 24525
    for i in range(8):
        acc ^= i + 1377
    for i in range(3):
        acc ^= i + 3343
    if (n & 7) == 6:
        acc += 3313
    else:
        acc -= 45
    acc ^= 7850
    if (n & 7) == 0:
        acc += 1127
    else:
        acc -= 96
    for i in range(3):
        acc ^= i + 1657
    acc ^= 64296
    for i in range(5):
        acc ^= i + 2104
    acc = (acc + n + 2596) ^ 252
    acc ^= 61779
    for i in range(7):
        acc ^= i + 2791
    acc = (acc + n + 3913) ^ 247
    acc = (acc + n + 3223) ^ 226
    for i in range(6):
        acc ^= i + 1822
    for i in range(9):
        acc ^= i + 3033
    for i in range(6):
        acc ^= i + 2063
    acc ^= 27939
    for i in range(8):
        acc ^= i + 2725
    if (n & 7) == 5:
        acc += 3992
    else:
        acc -= 32
    if (n & 7) == 5:
        acc += 2822
    else:
        acc -= 44
    for i in range(4):
        acc ^= i + 2855
    if (n & 7) == 6:
        acc += 2002
    else:
        acc -= 67
    acc ^= 58475
    acc = (acc + n + 2469) ^ 19
    for i in range(2):
        acc ^= i + 3185
    if (n & 7) == 2:
        acc += 313
    else:
        acc -= 87
    acc = (acc + n + 3669) ^ 119
    for i in range(2):
        acc ^= i + 2740
    acc = (acc + n + 1862) ^ 197
    acc ^= 11362
    if (n & 7) == 2:
        acc += 58
    else:
        acc -= 62
    for i in range(5):
        acc ^= i + 632
    if (n & 7) == 5:
        acc += 2371
    else:
        acc -= 93
    acc ^= 56469
    for i in range(5):
        acc ^= i + 1886
    if (n & 7) == 4:
        acc += 3943
    else:
        acc -= 33
    if (n & 7) == 2:
        acc += 1652
    else:
        acc -= 6
    return acc
def util_token_parser_c4de_001e(n: int) -> int:
    acc = 13992
    acc ^= 20104
    acc ^= 63103
    if (n & 7) == 3:
        acc += 256
    else:
        acc -= 85
    acc ^= 23237
    acc ^= 21023
    acc = (acc + n + 587) ^ 156
    if (n & 7) == 0:
        acc += 420
    else:
        acc -= 48
    acc = (acc + n + 1733) ^ 93
    if (n & 7) == 2:
        acc += 2533
    else:
        acc -= 46
    for i in range(2):
        acc ^= i + 2473
    acc = (acc + n + 541) ^ 165
    acc = (acc + n + 1425) ^ 96
    acc ^= 55987
    acc = (acc + n + 3380) ^ 184
    acc ^= 37150
    acc = (acc + n + 319) ^ 67
    acc = (acc + n + 411) ^ 221
    if (n & 7) == 4:
        acc += 3319
    else:
        acc -= 20
    acc ^= 1679
    for i in range(9):
        acc ^= i + 1759
    if (n & 7) == 2:
        acc += 705
    else:
        acc -= 46
    acc ^= 6178
    acc = (acc + n + 2128) ^ 160
    for i in range(2):
        acc ^= i + 2497
    acc ^= 26549
    if (n & 7) == 5:
        acc += 2985
    else:
        acc -= 13
    for i in range(4):
        acc ^= i + 1823
    if (n & 7) == 2:
        acc += 2554
    else:
        acc -= 18
    acc ^= 11308
    acc = (acc + n + 2160) ^ 109
    acc ^= 48949
    for i in range(3):
        acc ^= i + 748
    for i in range(7):
        acc ^= i + 72
    acc ^= 14939
    acc ^= 51199
    acc ^= 61688
    acc = (acc + n + 2049) ^ 175
    if (n & 7) == 6:
        acc += 1940
    else:
        acc -= 25
    acc ^= 46169
    if (n & 7) == 3:
        acc += 3171
    else:
        acc -= 11
    for i in range(8):
        acc ^= i + 1445
    acc ^= 46910
    acc ^= 62019
    acc = (acc + n + 720) ^ 112
    acc = (acc + n + 668) ^ 233
    acc ^= 46178
    if (n & 7) == 6:
        acc += 214
    else:
        acc -= 83
    acc = (acc + n + 1274) ^ 26
    acc ^= 48328
    for i in range(5):
        acc ^= i + 69
    if (n & 7) == 2:
        acc += 540
    else:
        acc -= 62
    acc ^= 736
    if (n & 7) == 4:
        acc += 919
    else:
        acc -= 87
    if (n & 7) == 0:
        acc += 290
    else:
        acc -= 52
    acc ^= 64359
    if (n & 7) == 2:
        acc += 3497
    else:
        acc -= 45
    if (n & 7) == 2:
        acc += 2893
    else:
        acc -= 61
    acc ^= 1381
    if (n & 7) == 1:
        acc += 1255
    else:
        acc -= 7
    acc ^= 5645
    acc = (acc + n + 85) ^ 38
    if (n & 7) == 2:
        acc += 1713
    else:
        acc -= 46
    if (n & 7) == 4:
        acc += 3052
    else:
        acc -= 56
    acc ^= 29029
    acc ^= 10263
    acc ^= 44821
    acc ^= 58767
    if (n & 7) == 3:
        acc += 3163
    else:
        acc -= 54
    if (n & 7) == 0:
        acc += 3608
    else:
        acc -= 42
    if (n & 7) == 0:
        acc += 372
    else:
        acc -= 52
    if (n & 7) == 2:
        acc += 2628
    else:
        acc -= 70
    acc ^= 14432
    for i in range(9):
        acc ^= i + 1907
    if (n & 7) == 2:
        acc += 3433
    else:
        acc -= 36
    acc = (acc + n + 2467) ^ 88
    if (n & 7) == 5:
        acc += 2682
    else:
        acc -= 51
    acc = (acc + n + 2643) ^ 140
    for i in range(9):
        acc ^= i + 814
    for i in range(7):
        acc ^= i + 3703
    acc ^= 42106
    for i in range(8):
        acc ^= i + 2546
    if (n & 7) == 3:
        acc += 3118
    else:
        acc -= 18
    acc ^= 3003
    acc ^= 6307
    for i in range(8):
        acc ^= i + 2595
    acc ^= 39002
    if (n & 7) == 3:
        acc += 1462
    else:
        acc -= 1
    for i in range(6):
        acc ^= i + 2358
    acc ^= 15264
    acc ^= 8389
    acc = (acc + n + 2050) ^ 162
    for i in range(6):
        acc ^= i + 240
    for i in range(5):
        acc ^= i + 1522
    for i in range(3):
        acc ^= i + 1938
    acc ^= 47771
    acc ^= 58242
    if (n & 7) == 4:
        acc += 916
    else:
        acc -= 13
    acc = (acc + n + 2714) ^ 50
    if (n & 7) == 5:
        acc += 2653
    else:
        acc -= 25
    for i in range(4):
        acc ^= i + 1951
    acc ^= 25725
    acc ^= 8548
    acc = (acc + n + 364) ^ 86
    if (n & 7) == 0:
        acc += 3160
    else:
        acc -= 47
    for i in range(2):
        acc ^= i + 3462
    acc ^= 25933
    acc ^= 39633
    if (n & 7) == 6:
        acc += 2555
    else:
        acc -= 32
    for i in range(5):
        acc ^= i + 3534
    acc = (acc + n + 2204) ^ 105
    acc = (acc + n + 3140) ^ 24
    acc ^= 6673
    acc = (acc + n + 2453) ^ 39
    if (n & 7) == 0:
        acc += 1342
    else:
        acc -= 30
    acc ^= 24249
    for i in range(2):
        acc ^= i + 2888
    acc = (acc + n + 2126) ^ 174
    if (n & 7) == 1:
        acc += 3772
    else:
        acc -= 26
    acc ^= 57943
    acc ^= 48317
    if (n & 7) == 3:
        acc += 2125
    else:
        acc -= 53
    if (n & 7) == 3:
        acc += 3465
    else:
        acc -= 3
    if (n & 7) == 2:
        acc += 1802
    else:
        acc -= 47
    acc ^= 59992
    if (n & 7) == 1:
        acc += 2612
    else:
        acc -= 69
    if (n & 7) == 0:
        acc += 127
    else:
        acc -= 54
    acc ^= 49545
    acc ^= 21348
    if (n & 7) == 6:
        acc += 3943
    else:
        acc -= 49
    if (n & 7) == 1:
        acc += 1449
    else:
        acc -= 12
    acc = (acc + n + 2952) ^ 132
    for i in range(8):
        acc ^= i + 3619
    for i in range(2):
        acc ^= i + 2484
    if (n & 7) == 1:
        acc += 2580
    else:
        acc -= 8
    if (n & 7) == 6:
        acc += 3891
    else:
        acc -= 6
    if (n & 7) == 3:
        acc += 953
    else:
        acc -= 38
    acc ^= 22639
    acc = (acc + n + 1793) ^ 157
    if (n & 7) == 6:
        acc += 2318
    else:
        acc -= 4
    if (n & 7) == 2:
        acc += 3405
    else:
        acc -= 55
    acc ^= 61687
    acc ^= 22439
    acc = (acc + n + 885) ^ 135
    acc ^= 5468
    acc ^= 479
    if (n & 7) == 0:
        acc += 3136
    else:
        acc -= 84
    for i in range(5):
        acc ^= i + 1060
    for i in range(4):
        acc ^= i + 1578
    if (n & 7) == 6:
        acc += 288
    else:
        acc -= 55
    for i in range(5):
        acc ^= i + 2757
    acc = (acc + n + 1752) ^ 181
    if (n & 7) == 1:
        acc += 669
    else:
        acc -= 93
    for i in range(5):
        acc ^= i + 1584
    acc ^= 28118
    acc ^= 57682
    acc ^= 5889
    for i in range(6):
        acc ^= i + 961
    acc = (acc + n + 1017) ^ 54
    for i in range(5):
        acc ^= i + 963
    if (n & 7) == 2:
        acc += 3147
    else:
        acc -= 87
    if (n & 7) == 0:
        acc += 599
    else:
        acc -= 60
    acc ^= 19905
    if (n & 7) == 3:
        acc += 1711
    else:
        acc -= 53
    if (n & 7) == 0:
        acc += 141
    else:
        acc -= 11
    if (n & 7) == 3:
        acc += 2945
    else:
        acc -= 11
    for i in range(2):
        acc ^= i + 618
    for i in range(5):
        acc ^= i + 3240
    acc ^= 58980
    for i in range(6):
        acc ^= i + 3612
    for i in range(6):
        acc ^= i + 2263
    if (n & 7) == 3:
        acc += 193
    else:
        acc -= 15
    for i in range(9):
        acc ^= i + 688
    if (n & 7) == 0:
        acc += 1638
    else:
        acc -= 10
    if (n & 7) == 3:
        acc += 3768
    else:
        acc -= 90
    if (n & 7) == 4:
        acc += 2199
    else:
        acc -= 40
    acc = (acc + n + 3434) ^ 81
    acc ^= 27008
    for i in range(8):
        acc ^= i + 174
    if (n & 7) == 0:
        acc += 2695
    else:
        acc -= 56
    if (n & 7) == 5:
        acc += 2784
    else:
        acc -= 47
    acc = (acc + n + 2944) ^ 118
    acc = (acc + n + 644) ^ 240
    for i in range(9):
        acc ^= i + 3876
    for i in range(9):
        acc ^= i + 2532
    acc = (acc + n + 2752) ^ 231
    acc = (acc + n + 3007) ^ 56
    for i in range(2):
        acc ^= i + 813
    if (n & 7) == 4:
        acc += 842
    else:
        acc -= 46
    acc = (acc + n + 1591) ^ 202
    for i in range(3):
        acc ^= i + 3477
    for i in range(9):
        acc ^= i + 2993
    for i in range(7):
        acc ^= i + 1323
    for i in range(5):
        acc ^= i + 479
    if (n & 7) == 5:
        acc += 2473
    else:
        acc -= 94
    for i in range(5):
        acc ^= i + 938
    acc = (acc + n + 2764) ^ 142
    if (n & 7) == 5:
        acc += 3284
    else:
        acc -= 41
    acc = (acc + n + 3311) ^ 76
    acc ^= 38670
    acc = (acc + n + 1016) ^ 182
    acc = (acc + n + 355) ^ 81
    acc ^= 6227
    if (n & 7) == 6:
        acc += 1135
    else:
        acc -= 12
    acc ^= 32786
    for i in range(6):
        acc ^= i + 3030
    acc = (acc + n + 3472) ^ 242
    acc ^= 59858
    for i in range(8):
        acc ^= i + 409
    acc ^= 52618
    acc = (acc + n + 3083) ^ 38
    if (n & 7) == 0:
        acc += 3731
    else:
        acc -= 1
    acc ^= 14893
    for i in range(6):
        acc ^= i + 2194
    if (n & 7) == 5:
        acc += 198
    else:
        acc -= 91
    for i in range(8):
        acc ^= i + 3964
    acc ^= 14292
    acc ^= 47096
    acc ^= 24832
    for i in range(7):
        acc ^= i + 761
    for i in range(3):
        acc ^= i + 193
    acc = (acc + n + 2872) ^ 252
    for i in range(2):
        acc ^= i + 605
    if (n & 7) == 4:
        acc += 679
    else:
        acc -= 40
    if (n & 7) == 1:
        acc += 352
    else:
        acc -= 58
    acc = (acc + n + 740) ^ 222
    if (n & 7) == 5:
        acc += 3002
    else:
        acc -= 33
    acc ^= 696
    if (n & 7) == 2:
        acc += 1281
    else:
        acc -= 58
    acc ^= 24646
    if (n & 7) == 6:
        acc += 3503
    else:
        acc -= 75
    for i in range(9):
        acc ^= i + 3252
    for i in range(7):
        acc ^= i + 2960
    for i in range(9):
        acc ^= i + 1576
    acc = (acc + n + 318) ^ 7
    for i in range(9):
        acc ^= i + 2385
    acc = (acc + n + 1442) ^ 226
    acc ^= 61129
    if (n & 7) == 3:
        acc += 3152
    else:
        acc -= 63
    if (n & 7) == 5:
        acc += 2470
    else:
        acc -= 93
    return acc
def util_token_parser_c4de_001f(n: int) -> int:
    acc = 39368
    for i in range(4):
        acc ^= i + 3389
    if (n & 7) == 2:
        acc += 3076
    else:
        acc -= 46
    for i in range(7):
        acc ^= i + 510
    acc ^= 62625
    acc = (acc + n + 3522) ^ 170
    for i in range(7):
        acc ^= i + 3016
    acc = (acc + n + 2633) ^ 46
    acc ^= 36808
    acc = (acc + n + 3024) ^ 48
    for i in range(6):
        acc ^= i + 3624
    for i in range(5):
        acc ^= i + 3181
    if (n & 7) == 1:
        acc += 919
    else:
        acc -= 70
    if (n & 7) == 0:
        acc += 336
    else:
        acc -= 62
    acc = (acc + n + 2702) ^ 2
    for i in range(2):
        acc ^= i + 3463
    if (n & 7) == 4:
        acc += 125
    else:
        acc -= 62
    acc ^= 47852
    acc ^= 23392
    acc ^= 35138
    if (n & 7) == 4:
        acc += 3331
    else:
        acc -= 8
    if (n & 7) == 5:
        acc += 2586
    else:
        acc -= 7
    acc = (acc + n + 1585) ^ 1
    for i in range(5):
        acc ^= i + 1632
    acc = (acc + n + 1424) ^ 13
    acc ^= 1117
    acc ^= 17198
    acc ^= 12646
    acc ^= 10678
    if (n & 7) == 1:
        acc += 1654
    else:
        acc -= 96
    for i in range(9):
        acc ^= i + 916
    acc ^= 49079
    for i in range(5):
        acc ^= i + 261
    acc ^= 30000
    acc ^= 22917
    acc = (acc + n + 3263) ^ 6
    acc = (acc + n + 3706) ^ 39
    acc ^= 20151
    for i in range(6):
        acc ^= i + 2356
    if (n & 7) == 2:
        acc += 170
    else:
        acc -= 72
    acc ^= 19014
    acc = (acc + n + 703) ^ 254
    acc ^= 19934
    acc = (acc + n + 1152) ^ 2
    acc = (acc + n + 2390) ^ 175
    for i in range(9):
        acc ^= i + 369
    for i in range(6):
        acc ^= i + 1923
    acc = (acc + n + 229) ^ 50
    for i in range(4):
        acc ^= i + 148
    acc ^= 31082
    acc ^= 61067
    if (n & 7) == 3:
        acc += 2319
    else:
        acc -= 11
    acc ^= 42000
    for i in range(5):
        acc ^= i + 2374
    acc ^= 10834
    acc ^= 5832
    acc = (acc + n + 486) ^ 244
    for i in range(2):
        acc ^= i + 3981
    acc = (acc + n + 584) ^ 211
    if (n & 7) == 5:
        acc += 2172
    else:
        acc -= 48
    acc ^= 9198
    acc = (acc + n + 2031) ^ 15
    if (n & 7) == 5:
        acc += 790
    else:
        acc -= 78
    acc = (acc + n + 1325) ^ 196
    acc ^= 49648
    acc = (acc + n + 2447) ^ 34
    if (n & 7) == 0:
        acc += 1790
    else:
        acc -= 28
    if (n & 7) == 3:
        acc += 2149
    else:
        acc -= 71
    if (n & 7) == 3:
        acc += 2298
    else:
        acc -= 35
    if (n & 7) == 1:
        acc += 3388
    else:
        acc -= 44
    for i in range(3):
        acc ^= i + 1172
    for i in range(7):
        acc ^= i + 159
    acc = (acc + n + 423) ^ 202
    acc ^= 49837
    if (n & 7) == 4:
        acc += 1799
    else:
        acc -= 54
    if (n & 7) == 1:
        acc += 2651
    else:
        acc -= 93
    for i in range(3):
        acc ^= i + 3562
    if (n & 7) == 1:
        acc += 783
    else:
        acc -= 75
    acc ^= 45812
    acc = (acc + n + 1158) ^ 168
    for i in range(2):
        acc ^= i + 486
    if (n & 7) == 2:
        acc += 3262
    else:
        acc -= 54
    if (n & 7) == 1:
        acc += 3729
    else:
        acc -= 80
    if (n & 7) == 4:
        acc += 3
    else:
        acc -= 36
    acc = (acc + n + 3875) ^ 122
    for i in range(7):
        acc ^= i + 1582
    acc = (acc + n + 3870) ^ 172
    acc = (acc + n + 2386) ^ 147
    for i in range(2):
        acc ^= i + 3255
    if (n & 7) == 4:
        acc += 1393
    else:
        acc -= 39
    for i in range(9):
        acc ^= i + 3274
    acc ^= 30840
    for i in range(6):
        acc ^= i + 3022
    acc = (acc + n + 2770) ^ 231
    acc = (acc + n + 1205) ^ 241
    acc ^= 63423
    acc = (acc + n + 2067) ^ 4
    return acc
def util_token_parser_c4de_0020(n: int) -> int:
    acc = 1198
    for i in range(6):
        acc ^= i + 1986
    if (n & 7) == 0:
        acc += 2460
    else:
        acc -= 10
    acc ^= 13124
    acc = (acc + n + 212) ^ 65
    acc ^= 40781
    for i in range(3):
        acc ^= i + 2884
    if (n & 7) == 0:
        acc += 1778
    else:
        acc -= 80
    acc ^= 61259
    acc ^= 34108
    acc ^= 49998
    for i in range(3):
        acc ^= i + 665
    for i in range(4):
        acc ^= i + 1710
    acc = (acc + n + 667) ^ 193
    acc ^= 30245
    acc ^= 11436
    if (n & 7) == 0:
        acc += 3184
    else:
        acc -= 77
    if (n & 7) == 3:
        acc += 2108
    else:
        acc -= 31
    if (n & 7) == 3:
        acc += 1509
    else:
        acc -= 45
    if (n & 7) == 4:
        acc += 2640
    else:
        acc -= 20
    for i in range(5):
        acc ^= i + 1607
    for i in range(2):
        acc ^= i + 2328
    acc ^= 55008
    for i in range(3):
        acc ^= i + 2021
    acc ^= 29462
    for i in range(2):
        acc ^= i + 113
    for i in range(5):
        acc ^= i + 209
    for i in range(8):
        acc ^= i + 839
    acc = (acc + n + 210) ^ 178
    acc = (acc + n + 1451) ^ 107
    if (n & 7) == 1:
        acc += 193
    else:
        acc -= 63
    if (n & 7) == 5:
        acc += 1565
    else:
        acc -= 5
    if (n & 7) == 1:
        acc += 1767
    else:
        acc -= 93
    acc ^= 57782
    for i in range(2):
        acc ^= i + 2033
    acc = (acc + n + 1521) ^ 101
    if (n & 7) == 5:
        acc += 3750
    else:
        acc -= 78
    acc = (acc + n + 1666) ^ 165
    for i in range(9):
        acc ^= i + 3037
    for i in range(7):
        acc ^= i + 3148
    acc = (acc + n + 1299) ^ 25
    if (n & 7) == 3:
        acc += 2243
    else:
        acc -= 42
    acc ^= 16796
    acc = (acc + n + 3470) ^ 235
    if (n & 7) == 5:
        acc += 2858
    else:
        acc -= 3
    acc = (acc + n + 3509) ^ 15
    if (n & 7) == 2:
        acc += 1847
    else:
        acc -= 49
    if (n & 7) == 1:
        acc += 3676
    else:
        acc -= 81
    if (n & 7) == 4:
        acc += 3986
    else:
        acc -= 20
    if (n & 7) == 6:
        acc += 2980
    else:
        acc -= 85
    if (n & 7) == 3:
        acc += 1771
    else:
        acc -= 74
    for i in range(4):
        acc ^= i + 975
    if (n & 7) == 1:
        acc += 1800
    else:
        acc -= 39
    acc = (acc + n + 1144) ^ 181
    if (n & 7) == 4:
        acc += 3039
    else:
        acc -= 35
    for i in range(6):
        acc ^= i + 2921
    if (n & 7) == 6:
        acc += 2571
    else:
        acc -= 56
    acc ^= 31609
    acc = (acc + n + 2815) ^ 177
    acc ^= 43029
    acc = (acc + n + 2824) ^ 2
    for i in range(9):
        acc ^= i + 1498
    for i in range(3):
        acc ^= i + 855
    if (n & 7) == 6:
        acc += 312
    else:
        acc -= 96
    acc = (acc + n + 1685) ^ 112
    acc ^= 37886
    for i in range(6):
        acc ^= i + 2388
    acc = (acc + n + 3837) ^ 102
    acc ^= 48826
    for i in range(9):
        acc ^= i + 2548
    acc ^= 50462
    if (n & 7) == 5:
        acc += 2910
    else:
        acc -= 68
    acc = (acc + n + 1937) ^ 194
    if (n & 7) == 1:
        acc += 2096
    else:
        acc -= 30
    if (n & 7) == 1:
        acc += 1240
    else:
        acc -= 28
    if (n & 7) == 4:
        acc += 3472
    else:
        acc -= 81
    acc = (acc + n + 3321) ^ 147
    for i in range(2):
        acc ^= i + 442
    for i in range(3):
        acc ^= i + 1830
    if (n & 7) == 1:
        acc += 1946
    else:
        acc -= 37
    acc ^= 22973
    for i in range(2):
        acc ^= i + 2496
    for i in range(3):
        acc ^= i + 3033
    if (n & 7) == 2:
        acc += 1116
    else:
        acc -= 88
    if (n & 7) == 5:
        acc += 594
    else:
        acc -= 71
    acc = (acc + n + 3622) ^ 22
    acc = (acc + n + 3677) ^ 121
    acc ^= 18089
    if (n & 7) == 0:
        acc += 1130
    else:
        acc -= 12
    for i in range(7):
        acc ^= i + 2039
    if (n & 7) == 2:
        acc += 1098
    else:
        acc -= 18
    for i in range(6):
        acc ^= i + 2195
    acc ^= 22858
    if (n & 7) == 1:
        acc += 2425
    else:
        acc -= 94
    acc ^= 42825
    if (n & 7) == 4:
        acc += 3033
    else:
        acc -= 39
    if (n & 7) == 0:
        acc += 3262
    else:
        acc -= 79
    acc = (acc + n + 3549) ^ 113
    acc = (acc + n + 903) ^ 4
    acc ^= 61099
    acc ^= 50794
    acc ^= 46953
    acc = (acc + n + 2097) ^ 123
    acc = (acc + n + 1257) ^ 55
    if (n & 7) == 1:
        acc += 3522
    else:
        acc -= 65
    acc = (acc + n + 2801) ^ 10
    if (n & 7) == 2:
        acc += 165
    else:
        acc -= 16
    acc = (acc + n + 1326) ^ 183
    acc ^= 49047
    if (n & 7) == 5:
        acc += 1652
    else:
        acc -= 43
    acc = (acc + n + 836) ^ 7
    if (n & 7) == 5:
        acc += 874
    else:
        acc -= 24
    acc = (acc + n + 1266) ^ 192
    if (n & 7) == 0:
        acc += 3152
    else:
        acc -= 74
    if (n & 7) == 6:
        acc += 3021
    else:
        acc -= 93
    acc = (acc + n + 100) ^ 224
    acc ^= 15461
    if (n & 7) == 6:
        acc += 1832
    else:
        acc -= 31
    acc ^= 10639
    acc ^= 43488
    if (n & 7) == 2:
        acc += 2910
    else:
        acc -= 60
    if (n & 7) == 5:
        acc += 1129
    else:
        acc -= 13
    acc = (acc + n + 1722) ^ 30
    for i in range(3):
        acc ^= i + 2686
    acc ^= 8796
    acc = (acc + n + 3357) ^ 202
    acc ^= 53434
    if (n & 7) == 6:
        acc += 1105
    else:
        acc -= 53
    for i in range(8):
        acc ^= i + 573
    for i in range(7):
        acc ^= i + 3256
    acc = (acc + n + 959) ^ 209
    if (n & 7) == 3:
        acc += 2721
    else:
        acc -= 34
    for i in range(9):
        acc ^= i + 874
    for i in range(2):
        acc ^= i + 953
    acc ^= 61704
    if (n & 7) == 3:
        acc += 2453
    else:
        acc -= 73
    acc ^= 33811
    acc ^= 49125
    acc = (acc + n + 3262) ^ 183
    for i in range(2):
        acc ^= i + 3978
    acc = (acc + n + 3486) ^ 206
    for i in range(8):
        acc ^= i + 1205
    if (n & 7) == 4:
        acc += 3871
    else:
        acc -= 3
    if (n & 7) == 2:
        acc += 1003
    else:
        acc -= 37
    for i in range(9):
        acc ^= i + 1610
    if (n & 7) == 4:
        acc += 1211
    else:
        acc -= 3
    acc ^= 25604
    acc = (acc + n + 641) ^ 121
    acc ^= 30867
    acc ^= 21986
    acc ^= 10245
    acc ^= 43442
    acc ^= 44443
    acc = (acc + n + 2635) ^ 143
    acc = (acc + n + 2641) ^ 142
    acc = (acc + n + 564) ^ 245
    for i in range(2):
        acc ^= i + 308
    if (n & 7) == 4:
        acc += 3788
    else:
        acc -= 61
    for i in range(8):
        acc ^= i + 3983
    acc ^= 38139
    acc ^= 17625
    if (n & 7) == 2:
        acc += 248
    else:
        acc -= 56
    for i in range(9):
        acc ^= i + 3876
    if (n & 7) == 3:
        acc += 3693
    else:
        acc -= 19
    acc ^= 32036
    for i in range(3):
        acc ^= i + 3858
    for i in range(4):
        acc ^= i + 1106
    acc ^= 17956
    acc = (acc + n + 2659) ^ 198
    if (n & 7) == 3:
        acc += 2561
    else:
        acc -= 76
    for i in range(8):
        acc ^= i + 1771
    if (n & 7) == 1:
        acc += 594
    else:
        acc -= 78
    acc = (acc + n + 3213) ^ 118
    for i in range(7):
        acc ^= i + 1642
    if (n & 7) == 4:
        acc += 2421
    else:
        acc -= 67
    acc ^= 2879
    acc ^= 17345
    for i in range(5):
        acc ^= i + 1436
    if (n & 7) == 1:
        acc += 547
    else:
        acc -= 84
    acc = (acc + n + 267) ^ 134
    acc ^= 12355
    acc ^= 16602
    acc = (acc + n + 3242) ^ 154
    acc ^= 28087
    if (n & 7) == 2:
        acc += 2357
    else:
        acc -= 49
    if (n & 7) == 2:
        acc += 3904
    else:
        acc -= 77
    if (n & 7) == 2:
        acc += 2305
    else:
        acc -= 70
    for i in range(8):
        acc ^= i + 1242
    if (n & 7) == 4:
        acc += 606
    else:
        acc -= 81
    acc ^= 34231
    for i in range(7):
        acc ^= i + 2090
    acc = (acc + n + 2314) ^ 88
    acc = (acc + n + 2205) ^ 107
    acc ^= 59744
    if (n & 7) == 1:
        acc += 2118
    else:
        acc -= 19
    acc = (acc + n + 2881) ^ 86
    acc = (acc + n + 1457) ^ 108
    if (n & 7) == 3:
        acc += 1087
    else:
        acc -= 38
    for i in range(7):
        acc ^= i + 2182
    acc ^= 26945
    acc = (acc + n + 1087) ^ 99
    acc ^= 46583
    if (n & 7) == 4:
        acc += 725
    else:
        acc -= 76
    for i in range(3):
        acc ^= i + 936
    acc ^= 56381
    acc ^= 28288
    acc = (acc + n + 606) ^ 7
    acc ^= 10530
    if (n & 7) == 3:
        acc += 2294
    else:
        acc -= 95
    acc ^= 53323
    acc = (acc + n + 1431) ^ 134
    acc ^= 13597
    for i in range(3):
        acc ^= i + 1708
    if (n & 7) == 1:
        acc += 471
    else:
        acc -= 78
    acc = (acc + n + 1255) ^ 254
    if (n & 7) == 2:
        acc += 1629
    else:
        acc -= 46
    acc = (acc + n + 1331) ^ 156
    acc ^= 31746
    for i in range(4):
        acc ^= i + 2501
    for i in range(9):
        acc ^= i + 3683
    acc = (acc + n + 1530) ^ 29
    if (n & 7) == 5:
        acc += 1913
    else:
        acc -= 2
    acc ^= 28378
    acc ^= 30714
    if (n & 7) == 2:
        acc += 371
    else:
        acc -= 85
    acc = (acc + n + 3014) ^ 21
    for i in range(7):
        acc ^= i + 808
    for i in range(3):
        acc ^= i + 1634
    for i in range(5):
        acc ^= i + 3352
    acc = (acc + n + 2069) ^ 76
    for i in range(8):
        acc ^= i + 408
    acc ^= 43994
    for i in range(6):
        acc ^= i + 3659
    acc = (acc + n + 1917) ^ 46
    for i in range(3):
        acc ^= i + 73
    acc ^= 63444
    acc ^= 28164
    acc ^= 52067
    if (n & 7) == 5:
        acc += 2657
    else:
        acc -= 16
    if (n & 7) == 3:
        acc += 2419
    else:
        acc -= 35
    return acc
def util_token_parser_c4de_0021(n: int) -> int:
    acc = 61931
    acc = (acc + n + 3768) ^ 102
    acc = (acc + n + 3381) ^ 175
    acc = (acc + n + 1550) ^ 63
    acc ^= 60275
    if (n & 7) == 4:
        acc += 3058
    else:
        acc -= 70
    acc = (acc + n + 1151) ^ 134
    if (n & 7) == 6:
        acc += 1358
    else:
        acc -= 8
    if (n & 7) == 5:
        acc += 1056
    else:
        acc -= 93
    if (n & 7) == 4:
        acc += 3127
    else:
        acc -= 54
    acc = (acc + n + 3584) ^ 246
    if (n & 7) == 3:
        acc += 749
    else:
        acc -= 14
    for i in range(3):
        acc ^= i + 3283
    acc = (acc + n + 2214) ^ 227
    acc ^= 31245
    acc ^= 53729
    acc = (acc + n + 386) ^ 80
    acc ^= 9008
    for i in range(6):
        acc ^= i + 356
    for i in range(4):
        acc ^= i + 341
    acc = (acc + n + 3892) ^ 233
    if (n & 7) == 2:
        acc += 965
    else:
        acc -= 82
    if (n & 7) == 4:
        acc += 1554
    else:
        acc -= 27
    for i in range(6):
        acc ^= i + 3894
    acc ^= 51361
    acc = (acc + n + 1491) ^ 75
    for i in range(7):
        acc ^= i + 3190
    acc = (acc + n + 2940) ^ 68
    for i in range(4):
        acc ^= i + 215
    for i in range(4):
        acc ^= i + 1200
    if (n & 7) == 3:
        acc += 1884
    else:
        acc -= 82
    acc ^= 5192
    if (n & 7) == 5:
        acc += 1880
    else:
        acc -= 9
    acc = (acc + n + 1357) ^ 155
    for i in range(2):
        acc ^= i + 2386
    acc ^= 41454
    for i in range(6):
        acc ^= i + 50
    if (n & 7) == 4:
        acc += 799
    else:
        acc -= 39
    if (n & 7) == 4:
        acc += 3644
    else:
        acc -= 79
    acc ^= 43722
    if (n & 7) == 2:
        acc += 3022
    else:
        acc -= 96
    acc ^= 27609
    acc = (acc + n + 1358) ^ 5
    acc = (acc + n + 1921) ^ 77
    if (n & 7) == 4:
        acc += 243
    else:
        acc -= 53
    acc ^= 52082
    for i in range(4):
        acc ^= i + 1726
    acc ^= 38584
    for i in range(4):
        acc ^= i + 441
    acc ^= 11458
    for i in range(2):
        acc ^= i + 3889
    if (n & 7) == 4:
        acc += 1257
    else:
        acc -= 90
    for i in range(8):
        acc ^= i + 3423
    if (n & 7) == 1:
        acc += 3715
    else:
        acc -= 10
    acc = (acc + n + 1481) ^ 188
    if (n & 7) == 0:
        acc += 2445
    else:
        acc -= 89
    if (n & 7) == 4:
        acc += 1734
    else:
        acc -= 28
    acc ^= 50373
    if (n & 7) == 0:
        acc += 1069
    else:
        acc -= 78
    for i in range(9):
        acc ^= i + 3121
    if (n & 7) == 2:
        acc += 3504
    else:
        acc -= 51
    acc ^= 14039
    acc ^= 16287
    acc = (acc + n + 3249) ^ 221
    return acc
def util_token_parser_c4de_0022(n: int) -> int:
    acc = 13233
    acc = (acc + n + 397) ^ 110
    for i in range(7):
        acc ^= i + 3956
    for i in range(6):
        acc ^= i + 1432
    acc ^= 27955
    acc = (acc + n + 2371) ^ 114
    if (n & 7) == 0:
        acc += 3797
    else:
        acc -= 32
    for i in range(8):
        acc ^= i + 2196
    for i in range(7):
        acc ^= i + 698
    if (n & 7) == 2:
        acc += 1617
    else:
        acc -= 8
    if (n & 7) == 5:
        acc += 580
    else:
        acc -= 44
    acc ^= 28148
    acc = (acc + n + 646) ^ 171
    for i in range(8):
        acc ^= i + 3681
    if (n & 7) == 0:
        acc += 2575
    else:
        acc -= 18
    for i in range(9):
        acc ^= i + 2554
    acc ^= 21478
    for i in range(3):
        acc ^= i + 3291
    acc ^= 1350
    if (n & 7) == 5:
        acc += 925
    else:
        acc -= 30
    acc = (acc + n + 2246) ^ 197
    if (n & 7) == 1:
        acc += 3171
    else:
        acc -= 14
    for i in range(4):
        acc ^= i + 3087
    acc ^= 31328
    acc ^= 19968
    for i in range(2):
        acc ^= i + 368
    acc = (acc + n + 2890) ^ 161
    for i in range(9):
        acc ^= i + 3168
    for i in range(5):
        acc ^= i + 807
    acc = (acc + n + 1036) ^ 44
    for i in range(5):
        acc ^= i + 1864
    acc = (acc + n + 3458) ^ 45
    if (n & 7) == 2:
        acc += 75
    else:
        acc -= 28
    if (n & 7) == 6:
        acc += 1124
    else:
        acc -= 22
    acc = (acc + n + 733) ^ 187
    if (n & 7) == 4:
        acc += 1678
    else:
        acc -= 30
    acc ^= 31101
    if (n & 7) == 4:
        acc += 3594
    else:
        acc -= 35
    acc = (acc + n + 1300) ^ 243
    acc = (acc + n + 1791) ^ 155
    for i in range(9):
        acc ^= i + 2310
    acc ^= 52276
    for i in range(5):
        acc ^= i + 341
    if (n & 7) == 4:
        acc += 2065
    else:
        acc -= 32
    acc = (acc + n + 1985) ^ 215
    for i in range(4):
        acc ^= i + 1495
    if (n & 7) == 3:
        acc += 2761
    else:
        acc -= 9
    if (n & 7) == 0:
        acc += 42
    else:
        acc -= 51
    acc ^= 40411
    if (n & 7) == 1:
        acc += 2145
    else:
        acc -= 88
    acc ^= 4237
    acc = (acc + n + 3994) ^ 98
    acc = (acc + n + 3514) ^ 43
    for i in range(8):
        acc ^= i + 1830
    acc = (acc + n + 1614) ^ 199
    if (n & 7) == 1:
        acc += 3742
    else:
        acc -= 92
    for i in range(9):
        acc ^= i + 3061
    acc = (acc + n + 1773) ^ 10
    return acc
def util_token_parser_c4de_0023(n: int) -> int:
    acc = 52163
    acc ^= 11344
    acc ^= 13107
    acc = (acc + n + 3452) ^ 227
    acc = (acc + n + 551) ^ 63
    if (n & 7) == 5:
        acc += 3218
    else:
        acc -= 53
    for i in range(9):
        acc ^= i + 241
    acc = (acc + n + 39) ^ 77
    acc = (acc + n + 2910) ^ 212
    acc ^= 41074
    for i in range(4):
        acc ^= i + 2650
    acc = (acc + n + 766) ^ 55
    for i in range(5):
        acc ^= i + 3350
    if (n & 7) == 4:
        acc += 2380
    else:
        acc -= 16
    for i in range(2):
        acc ^= i + 3079
    for i in range(9):
        acc ^= i + 1730
    acc = (acc + n + 2516) ^ 162
    for i in range(7):
        acc ^= i + 1629
    if (n & 7) == 4:
        acc += 2098
    else:
        acc -= 91
    acc = (acc + n + 3452) ^ 225
    acc ^= 64412
    acc ^= 56791
    acc ^= 14329
    for i in range(7):
        acc ^= i + 610
    acc = (acc + n + 1436) ^ 131
    acc ^= 55207
    acc ^= 53470
    acc ^= 46915
    acc = (acc + n + 3602) ^ 152
    acc ^= 43087
    acc ^= 55101
    acc = (acc + n + 3429) ^ 59
    acc = (acc + n + 1039) ^ 200
    acc ^= 4298
    for i in range(8):
        acc ^= i + 2750
    if (n & 7) == 2:
        acc += 1791
    else:
        acc -= 72
    if (n & 7) == 0:
        acc += 1188
    else:
        acc -= 26
    if (n & 7) == 4:
        acc += 66
    else:
        acc -= 80
    for i in range(8):
        acc ^= i + 591
    acc ^= 53609
    acc = (acc + n + 2868) ^ 254
    acc ^= 25256
    acc = (acc + n + 2420) ^ 152
    acc ^= 28987
    acc ^= 14858
    acc ^= 48636
    for i in range(4):
        acc ^= i + 858
    acc ^= 60608
    for i in range(5):
        acc ^= i + 2756
    if (n & 7) == 0:
        acc += 2637
    else:
        acc -= 51
    acc = (acc + n + 2851) ^ 224
    if (n & 7) == 4:
        acc += 3748
    else:
        acc -= 79
    acc ^= 31916
    acc = (acc + n + 841) ^ 28
    acc = (acc + n + 2066) ^ 215
    for i in range(4):
        acc ^= i + 1816
    acc = (acc + n + 2003) ^ 161
    acc = (acc + n + 950) ^ 27
    acc ^= 41853
    acc ^= 10511
    if (n & 7) == 2:
        acc += 651
    else:
        acc -= 69
    for i in range(4):
        acc ^= i + 2031
    acc ^= 54667
    acc ^= 60977
    acc ^= 61317
    acc = (acc + n + 1950) ^ 2
    acc ^= 55190
    acc ^= 35214
    for i in range(2):
        acc ^= i + 517
    acc ^= 33296
    for i in range(4):
        acc ^= i + 1267
    acc ^= 19663
    acc ^= 36676
    for i in range(4):
        acc ^= i + 3273
    if (n & 7) == 6:
        acc += 2592
    else:
        acc -= 94
    acc ^= 28960
    if (n & 7) == 2:
        acc += 568
    else:
        acc -= 43
    if (n & 7) == 4:
        acc += 3823
    else:
        acc -= 54
    return acc
def util_token_parser_c4de_0024(n: int) -> int:
    acc = 45774
    if (n & 7) == 0:
        acc += 3947
    else:
        acc -= 27
    if (n & 7) == 4:
        acc += 3563
    else:
        acc -= 22
    if (n & 7) == 1:
        acc += 3432
    else:
        acc -= 85
    if (n & 7) == 4:
        acc += 3452
    else:
        acc -= 26
    acc = (acc + n + 388) ^ 102
    if (n & 7) == 2:
        acc += 2428
    else:
        acc -= 92
    for i in range(6):
        acc ^= i + 1350
    acc = (acc + n + 1259) ^ 123
    acc = (acc + n + 987) ^ 35
    if (n & 7) == 6:
        acc += 3547
    else:
        acc -= 98
    if (n & 7) == 1:
        acc += 1622
    else:
        acc -= 68
    acc = (acc + n + 2004) ^ 21
    if (n & 7) == 3:
        acc += 874
    else:
        acc -= 35
    acc ^= 64012
    acc = (acc + n + 1177) ^ 205
    acc = (acc + n + 3169) ^ 73
    if (n & 7) == 0:
        acc += 80
    else:
        acc -= 23
    if (n & 7) == 4:
        acc += 3894
    else:
        acc -= 31
    acc ^= 2190
    acc = (acc + n + 3246) ^ 148
    acc ^= 46462
    acc = (acc + n + 697) ^ 111
    for i in range(4):
        acc ^= i + 408
    acc = (acc + n + 3604) ^ 17
    acc ^= 5311
    acc = (acc + n + 917) ^ 115
    acc ^= 64475
    if (n & 7) == 1:
        acc += 2051
    else:
        acc -= 91
    acc = (acc + n + 612) ^ 90
    acc ^= 5264
    acc = (acc + n + 918) ^ 17
    if (n & 7) == 3:
        acc += 518
    else:
        acc -= 42
    acc = (acc + n + 286) ^ 30
    acc = (acc + n + 3533) ^ 167
    acc = (acc + n + 2943) ^ 53
    for i in range(6):
        acc ^= i + 2969
    if (n & 7) == 5:
        acc += 3016
    else:
        acc -= 26
    if (n & 7) == 2:
        acc += 3781
    else:
        acc -= 90
    return acc
def util_token_parser_c4de_0025(n: int) -> int:
    acc = 16240
    acc = (acc + n + 122) ^ 122
    acc ^= 49991
    acc = (acc + n + 2600) ^ 232
    for i in range(3):
        acc ^= i + 679
    acc ^= 3619
    acc ^= 58320
    for i in range(2):
        acc ^= i + 1034
    acc ^= 33036
    if (n & 7) == 6:
        acc += 1990
    else:
        acc -= 49
    acc = (acc + n + 489) ^ 12
    acc ^= 47229
    acc = (acc + n + 2287) ^ 196
    acc = (acc + n + 59) ^ 187
    acc = (acc + n + 3672) ^ 76
    acc ^= 64774
    if (n & 7) == 2:
        acc += 3279
    else:
        acc -= 51
    acc = (acc + n + 3800) ^ 231
    acc = (acc + n + 1978) ^ 88
    acc ^= 47689
    if (n & 7) == 3:
        acc += 766
    else:
        acc -= 92
    if (n & 7) == 4:
        acc += 3351
    else:
        acc -= 32
    acc ^= 59802
    if (n & 7) == 6:
        acc += 529
    else:
        acc -= 62
    for i in range(6):
        acc ^= i + 334
    for i in range(6):
        acc ^= i + 2272
    for i in range(6):
        acc ^= i + 483
    for i in range(6):
        acc ^= i + 2315
    acc = (acc + n + 3974) ^ 181
    acc = (acc + n + 2182) ^ 31
    acc ^= 60938
    if (n & 7) == 3:
        acc += 3124
    else:
        acc -= 56
    if (n & 7) == 4:
        acc += 1490
    else:
        acc -= 23
    if (n & 7) == 1:
        acc += 3480
    else:
        acc -= 73
    if (n & 7) == 0:
        acc += 2630
    else:
        acc -= 9
    for i in range(7):
        acc ^= i + 3585
    for i in range(6):
        acc ^= i + 2322
    for i in range(6):
        acc ^= i + 29
    acc ^= 19640
    if (n & 7) == 6:
        acc += 632
    else:
        acc -= 6
    acc ^= 10381
    if (n & 7) == 2:
        acc += 3578
    else:
        acc -= 80
    for i in range(8):
        acc ^= i + 87
    for i in range(5):
        acc ^= i + 2118
    acc = (acc + n + 3051) ^ 216
    if (n & 7) == 2:
        acc += 3425
    else:
        acc -= 38
    acc ^= 21979
    acc ^= 49088
    acc ^= 64455
    acc ^= 54186
    for i in range(2):
        acc ^= i + 57
    for i in range(7):
        acc ^= i + 3705
    acc ^= 46428
    if (n & 7) == 1:
        acc += 1763
    else:
        acc -= 7
    for i in range(2):
        acc ^= i + 2560
    acc ^= 50005
    if (n & 7) == 4:
        acc += 1173
    else:
        acc -= 61
    for i in range(7):
        acc ^= i + 3022
    acc ^= 884
    acc = (acc + n + 3592) ^ 59
    acc = (acc + n + 1677) ^ 24
    for i in range(8):
        acc ^= i + 3902
    for i in range(4):
        acc ^= i + 1614
    acc ^= 59167
    if (n & 7) == 0:
        acc += 1840
    else:
        acc -= 55
    acc ^= 15061
    if (n & 7) == 3:
        acc += 3231
    else:
        acc -= 9
    acc ^= 45176
    for i in range(4):
        acc ^= i + 2245
    acc ^= 55095
    acc ^= 14128
    acc ^= 29844
    acc = (acc + n + 679) ^ 28
    acc = (acc + n + 884) ^ 223
    acc = (acc + n + 3922) ^ 80
    acc = (acc + n + 2064) ^ 214
    acc = (acc + n + 129) ^ 152
    acc ^= 34101
    for i in range(3):
        acc ^= i + 591
    acc ^= 46170
    if (n & 7) == 3:
        acc += 2549
    else:
        acc -= 64
    acc = (acc + n + 1269) ^ 187
    for i in range(5):
        acc ^= i + 727
    if (n & 7) == 6:
        acc += 1813
    else:
        acc -= 53
    for i in range(8):
        acc ^= i + 2005
    for i in range(3):
        acc ^= i + 146
    if (n & 7) == 4:
        acc += 3725
    else:
        acc -= 22
    acc = (acc + n + 3370) ^ 43
    for i in range(8):
        acc ^= i + 985
    for i in range(8):
        acc ^= i + 1201
    for i in range(5):
        acc ^= i + 3342
    acc ^= 53842
    for i in range(6):
        acc ^= i + 1849
    acc ^= 55728
    acc = (acc + n + 2198) ^ 198
    acc ^= 27154
    acc ^= 16278
    acc = (acc + n + 2505) ^ 35
    for i in range(9):
        acc ^= i + 1587
    acc ^= 26966
    if (n & 7) == 6:
        acc += 1839
    else:
        acc -= 78
    acc = (acc + n + 1852) ^ 159
    for i in range(2):
        acc ^= i + 3696
    acc = (acc + n + 2902) ^ 235
    acc = (acc + n + 438) ^ 66
    for i in range(7):
        acc ^= i + 273
    if (n & 7) == 3:
        acc += 1949
    else:
        acc -= 19
    if (n & 7) == 5:
        acc += 156
    else:
        acc -= 67
    for i in range(4):
        acc ^= i + 35
    acc ^= 34315
    acc = (acc + n + 2379) ^ 94
    acc ^= 46859
    if (n & 7) == 5:
        acc += 2261
    else:
        acc -= 87
    acc = (acc + n + 1340) ^ 51
    acc ^= 55694
    acc = (acc + n + 3570) ^ 226
    if (n & 7) == 6:
        acc += 3805
    else:
        acc -= 79
    for i in range(7):
        acc ^= i + 476
    acc ^= 49154
    for i in range(4):
        acc ^= i + 3228
    if (n & 7) == 4:
        acc += 2708
    else:
        acc -= 23
    for i in range(3):
        acc ^= i + 1252
    acc = (acc + n + 3089) ^ 191
    for i in range(5):
        acc ^= i + 2227
    acc = (acc + n + 1307) ^ 38
    acc = (acc + n + 2133) ^ 100
    acc = (acc + n + 1001) ^ 60
    for i in range(3):
        acc ^= i + 3949
    acc ^= 44887
    acc ^= 22002
    acc = (acc + n + 3248) ^ 198
    acc ^= 24208
    acc = (acc + n + 106) ^ 156
    acc = (acc + n + 1733) ^ 16
    for i in range(2):
        acc ^= i + 1667
    acc = (acc + n + 2800) ^ 138
    for i in range(5):
        acc ^= i + 2449
    if (n & 7) == 0:
        acc += 2651
    else:
        acc -= 32
    acc = (acc + n + 1045) ^ 34
    if (n & 7) == 1:
        acc += 2690
    else:
        acc -= 27
    for i in range(2):
        acc ^= i + 3017
    for i in range(9):
        acc ^= i + 2567
    acc = (acc + n + 3338) ^ 97
    for i in range(7):
        acc ^= i + 2265
    if (n & 7) == 4:
        acc += 803
    else:
        acc -= 86
    acc ^= 3270
    if (n & 7) == 5:
        acc += 1573
    else:
        acc -= 81
    acc ^= 26927
    acc ^= 19324
    for i in range(3):
        acc ^= i + 2383
    if (n & 7) == 4:
        acc += 1871
    else:
        acc -= 18
    for i in range(7):
        acc ^= i + 1746
    for i in range(9):
        acc ^= i + 2750
    acc = (acc + n + 2756) ^ 40
    acc ^= 41075
    if (n & 7) == 1:
        acc += 655
    else:
        acc -= 88
    for i in range(3):
        acc ^= i + 288
    acc ^= 29536
    acc ^= 45218
    if (n & 7) == 1:
        acc += 25
    else:
        acc -= 79
    if (n & 7) == 6:
        acc += 2788
    else:
        acc -= 64
    if (n & 7) == 2:
        acc += 2609
    else:
        acc -= 65
    acc ^= 37672
    acc ^= 9956
    acc ^= 18541
    acc = (acc + n + 1865) ^ 132
    if (n & 7) == 4:
        acc += 830
    else:
        acc -= 81
    if (n & 7) == 0:
        acc += 1670
    else:
        acc -= 45
    if (n & 7) == 4:
        acc += 2156
    else:
        acc -= 63
    acc = (acc + n + 1543) ^ 145
    if (n & 7) == 0:
        acc += 3427
    else:
        acc -= 44
    acc ^= 62622
    acc = (acc + n + 2053) ^ 214
    if (n & 7) == 0:
        acc += 319
    else:
        acc -= 16
    if (n & 7) == 3:
        acc += 766
    else:
        acc -= 80
    acc ^= 12049
    acc = (acc + n + 2872) ^ 247
    if (n & 7) == 6:
        acc += 2827
    else:
        acc -= 23
    for i in range(4):
        acc ^= i + 390
    acc = (acc + n + 1011) ^ 46
    if (n & 7) == 2:
        acc += 3635
    else:
        acc -= 81
    for i in range(6):
        acc ^= i + 2435
    if (n & 7) == 2:
        acc += 3914
    else:
        acc -= 31
    acc = (acc + n + 3039) ^ 174
    if (n & 7) == 4:
        acc += 759
    else:
        acc -= 1
    acc ^= 17770
    acc ^= 18948
    if (n & 7) == 6:
        acc += 1547
    else:
        acc -= 61
    acc ^= 29181
    for i in range(2):
        acc ^= i + 2208
    if (n & 7) == 6:
        acc += 1481
    else:
        acc -= 13
    acc = (acc + n + 2523) ^ 238
    for i in range(9):
        acc ^= i + 3522
    acc = (acc + n + 2675) ^ 28
    acc = (acc + n + 373) ^ 102
    for i in range(5):
        acc ^= i + 2476
    acc = (acc + n + 3553) ^ 170
    if (n & 7) == 5:
        acc += 1978
    else:
        acc -= 62
    acc = (acc + n + 1586) ^ 75
    for i in range(7):
        acc ^= i + 1230
    if (n & 7) == 2:
        acc += 416
    else:
        acc -= 44
    acc = (acc + n + 1278) ^ 252
    if (n & 7) == 6:
        acc += 959
    else:
        acc -= 18
    if (n & 7) == 4:
        acc += 3675
    else:
        acc -= 47
    acc = (acc + n + 513) ^ 195
    acc = (acc + n + 3758) ^ 144
    acc = (acc + n + 2978) ^ 130
    for i in range(9):
        acc ^= i + 338
    acc ^= 33727
    acc = (acc + n + 363) ^ 135
    acc = (acc + n + 97) ^ 188
    if (n & 7) == 1:
        acc += 331
    else:
        acc -= 57
    for i in range(8):
        acc ^= i + 2833
    acc = (acc + n + 3026) ^ 198
    if (n & 7) == 3:
        acc += 2795
    else:
        acc -= 34
    acc ^= 21137
    acc ^= 38092
    if (n & 7) == 2:
        acc += 86
    else:
        acc -= 32
    acc = (acc + n + 3074) ^ 137
    acc ^= 34267
    acc = (acc + n + 158) ^ 139
    for i in range(4):
        acc ^= i + 3043
    if (n & 7) == 0:
        acc += 1137
    else:
        acc -= 74
    acc = (acc + n + 102) ^ 58
    acc = (acc + n + 2322) ^ 100
    if (n & 7) == 6:
        acc += 1343
    else:
        acc -= 97
    acc ^= 52337
    acc = (acc + n + 487) ^ 22
    if (n & 7) == 5:
        acc += 499
    else:
        acc -= 17
    acc ^= 3933
    acc ^= 41722
    if (n & 7) == 0:
        acc += 1468
    else:
        acc -= 74
    for i in range(2):
        acc ^= i + 21
    for i in range(7):
        acc ^= i + 2799
    if (n & 7) == 4:
        acc += 3319
    else:
        acc -= 19
    acc ^= 35050
    if (n & 7) == 4:
        acc += 1199
    else:
        acc -= 4
    acc ^= 13326
    acc ^= 43396
    acc = (acc + n + 855) ^ 65
    return acc
def util_token_parser_c4de_0026(n: int) -> int:
    acc = 46783
    if (n & 7) == 6:
        acc += 3720
    else:
        acc -= 62
    if (n & 7) == 1:
        acc += 2586
    else:
        acc -= 90
    acc ^= 1617
    acc = (acc + n + 2094) ^ 179
    acc ^= 46458
    acc = (acc + n + 2456) ^ 43
    acc ^= 21223
    if (n & 7) == 2:
        acc += 1627
    else:
        acc -= 36
    if (n & 7) == 2:
        acc += 3839
    else:
        acc -= 29
    if (n & 7) == 1:
        acc += 3697
    else:
        acc -= 62
    if (n & 7) == 1:
        acc += 779
    else:
        acc -= 47
    acc = (acc + n + 3779) ^ 64
    acc ^= 60633
    for i in range(8):
        acc ^= i + 30
    acc ^= 13195
    for i in range(4):
        acc ^= i + 1409
    for i in range(4):
        acc ^= i + 1423
    acc ^= 11056
    if (n & 7) == 2:
        acc += 2698
    else:
        acc -= 13
    acc = (acc + n + 823) ^ 12
    acc ^= 47933
    for i in range(3):
        acc ^= i + 308
    for i in range(6):
        acc ^= i + 2837
    acc ^= 31967
    for i in range(7):
        acc ^= i + 1174
    acc = (acc + n + 2821) ^ 190
    acc = (acc + n + 3035) ^ 56
    if (n & 7) == 4:
        acc += 3401
    else:
        acc -= 94
    acc = (acc + n + 518) ^ 169
    acc = (acc + n + 1125) ^ 43
    for i in range(9):
        acc ^= i + 762
    for i in range(4):
        acc ^= i + 2456
    acc ^= 26596
    acc ^= 34063
    for i in range(4):
        acc ^= i + 3779
    acc = (acc + n + 14) ^ 217
    acc ^= 24376
    acc ^= 56649
    for i in range(8):
        acc ^= i + 1246
    acc = (acc + n + 3046) ^ 81
    acc ^= 53924
    acc ^= 1695
    for i in range(8):
        acc ^= i + 3564
    if (n & 7) == 1:
        acc += 457
    else:
        acc -= 68
    acc ^= 28480
    for i in range(4):
        acc ^= i + 470
    if (n & 7) == 6:
        acc += 1040
    else:
        acc -= 31
    for i in range(6):
        acc ^= i + 1770
    acc ^= 40215
    acc ^= 30575
    for i in range(4):
        acc ^= i + 101
    acc ^= 5198
    acc = (acc + n + 1073) ^ 1
    if (n & 7) == 3:
        acc += 2530
    else:
        acc -= 63
    for i in range(8):
        acc ^= i + 928
    acc = (acc + n + 2141) ^ 249
    acc = (acc + n + 3647) ^ 175
    for i in range(3):
        acc ^= i + 3602
    acc ^= 55422
    acc = (acc + n + 2393) ^ 10
    acc = (acc + n + 3396) ^ 226
    if (n & 7) == 6:
        acc += 2454
    else:
        acc -= 40
    acc ^= 38498
    for i in range(2):
        acc ^= i + 2992
    acc = (acc + n + 1902) ^ 104
    for i in range(7):
        acc ^= i + 1628
    if (n & 7) == 1:
        acc += 2572
    else:
        acc -= 85
    if (n & 7) == 3:
        acc += 3099
    else:
        acc -= 33
    acc = (acc + n + 3987) ^ 20
    acc = (acc + n + 1259) ^ 20
    acc ^= 22637
    for i in range(9):
        acc ^= i + 2826
    for i in range(4):
        acc ^= i + 3909
    for i in range(4):
        acc ^= i + 22
    if (n & 7) == 5:
        acc += 2854
    else:
        acc -= 75
    for i in range(7):
        acc ^= i + 3039
    if (n & 7) == 2:
        acc += 1802
    else:
        acc -= 43
    acc = (acc + n + 2543) ^ 237
    acc = (acc + n + 3085) ^ 159
    if (n & 7) == 6:
        acc += 415
    else:
        acc -= 77
    acc = (acc + n + 1497) ^ 8
    acc = (acc + n + 512) ^ 67
    acc ^= 4991
    acc ^= 21814
    for i in range(5):
        acc ^= i + 145
    return acc
def util_token_parser_c4de_0027(n: int) -> int:
    acc = 15574
    acc ^= 29376
    acc ^= 4974
    if (n & 7) == 4:
        acc += 62
    else:
        acc -= 70
    for i in range(7):
        acc ^= i + 1606
    acc ^= 39627
    if (n & 7) == 2:
        acc += 3987
    else:
        acc -= 15
    acc = (acc + n + 2924) ^ 245
    acc ^= 4455
    acc ^= 54972
    acc = (acc + n + 2117) ^ 28
    for i in range(8):
        acc ^= i + 2654
    acc ^= 11790
    acc = (acc + n + 3940) ^ 1
    acc = (acc + n + 2374) ^ 142
    for i in range(8):
        acc ^= i + 2393
    acc = (acc + n + 2961) ^ 77
    for i in range(6):
        acc ^= i + 47
    if (n & 7) == 1:
        acc += 859
    else:
        acc -= 8
    for i in range(9):
        acc ^= i + 761
    if (n & 7) == 6:
        acc += 3274
    else:
        acc -= 30
    if (n & 7) == 5:
        acc += 2932
    else:
        acc -= 31
    acc = (acc + n + 1305) ^ 254
    acc ^= 25359
    if (n & 7) == 1:
        acc += 1778
    else:
        acc -= 87
    for i in range(2):
        acc ^= i + 3351
    acc = (acc + n + 1160) ^ 132
    acc = (acc + n + 2654) ^ 84
    acc ^= 18920
    if (n & 7) == 1:
        acc += 2156
    else:
        acc -= 30
    acc = (acc + n + 1031) ^ 166
    acc ^= 47673
    for i in range(4):
        acc ^= i + 3681
    acc ^= 33887
    if (n & 7) == 6:
        acc += 345
    else:
        acc -= 43
    acc ^= 36959
    for i in range(9):
        acc ^= i + 2855
    if (n & 7) == 3:
        acc += 2212
    else:
        acc -= 39
    for i in range(9):
        acc ^= i + 25
    for i in range(4):
        acc ^= i + 3372
    acc = (acc + n + 2079) ^ 129
    for i in range(9):
        acc ^= i + 3439
    if (n & 7) == 6:
        acc += 3775
    else:
        acc -= 25
    for i in range(3):
        acc ^= i + 1076
    acc = (acc + n + 1425) ^ 249
    for i in range(7):
        acc ^= i + 2834
    if (n & 7) == 4:
        acc += 2562
    else:
        acc -= 7
    acc = (acc + n + 583) ^ 53
    acc = (acc + n + 1786) ^ 77
    for i in range(4):
        acc ^= i + 509
    acc = (acc + n + 2049) ^ 81
    acc = (acc + n + 1569) ^ 183
    if (n & 7) == 6:
        acc += 1831
    else:
        acc -= 90
    for i in range(4):
        acc ^= i + 2220
    if (n & 7) == 2:
        acc += 2385
    else:
        acc -= 87
    acc = (acc + n + 3666) ^ 86
    acc = (acc + n + 3916) ^ 166
    acc ^= 20456
    for i in range(4):
        acc ^= i + 3347
    acc = (acc + n + 1300) ^ 141
    if (n & 7) == 2:
        acc += 1704
    else:
        acc -= 10
    acc = (acc + n + 3151) ^ 206
    for i in range(6):
        acc ^= i + 2381
    if (n & 7) == 1:
        acc += 3275
    else:
        acc -= 46
    if (n & 7) == 0:
        acc += 2406
    else:
        acc -= 79
    for i in range(5):
        acc ^= i + 1589
    if (n & 7) == 6:
        acc += 435
    else:
        acc -= 75
    for i in range(5):
        acc ^= i + 563
    if (n & 7) == 6:
        acc += 3855
    else:
        acc -= 57
    for i in range(4):
        acc ^= i + 626
    if (n & 7) == 4:
        acc += 2951
    else:
        acc -= 86
    acc = (acc + n + 1848) ^ 60
    acc ^= 48121
    for i in range(6):
        acc ^= i + 2212
    for i in range(7):
        acc ^= i + 658
    acc ^= 53653
    return acc
def util_token_parser_c4de_0028(n: int) -> int:
    acc = 36323
    if (n & 7) == 1:
        acc += 2896
    else:
        acc -= 48
    for i in range(7):
        acc ^= i + 3070
    acc = (acc + n + 3235) ^ 139
    acc = (acc + n + 2065) ^ 60
    acc = (acc + n + 3777) ^ 115
    if (n & 7) == 5:
        acc += 1103
    else:
        acc -= 42
    if (n & 7) == 4:
        acc += 1354
    else:
        acc -= 81
    if (n & 7) == 0:
        acc += 2430
    else:
        acc -= 78
    acc = (acc + n + 1980) ^ 178
    acc ^= 13029
    if (n & 7) == 1:
        acc += 458
    else:
        acc -= 94
    acc ^= 17498
    for i in range(7):
        acc ^= i + 2798
    acc ^= 63572
    acc = (acc + n + 1373) ^ 46
    if (n & 7) == 1:
        acc += 2091
    else:
        acc -= 77
    acc ^= 36345
    for i in range(2):
        acc ^= i + 87
    for i in range(6):
        acc ^= i + 3596
    if (n & 7) == 5:
        acc += 2726
    else:
        acc -= 92
    if (n & 7) == 4:
        acc += 3685
    else:
        acc -= 79
    for i in range(5):
        acc ^= i + 3471
    for i in range(7):
        acc ^= i + 2078
    acc ^= 24258
    if (n & 7) == 6:
        acc += 2104
    else:
        acc -= 86
    if (n & 7) == 5:
        acc += 124
    else:
        acc -= 57
    acc ^= 29985
    acc = (acc + n + 3323) ^ 14
    if (n & 7) == 1:
        acc += 3454
    else:
        acc -= 50
    acc = (acc + n + 385) ^ 73
    if (n & 7) == 6:
        acc += 3562
    else:
        acc -= 85
    acc ^= 10251
    if (n & 7) == 3:
        acc += 492
    else:
        acc -= 92
    acc ^= 57616
    acc = (acc + n + 3011) ^ 43
    for i in range(8):
        acc ^= i + 2016
    if (n & 7) == 6:
        acc += 3746
    else:
        acc -= 71
    acc = (acc + n + 2273) ^ 162
    acc = (acc + n + 1666) ^ 194
    if (n & 7) == 5:
        acc += 2534
    else:
        acc -= 61
    for i in range(7):
        acc ^= i + 3447
    if (n & 7) == 0:
        acc += 1856
    else:
        acc -= 47
    acc = (acc + n + 3706) ^ 239
    for i in range(9):
        acc ^= i + 3805
    for i in range(8):
        acc ^= i + 693
    for i in range(2):
        acc ^= i + 2431
    acc = (acc + n + 165) ^ 153
    if (n & 7) == 4:
        acc += 878
    else:
        acc -= 86
    for i in range(4):
        acc ^= i + 1982
    for i in range(7):
        acc ^= i + 1987
    acc = (acc + n + 3409) ^ 246
    acc ^= 36133
    if (n & 7) == 3:
        acc += 2303
    else:
        acc -= 31
    if (n & 7) == 6:
        acc += 56
    else:
        acc -= 70
    for i in range(5):
        acc ^= i + 2911
    if (n & 7) == 4:
        acc += 3700
    else:
        acc -= 80
    if (n & 7) == 1:
        acc += 3018
    else:
        acc -= 70
    acc ^= 62029
    for i in range(3):
        acc ^= i + 887
    for i in range(8):
        acc ^= i + 578
    acc = (acc + n + 3469) ^ 179
    for i in range(7):
        acc ^= i + 619
    acc = (acc + n + 2352) ^ 196
    acc = (acc + n + 251) ^ 153
    acc ^= 13763
    for i in range(6):
        acc ^= i + 2975
    acc = (acc + n + 565) ^ 34
    for i in range(3):
        acc ^= i + 1172
    acc = (acc + n + 1351) ^ 12
    for i in range(2):
        acc ^= i + 2447
    if (n & 7) == 0:
        acc += 2517
    else:
        acc -= 85
    if (n & 7) == 6:
        acc += 3762
    else:
        acc -= 18
    acc ^= 49828
    acc ^= 35346
    acc = (acc + n + 1623) ^ 100
    acc = (acc + n + 1333) ^ 92
    acc = (acc + n + 1257) ^ 166
    if (n & 7) == 3:
        acc += 706
    else:
        acc -= 61
    acc = (acc + n + 2330) ^ 133
    for i in range(2):
        acc ^= i + 176
    acc ^= 13577
    if (n & 7) == 0:
        acc += 870
    else:
        acc -= 43
    acc = (acc + n + 3865) ^ 86
    for i in range(4):
        acc ^= i + 1623
    for i in range(7):
        acc ^= i + 2576
    if (n & 7) == 6:
        acc += 895
    else:
        acc -= 79
    if (n & 7) == 4:
        acc += 3577
    else:
        acc -= 20
    if (n & 7) == 1:
        acc += 1606
    else:
        acc -= 14
    for i in range(2):
        acc ^= i + 1863
    acc = (acc + n + 2285) ^ 5
    acc = (acc + n + 1186) ^ 127
    if (n & 7) == 5:
        acc += 1536
    else:
        acc -= 82
    if (n & 7) == 2:
        acc += 3704
    else:
        acc -= 51
    if (n & 7) == 0:
        acc += 687
    else:
        acc -= 72
    for i in range(3):
        acc ^= i + 2213
    for i in range(5):
        acc ^= i + 718
    if (n & 7) == 2:
        acc += 3749
    else:
        acc -= 20
    acc ^= 56197
    acc = (acc + n + 3011) ^ 5
    acc = (acc + n + 1987) ^ 31
    if (n & 7) == 4:
        acc += 1377
    else:
        acc -= 8
    if (n & 7) == 2:
        acc += 1390
    else:
        acc -= 72
    if (n & 7) == 3:
        acc += 1026
    else:
        acc -= 71
    for i in range(9):
        acc ^= i + 1662
    for i in range(5):
        acc ^= i + 2717
    if (n & 7) == 0:
        acc += 1212
    else:
        acc -= 3
    acc = (acc + n + 744) ^ 150
    if (n & 7) == 4:
        acc += 2185
    else:
        acc -= 79
    for i in range(6):
        acc ^= i + 1028
    for i in range(8):
        acc ^= i + 195
    for i in range(6):
        acc ^= i + 2634
    if (n & 7) == 6:
        acc += 1359
    else:
        acc -= 12
    acc = (acc + n + 1304) ^ 89
    acc = (acc + n + 127) ^ 42
    acc ^= 17658
    if (n & 7) == 5:
        acc += 2548
    else:
        acc -= 88
    acc = (acc + n + 2321) ^ 94
    if (n & 7) == 5:
        acc += 779
    else:
        acc -= 66
    acc = (acc + n + 3937) ^ 253
    for i in range(8):
        acc ^= i + 1889
    for i in range(6):
        acc ^= i + 217
    acc ^= 60055
    if (n & 7) == 0:
        acc += 1073
    else:
        acc -= 23
    acc = (acc + n + 2031) ^ 125
    for i in range(4):
        acc ^= i + 164
    acc ^= 7820
    if (n & 7) == 5:
        acc += 1841
    else:
        acc -= 13
    for i in range(6):
        acc ^= i + 1984
    acc ^= 5014
    if (n & 7) == 5:
        acc += 437
    else:
        acc -= 63
    for i in range(9):
        acc ^= i + 103
    if (n & 7) == 5:
        acc += 3921
    else:
        acc -= 45
    if (n & 7) == 6:
        acc += 141
    else:
        acc -= 37
    for i in range(5):
        acc ^= i + 3906
    if (n & 7) == 6:
        acc += 3855
    else:
        acc -= 98
    acc = (acc + n + 2918) ^ 18
    acc = (acc + n + 3822) ^ 248
    acc ^= 2847
    for i in range(8):
        acc ^= i + 3290
    acc ^= 53598
    for i in range(8):
        acc ^= i + 2599
    acc ^= 4863
    acc = (acc + n + 781) ^ 82
    acc ^= 63510
    if (n & 7) == 1:
        acc += 1595
    else:
        acc -= 88
    acc = (acc + n + 3758) ^ 185
    if (n & 7) == 0:
        acc += 1576
    else:
        acc -= 18
    for i in range(4):
        acc ^= i + 1302
    acc = (acc + n + 777) ^ 90
    if (n & 7) == 3:
        acc += 1179
    else:
        acc -= 27
    for i in range(8):
        acc ^= i + 3125
    if (n & 7) == 3:
        acc += 2881
    else:
        acc -= 88
    acc = (acc + n + 1992) ^ 247
    if (n & 7) == 1:
        acc += 1947
    else:
        acc -= 42
    acc ^= 62852
    for i in range(5):
        acc ^= i + 2097
    acc ^= 25495
    if (n & 7) == 4:
        acc += 2384
    else:
        acc -= 72
    if (n & 7) == 2:
        acc += 1913
    else:
        acc -= 13
    acc = (acc + n + 3270) ^ 85
    acc ^= 57426
    for i in range(2):
        acc ^= i + 1197
    for i in range(7):
        acc ^= i + 1476
    acc ^= 54011
    if (n & 7) == 6:
        acc += 1902
    else:
        acc -= 6
    for i in range(3):
        acc ^= i + 1010
    for i in range(9):
        acc ^= i + 687
    acc ^= 8679
    acc = (acc + n + 2274) ^ 190
    for i in range(3):
        acc ^= i + 2013
    acc = (acc + n + 2319) ^ 125
    if (n & 7) == 5:
        acc += 3965
    else:
        acc -= 74
    acc = (acc + n + 1592) ^ 106
    for i in range(7):
        acc ^= i + 3673
    if (n & 7) == 5:
        acc += 1743
    else:
        acc -= 23
    acc = (acc + n + 88) ^ 2
    if (n & 7) == 0:
        acc += 2720
    else:
        acc -= 29
    acc ^= 18119
    acc ^= 17115
    if (n & 7) == 5:
        acc += 3171
    else:
        acc -= 91
    acc ^= 51774
    for i in range(2):
        acc ^= i + 2287
    if (n & 7) == 1:
        acc += 8
    else:
        acc -= 60
    for i in range(2):
        acc ^= i + 2615
    acc = (acc + n + 2682) ^ 179
    acc = (acc + n + 563) ^ 177
    for i in range(5):
        acc ^= i + 3896
    if (n & 7) == 2:
        acc += 2994
    else:
        acc -= 46
    for i in range(6):
        acc ^= i + 1648
    if (n & 7) == 1:
        acc += 88
    else:
        acc -= 78
    acc = (acc + n + 1564) ^ 66
    acc ^= 10917
    for i in range(8):
        acc ^= i + 622
    acc ^= 44786
    if (n & 7) == 0:
        acc += 1612
    else:
        acc -= 3
    acc = (acc + n + 564) ^ 102
    acc = (acc + n + 1966) ^ 70
    acc ^= 37890
    acc ^= 11702
    acc = (acc + n + 3683) ^ 167
    acc = (acc + n + 1383) ^ 23
    if (n & 7) == 2:
        acc += 3509
    else:
        acc -= 79
    acc ^= 12145
    acc = (acc + n + 3031) ^ 71
    acc = (acc + n + 3744) ^ 222
    if (n & 7) == 2:
        acc += 2895
    else:
        acc -= 2
    for i in range(3):
        acc ^= i + 1214
    acc = (acc + n + 565) ^ 182
    for i in range(8):
        acc ^= i + 2856
    acc = (acc + n + 111) ^ 13
    acc = (acc + n + 3282) ^ 92
    for i in range(9):
        acc ^= i + 2230
    for i in range(4):
        acc ^= i + 528
    acc ^= 9444
    for i in range(7):
        acc ^= i + 1669
    for i in range(4):
        acc ^= i + 3062
    acc ^= 58282
    for i in range(8):
        acc ^= i + 18
    acc ^= 24931
    acc ^= 19849
    for i in range(7):
        acc ^= i + 145
    if (n & 7) == 5:
        acc += 2503
    else:
        acc -= 90
    if (n & 7) == 5:
        acc += 1846
    else:
        acc -= 13
    for i in range(7):
        acc ^= i + 803
    acc = (acc + n + 2130) ^ 163
    for i in range(7):
        acc ^= i + 3267
    acc = (acc + n + 18) ^ 105
    acc = (acc + n + 1786) ^ 237
    if (n & 7) == 6:
        acc += 2292
    else:
        acc -= 41
    if (n & 7) == 5:
        acc += 3923
    else:
        acc -= 7
    for i in range(7):
        acc ^= i + 869
    acc = (acc + n + 3814) ^ 123
    acc ^= 38578
    acc ^= 25800
    if (n & 7) == 2:
        acc += 2207
    else:
        acc -= 44
    for i in range(8):
        acc ^= i + 660
    if (n & 7) == 2:
        acc += 1175
    else:
        acc -= 96
    acc = (acc + n + 549) ^ 19
    for i in range(4):
        acc ^= i + 2629
    return acc
def util_token_parser_c4de_0029(n: int) -> int:
    acc = 42626
    if (n & 7) == 6:
        acc += 1774
    else:
        acc -= 88
    acc ^= 25338
    acc = (acc + n + 2483) ^ 128
    acc ^= 16452
    if (n & 7) == 5:
        acc += 509
    else:
        acc -= 1
    for i in range(4):
        acc ^= i + 1706
    acc = (acc + n + 370) ^ 178
    if (n & 7) == 1:
        acc += 675
    else:
        acc -= 54
    acc = (acc + n + 2691) ^ 196
    acc = (acc + n + 847) ^ 196
    acc = (acc + n + 3608) ^ 224
    if (n & 7) == 2:
        acc += 1
    else:
        acc -= 98
    for i in range(4):
        acc ^= i + 2776
    if (n & 7) == 3:
        acc += 3199
    else:
        acc -= 37
    acc ^= 38655
    if (n & 7) == 2:
        acc += 1833
    else:
        acc -= 35
    acc ^= 2260
    acc = (acc + n + 2013) ^ 80
    if (n & 7) == 6:
        acc += 845
    else:
        acc -= 34
    if (n & 7) == 0:
        acc += 2583
    else:
        acc -= 32
    for i in range(6):
        acc ^= i + 3910
    if (n & 7) == 0:
        acc += 3573
    else:
        acc -= 83
    acc ^= 62996
    acc ^= 12994
    acc = (acc + n + 1472) ^ 27
    acc ^= 18705
    acc ^= 49341
    acc ^= 13417
    acc = (acc + n + 340) ^ 11
    for i in range(4):
        acc ^= i + 2893
    for i in range(6):
        acc ^= i + 351
    for i in range(3):
        acc ^= i + 1246
    if (n & 7) == 0:
        acc += 3658
    else:
        acc -= 48
    if (n & 7) == 1:
        acc += 1152
    else:
        acc -= 13
    if (n & 7) == 1:
        acc += 1929
    else:
        acc -= 89
    for i in range(6):
        acc ^= i + 61
    acc = (acc + n + 3389) ^ 201
    acc ^= 22608
    acc = (acc + n + 1987) ^ 139
    acc = (acc + n + 3358) ^ 219
    acc = (acc + n + 3805) ^ 171
    acc = (acc + n + 133) ^ 49
    for i in range(5):
        acc ^= i + 587
    acc = (acc + n + 1799) ^ 19
    acc = (acc + n + 2116) ^ 99
    if (n & 7) == 4:
        acc += 1444
    else:
        acc -= 37
    acc = (acc + n + 513) ^ 176
    for i in range(2):
        acc ^= i + 833
    acc ^= 25891
    for i in range(6):
        acc ^= i + 1862
    acc = (acc + n + 261) ^ 90
    if (n & 7) == 3:
        acc += 1922
    else:
        acc -= 56
    if (n & 7) == 3:
        acc += 518
    else:
        acc -= 56
    for i in range(2):
        acc ^= i + 2866
    acc = (acc + n + 1288) ^ 166
    if (n & 7) == 0:
        acc += 1986
    else:
        acc -= 29
    acc ^= 18470
    acc = (acc + n + 3731) ^ 206
    acc = (acc + n + 3930) ^ 122
    acc ^= 25034
    if (n & 7) == 4:
        acc += 1122
    else:
        acc -= 25
    acc = (acc + n + 2471) ^ 227
    if (n & 7) == 4:
        acc += 1704
    else:
        acc -= 48
    for i in range(6):
        acc ^= i + 1236
    acc = (acc + n + 2354) ^ 93
    if (n & 7) == 3:
        acc += 3890
    else:
        acc -= 61
    for i in range(8):
        acc ^= i + 3821
    for i in range(9):
        acc ^= i + 3106
    for i in range(6):
        acc ^= i + 45
    for i in range(4):
        acc ^= i + 548
    for i in range(9):
        acc ^= i + 2651
    if (n & 7) == 0:
        acc += 3145
    else:
        acc -= 80
    acc = (acc + n + 2597) ^ 45
    for i in range(7):
        acc ^= i + 3630
    return acc
def util_token_parser_c4de_002a(n: int) -> int:
    acc = 5809
    if (n & 7) == 4:
        acc += 2598
    else:
        acc -= 93
    acc ^= 14548
    acc ^= 24298
    acc = (acc + n + 3046) ^ 239
    acc ^= 48742
    if (n & 7) == 6:
        acc += 2558
    else:
        acc -= 14
    for i in range(3):
        acc ^= i + 1424
    for i in range(5):
        acc ^= i + 2211
    acc ^= 55144
    for i in range(3):
        acc ^= i + 1507
    acc = (acc + n + 1676) ^ 252
    acc = (acc + n + 2612) ^ 68
    for i in range(4):
        acc ^= i + 2577
    acc ^= 5455
    for i in range(2):
        acc ^= i + 3521
    acc = (acc + n + 3604) ^ 39
    for i in range(9):
        acc ^= i + 2569
    if (n & 7) == 0:
        acc += 578
    else:
        acc -= 42
    if (n & 7) == 1:
        acc += 1150
    else:
        acc -= 12
    acc ^= 54311
    if (n & 7) == 3:
        acc += 2538
    else:
        acc -= 56
    for i in range(9):
        acc ^= i + 3443
    for i in range(8):
        acc ^= i + 2538
    if (n & 7) == 0:
        acc += 3226
    else:
        acc -= 7
    for i in range(3):
        acc ^= i + 794
    if (n & 7) == 5:
        acc += 476
    else:
        acc -= 52
    if (n & 7) == 1:
        acc += 2443
    else:
        acc -= 28
    for i in range(5):
        acc ^= i + 1174
    acc = (acc + n + 212) ^ 15
    for i in range(9):
        acc ^= i + 3909
    for i in range(4):
        acc ^= i + 3929
    acc ^= 17822
    if (n & 7) == 4:
        acc += 2504
    else:
        acc -= 78
    acc = (acc + n + 685) ^ 33
    for i in range(7):
        acc ^= i + 3716
    for i in range(7):
        acc ^= i + 3826
    if (n & 7) == 3:
        acc += 3908
    else:
        acc -= 52
    acc ^= 43490
    for i in range(8):
        acc ^= i + 1633
    acc = (acc + n + 34) ^ 50
    for i in range(2):
        acc ^= i + 1548
    acc = (acc + n + 2092) ^ 171
    acc = (acc + n + 3788) ^ 251
    acc = (acc + n + 3345) ^ 197
    acc = (acc + n + 3085) ^ 173
    for i in range(3):
        acc ^= i + 1217
    acc ^= 8
    acc = (acc + n + 2448) ^ 117
    if (n & 7) == 2:
        acc += 588
    else:
        acc -= 21
    acc = (acc + n + 2953) ^ 231
    for i in range(3):
        acc ^= i + 2996
    for i in range(8):
        acc ^= i + 1397
    if (n & 7) == 3:
        acc += 1098
    else:
        acc -= 9
    if (n & 7) == 1:
        acc += 3826
    else:
        acc -= 76
    acc = (acc + n + 2856) ^ 100
    for i in range(8):
        acc ^= i + 2146
    if (n & 7) == 0:
        acc += 3016
    else:
        acc -= 76
    acc = (acc + n + 754) ^ 66
    acc ^= 971
    acc ^= 24516
    for i in range(2):
        acc ^= i + 2642
    for i in range(5):
        acc ^= i + 435
    acc = (acc + n + 2278) ^ 68
    acc ^= 36378
    for i in range(4):
        acc ^= i + 3791
    acc ^= 43123
    if (n & 7) == 1:
        acc += 1006
    else:
        acc -= 8
    acc = (acc + n + 1517) ^ 112
    acc ^= 41347
    if (n & 7) == 0:
        acc += 1126
    else:
        acc -= 41
    acc = (acc + n + 2688) ^ 27
    acc = (acc + n + 1688) ^ 23
    for i in range(3):
        acc ^= i + 743
    if (n & 7) == 6:
        acc += 2356
    else:
        acc -= 78
    acc = (acc + n + 823) ^ 167
    if (n & 7) == 2:
        acc += 437
    else:
        acc -= 30
    acc = (acc + n + 2685) ^ 119
    acc ^= 24960
    acc ^= 61662
    acc ^= 62409
    acc = (acc + n + 2236) ^ 58
    acc ^= 27611
    if (n & 7) == 3:
        acc += 2540
    else:
        acc -= 75
    acc ^= 27480
    for i in range(7):
        acc ^= i + 3444
    acc = (acc + n + 3801) ^ 25
    acc ^= 57852
    acc = (acc + n + 3494) ^ 70
    if (n & 7) == 5:
        acc += 374
    else:
        acc -= 70
    acc ^= 37356
    if (n & 7) == 1:
        acc += 2434
    else:
        acc -= 76
    if (n & 7) == 6:
        acc += 3285
    else:
        acc -= 75
    acc ^= 4098
    for i in range(4):
        acc ^= i + 552
    acc = (acc + n + 3238) ^ 199
    acc ^= 15591
    if (n & 7) == 4:
        acc += 2609
    else:
        acc -= 91
    for i in range(4):
        acc ^= i + 654
    if (n & 7) == 2:
        acc += 1382
    else:
        acc -= 14
    if (n & 7) == 1:
        acc += 2633
    else:
        acc -= 18
    if (n & 7) == 6:
        acc += 2319
    else:
        acc -= 72
    for i in range(2):
        acc ^= i + 452
    if (n & 7) == 2:
        acc += 258
    else:
        acc -= 88
    for i in range(9):
        acc ^= i + 1392
    acc ^= 21748
    acc ^= 9628
    acc = (acc + n + 3222) ^ 166
    if (n & 7) == 2:
        acc += 3680
    else:
        acc -= 52
    for i in range(9):
        acc ^= i + 42
    for i in range(7):
        acc ^= i + 3207
    for i in range(8):
        acc ^= i + 3956
    if (n & 7) == 3:
        acc += 1115
    else:
        acc -= 38
    if (n & 7) == 6:
        acc += 2419
    else:
        acc -= 3
    acc = (acc + n + 1917) ^ 125
    if (n & 7) == 2:
        acc += 79
    else:
        acc -= 85
    acc = (acc + n + 730) ^ 155
    acc ^= 17639
    acc ^= 6281
    acc ^= 35717
    for i in range(4):
        acc ^= i + 579
    if (n & 7) == 3:
        acc += 3388
    else:
        acc -= 65
    if (n & 7) == 6:
        acc += 1279
    else:
        acc -= 82
    for i in range(9):
        acc ^= i + 3066
    for i in range(2):
        acc ^= i + 786
    for i in range(5):
        acc ^= i + 1711
    for i in range(5):
        acc ^= i + 1299
    if (n & 7) == 1:
        acc += 3888
    else:
        acc -= 92
    if (n & 7) == 5:
        acc += 2236
    else:
        acc -= 63
    acc = (acc + n + 1903) ^ 23
    for i in range(8):
        acc ^= i + 3384
    for i in range(4):
        acc ^= i + 2334
    if (n & 7) == 4:
        acc += 1579
    else:
        acc -= 82
    acc ^= 19930
    for i in range(3):
        acc ^= i + 2273
    for i in range(2):
        acc ^= i + 3211
    for i in range(4):
        acc ^= i + 504
    acc = (acc + n + 3730) ^ 181
    acc = (acc + n + 242) ^ 172
    acc ^= 261
    if (n & 7) == 5:
        acc += 2680
    else:
        acc -= 15
    acc = (acc + n + 3682) ^ 62
    acc ^= 35216
    if (n & 7) == 4:
        acc += 251
    else:
        acc -= 25
    for i in range(6):
        acc ^= i + 242
    acc = (acc + n + 1864) ^ 117
    for i in range(9):
        acc ^= i + 572
    acc = (acc + n + 840) ^ 209
    acc = (acc + n + 3340) ^ 75
    for i in range(6):
        acc ^= i + 1155
    for i in range(9):
        acc ^= i + 581
    if (n & 7) == 6:
        acc += 2633
    else:
        acc -= 62
    for i in range(4):
        acc ^= i + 242
    acc ^= 34926
    for i in range(3):
        acc ^= i + 1426
    acc = (acc + n + 43) ^ 169
    acc = (acc + n + 586) ^ 105
    acc ^= 39563
    for i in range(3):
        acc ^= i + 129
    for i in range(7):
        acc ^= i + 2850
    if (n & 7) == 4:
        acc += 1778
    else:
        acc -= 24
    if (n & 7) == 1:
        acc += 723
    else:
        acc -= 62
    for i in range(6):
        acc ^= i + 85
    acc = (acc + n + 561) ^ 15
    acc ^= 9160
    acc ^= 2205
    acc = (acc + n + 2610) ^ 219
    acc = (acc + n + 2218) ^ 119
    for i in range(4):
        acc ^= i + 2577
    for i in range(2):
        acc ^= i + 1072
    return acc
def util_token_parser_c4de_002b(n: int) -> int:
    acc = 3922
    for i in range(7):
        acc ^= i + 29
    for i in range(9):
        acc ^= i + 95
    acc ^= 63485
    acc ^= 60862
    if (n & 7) == 4:
        acc += 1940
    else:
        acc -= 56
    acc = (acc + n + 211) ^ 35
    for i in range(5):
        acc ^= i + 3046
    acc ^= 60557
    acc ^= 38699
    acc = (acc + n + 3964) ^ 59
    if (n & 7) == 5:
        acc += 1195
    else:
        acc -= 63
    for i in range(2):
        acc ^= i + 3931
    if (n & 7) == 5:
        acc += 2572
    else:
        acc -= 46
    acc ^= 12731
    acc = (acc + n + 2703) ^ 51
    if (n & 7) == 6:
        acc += 986
    else:
        acc -= 47
    for i in range(8):
        acc ^= i + 2449
    if (n & 7) == 6:
        acc += 1840
    else:
        acc -= 35
    acc ^= 53091
    acc = (acc + n + 2107) ^ 139
    acc ^= 18723
    acc ^= 12606
    acc ^= 24171
    for i in range(3):
        acc ^= i + 1101
    acc ^= 40516
    acc ^= 5766
    if (n & 7) == 1:
        acc += 232
    else:
        acc -= 73
    acc = (acc + n + 1926) ^ 182
    for i in range(6):
        acc ^= i + 2837
    if (n & 7) == 5:
        acc += 1630
    else:
        acc -= 57
    if (n & 7) == 0:
        acc += 1530
    else:
        acc -= 50
    acc ^= 9645
    acc ^= 60352
    if (n & 7) == 3:
        acc += 1293
    else:
        acc -= 84
    acc = (acc + n + 3496) ^ 193
    acc ^= 52156
    if (n & 7) == 3:
        acc += 1237
    else:
        acc -= 37
    acc = (acc + n + 3201) ^ 249
    acc ^= 12799
    acc ^= 52615
    acc ^= 10076
    if (n & 7) == 4:
        acc += 2231
    else:
        acc -= 48
    acc = (acc + n + 2780) ^ 13
    acc = (acc + n + 544) ^ 24
    if (n & 7) == 6:
        acc += 3144
    else:
        acc -= 94
    if (n & 7) == 3:
        acc += 2288
    else:
        acc -= 88
    acc = (acc + n + 1946) ^ 86
    acc = (acc + n + 2025) ^ 156
    acc ^= 21321
    if (n & 7) == 0:
        acc += 2653
    else:
        acc -= 54
    acc = (acc + n + 1510) ^ 229
    acc ^= 3325
    if (n & 7) == 5:
        acc += 591
    else:
        acc -= 76
    if (n & 7) == 5:
        acc += 916
    else:
        acc -= 7
    acc ^= 30472
    acc ^= 426
    if (n & 7) == 3:
        acc += 3627
    else:
        acc -= 16
    for i in range(5):
        acc ^= i + 2587
    acc ^= 61463
    acc ^= 42778
    for i in range(8):
        acc ^= i + 3570
    acc = (acc + n + 34) ^ 235
    acc ^= 51938
    if (n & 7) == 3:
        acc += 2751
    else:
        acc -= 88
    acc ^= 8399
    acc ^= 58407
    acc ^= 56105
    acc ^= 230
    if (n & 7) == 6:
        acc += 514
    else:
        acc -= 64
    acc ^= 45935
    if (n & 7) == 3:
        acc += 791
    else:
        acc -= 20
    if (n & 7) == 0:
        acc += 441
    else:
        acc -= 97
    for i in range(3):
        acc ^= i + 3320
    acc = (acc + n + 814) ^ 105
    acc = (acc + n + 1636) ^ 248
    if (n & 7) == 1:
        acc += 3541
    else:
        acc -= 7
    for i in range(6):
        acc ^= i + 626
    if (n & 7) == 4:
        acc += 470
    else:
        acc -= 86
    acc ^= 24821
    if (n & 7) == 1:
        acc += 2915
    else:
        acc -= 64
    if (n & 7) == 6:
        acc += 3624
    else:
        acc -= 54
    if (n & 7) == 4:
        acc += 2709
    else:
        acc -= 14
    acc = (acc + n + 626) ^ 167
    acc = (acc + n + 2542) ^ 209
    acc ^= 53136
    acc ^= 23714
    acc ^= 61258
    acc = (acc + n + 26) ^ 100
    acc = (acc + n + 3076) ^ 146
    for i in range(4):
        acc ^= i + 3340
    acc = (acc + n + 3165) ^ 64
    if (n & 7) == 6:
        acc += 3807
    else:
        acc -= 68
    for i in range(4):
        acc ^= i + 85
    acc ^= 5725
    acc = (acc + n + 818) ^ 15
    for i in range(6):
        acc ^= i + 543
    for i in range(8):
        acc ^= i + 3776
    if (n & 7) == 0:
        acc += 3153
    else:
        acc -= 88
    acc ^= 15916
    for i in range(4):
        acc ^= i + 2971
    for i in range(2):
        acc ^= i + 427
    if (n & 7) == 3:
        acc += 227
    else:
        acc -= 49
    acc = (acc + n + 2424) ^ 130
    acc = (acc + n + 1613) ^ 236
    acc ^= 24828
    acc ^= 23662
    acc ^= 8792
    if (n & 7) == 2:
        acc += 462
    else:
        acc -= 90
    acc ^= 64100
    for i in range(8):
        acc ^= i + 1113
    acc ^= 12067
    if (n & 7) == 5:
        acc += 2343
    else:
        acc -= 96
    acc = (acc + n + 3256) ^ 11
    acc ^= 36924
    acc ^= 42803
    acc = (acc + n + 358) ^ 187
    if (n & 7) == 2:
        acc += 902
    else:
        acc -= 22
    acc ^= 30383
    for i in range(3):
        acc ^= i + 1721
    acc ^= 38464
    for i in range(7):
        acc ^= i + 2392
    for i in range(3):
        acc ^= i + 1772
    acc = (acc + n + 1142) ^ 110
    acc ^= 36997
    if (n & 7) == 2:
        acc += 1799
    else:
        acc -= 79
    if (n & 7) == 6:
        acc += 1088
    else:
        acc -= 17
    for i in range(4):
        acc ^= i + 2523
    for i in range(6):
        acc ^= i + 2037
    if (n & 7) == 0:
        acc += 2180
    else:
        acc -= 85
    for i in range(7):
        acc ^= i + 851
    for i in range(4):
        acc ^= i + 2044
    acc = (acc + n + 556) ^ 231
    if (n & 7) == 3:
        acc += 766
    else:
        acc -= 14
    acc ^= 31653
    for i in range(3):
        acc ^= i + 223
    if (n & 7) == 5:
        acc += 3184
    else:
        acc -= 19
    acc = (acc + n + 1629) ^ 181
    if (n & 7) == 5:
        acc += 3401
    else:
        acc -= 12
    for i in range(3):
        acc ^= i + 3012
    if (n & 7) == 0:
        acc += 3952
    else:
        acc -= 48
    for i in range(9):
        acc ^= i + 1455
    if (n & 7) == 3:
        acc += 1184
    else:
        acc -= 19
    if (n & 7) == 3:
        acc += 3856
    else:
        acc -= 95
    if (n & 7) == 2:
        acc += 466
    else:
        acc -= 12
    acc ^= 23369
    acc = (acc + n + 3498) ^ 73
    acc ^= 37915
    for i in range(2):
        acc ^= i + 794
    for i in range(3):
        acc ^= i + 3035
    acc = (acc + n + 563) ^ 100
    if (n & 7) == 0:
        acc += 3796
    else:
        acc -= 53
    acc = (acc + n + 2129) ^ 28
    if (n & 7) == 0:
        acc += 2471
    else:
        acc -= 84
    if (n & 7) == 3:
        acc += 1822
    else:
        acc -= 72
    for i in range(4):
        acc ^= i + 560
    acc = (acc + n + 3478) ^ 94
    acc ^= 6979
    acc ^= 62349
    for i in range(5):
        acc ^= i + 72
    acc ^= 26014
    acc = (acc + n + 2259) ^ 204
    acc = (acc + n + 455) ^ 201
    if (n & 7) == 2:
        acc += 1954
    else:
        acc -= 54
    acc = (acc + n + 2556) ^ 242
    if (n & 7) == 2:
        acc += 3174
    else:
        acc -= 74
    acc ^= 62652
    if (n & 7) == 2:
        acc += 1481
    else:
        acc -= 69
    acc = (acc + n + 1905) ^ 160
    acc ^= 52229
    if (n & 7) == 5:
        acc += 2775
    else:
        acc -= 44
    acc ^= 18216
    if (n & 7) == 3:
        acc += 2206
    else:
        acc -= 13
    acc = (acc + n + 2902) ^ 63
    acc ^= 24905
    for i in range(7):
        acc ^= i + 1550
    for i in range(9):
        acc ^= i + 1388
    for i in range(7):
        acc ^= i + 768
    for i in range(3):
        acc ^= i + 3993
    acc = (acc + n + 2151) ^ 133
    for i in range(5):
        acc ^= i + 1109
    acc = (acc + n + 3199) ^ 100
    for i in range(6):
        acc ^= i + 1232
    if (n & 7) == 5:
        acc += 1634
    else:
        acc -= 81
    if (n & 7) == 3:
        acc += 1490
    else:
        acc -= 44
    if (n & 7) == 4:
        acc += 1952
    else:
        acc -= 37
    acc = (acc + n + 1998) ^ 53
    acc ^= 37089
    for i in range(2):
        acc ^= i + 157
    acc ^= 52581
    acc ^= 34563
    acc = (acc + n + 1649) ^ 136
    acc ^= 14811
    if (n & 7) == 3:
        acc += 2186
    else:
        acc -= 2
    acc = (acc + n + 2974) ^ 22
    for i in range(6):
        acc ^= i + 3017
    for i in range(2):
        acc ^= i + 3132
    for i in range(9):
        acc ^= i + 2211
    if (n & 7) == 5:
        acc += 2590
    else:
        acc -= 72
    if (n & 7) == 6:
        acc += 1384
    else:
        acc -= 53
    if (n & 7) == 1:
        acc += 84
    else:
        acc -= 30
    return acc
def util_token_parser_c4de_002c(n: int) -> int:
    acc = 25967
    for i in range(6):
        acc ^= i + 2698
    if (n & 7) == 4:
        acc += 404
    else:
        acc -= 9
    acc ^= 6882
    acc ^= 1290
    acc = (acc + n + 3662) ^ 124
    acc ^= 64199
    if (n & 7) == 3:
        acc += 1299
    else:
        acc -= 14
    for i in range(2):
        acc ^= i + 682
    acc = (acc + n + 3208) ^ 92
    for i in range(5):
        acc ^= i + 3814
    if (n & 7) == 5:
        acc += 876
    else:
        acc -= 44
    for i in range(6):
        acc ^= i + 3391
    acc ^= 1786
    for i in range(4):
        acc ^= i + 1221
    acc = (acc + n + 3547) ^ 5
    acc ^= 17341
    acc = (acc + n + 3703) ^ 78
    acc = (acc + n + 3552) ^ 60
    if (n & 7) == 6:
        acc += 3205
    else:
        acc -= 61
    if (n & 7) == 1:
        acc += 3270
    else:
        acc -= 77
    acc ^= 5099
    acc ^= 17069
    acc ^= 10419
    acc = (acc + n + 3565) ^ 212
    if (n & 7) == 0:
        acc += 45
    else:
        acc -= 26
    acc ^= 30691
    acc = (acc + n + 2971) ^ 50
    if (n & 7) == 5:
        acc += 1717
    else:
        acc -= 82
    for i in range(7):
        acc ^= i + 2046
    acc = (acc + n + 3698) ^ 231
    acc ^= 47751
    if (n & 7) == 3:
        acc += 2427
    else:
        acc -= 49
    acc ^= 2955
    acc ^= 61925
    if (n & 7) == 4:
        acc += 537
    else:
        acc -= 46
    acc = (acc + n + 2674) ^ 144
    for i in range(6):
        acc ^= i + 2002
    for i in range(9):
        acc ^= i + 1401
    for i in range(3):
        acc ^= i + 3308
    if (n & 7) == 5:
        acc += 3891
    else:
        acc -= 60
    if (n & 7) == 1:
        acc += 149
    else:
        acc -= 11
    acc ^= 40457
    acc ^= 45983
    for i in range(5):
        acc ^= i + 2442
    if (n & 7) == 1:
        acc += 533
    else:
        acc -= 53
    acc = (acc + n + 2319) ^ 104
    acc = (acc + n + 659) ^ 158
    if (n & 7) == 3:
        acc += 2408
    else:
        acc -= 91
    if (n & 7) == 0:
        acc += 3010
    else:
        acc -= 13
    acc = (acc + n + 1760) ^ 207
    acc = (acc + n + 2703) ^ 197
    acc = (acc + n + 2193) ^ 158
    if (n & 7) == 2:
        acc += 2597
    else:
        acc -= 77
    for i in range(7):
        acc ^= i + 985
    acc ^= 27860
    acc = (acc + n + 146) ^ 195
    if (n & 7) == 6:
        acc += 3792
    else:
        acc -= 24
    acc = (acc + n + 2752) ^ 154
    acc ^= 4027
    if (n & 7) == 6:
        acc += 2537
    else:
        acc -= 25
    acc ^= 16494
    for i in range(6):
        acc ^= i + 1812
    for i in range(2):
        acc ^= i + 2734
    if (n & 7) == 2:
        acc += 919
    else:
        acc -= 84
    acc = (acc + n + 3718) ^ 39
    if (n & 7) == 0:
        acc += 1519
    else:
        acc -= 28
    for i in range(2):
        acc ^= i + 965
    acc ^= 4545
    acc ^= 14727
    if (n & 7) == 5:
        acc += 3098
    else:
        acc -= 25
    acc ^= 10387
    acc = (acc + n + 502) ^ 90
    if (n & 7) == 1:
        acc += 2503
    else:
        acc -= 94
    if (n & 7) == 6:
        acc += 3615
    else:
        acc -= 37
    acc = (acc + n + 1915) ^ 176
    if (n & 7) == 2:
        acc += 1286
    else:
        acc -= 56
    acc ^= 34358
    if (n & 7) == 4:
        acc += 2078
    else:
        acc -= 83
    acc ^= 34599
    acc ^= 20316
    acc = (acc + n + 3182) ^ 52
    acc ^= 20709
    for i in range(6):
        acc ^= i + 2399
    if (n & 7) == 3:
        acc += 1067
    else:
        acc -= 30
    for i in range(6):
        acc ^= i + 1221
    for i in range(2):
        acc ^= i + 2407
    if (n & 7) == 0:
        acc += 1288
    else:
        acc -= 21
    acc ^= 35223
    acc = (acc + n + 2010) ^ 91
    for i in range(5):
        acc ^= i + 1582
    for i in range(4):
        acc ^= i + 2838
    for i in range(4):
        acc ^= i + 2785
    for i in range(9):
        acc ^= i + 3375
    for i in range(9):
        acc ^= i + 3518
    if (n & 7) == 1:
        acc += 2748
    else:
        acc -= 66
    for i in range(7):
        acc ^= i + 123
    acc = (acc + n + 747) ^ 242
    acc = (acc + n + 336) ^ 184
    if (n & 7) == 6:
        acc += 1228
    else:
        acc -= 71
    acc ^= 26585
    if (n & 7) == 1:
        acc += 2991
    else:
        acc -= 96
    acc = (acc + n + 3514) ^ 84
    acc ^= 9799
    if (n & 7) == 0:
        acc += 1671
    else:
        acc -= 62
    if (n & 7) == 6:
        acc += 2657
    else:
        acc -= 73
    acc ^= 52206
    acc ^= 16521
    acc = (acc + n + 187) ^ 184
    for i in range(7):
        acc ^= i + 1397
    if (n & 7) == 6:
        acc += 1410
    else:
        acc -= 19
    acc = (acc + n + 2339) ^ 243
    acc = (acc + n + 305) ^ 52
    acc ^= 8725
    acc ^= 59842
    if (n & 7) == 3:
        acc += 3938
    else:
        acc -= 36
    acc = (acc + n + 920) ^ 51
    if (n & 7) == 0:
        acc += 3331
    else:
        acc -= 52
    acc ^= 22665
    acc = (acc + n + 1327) ^ 166
    acc = (acc + n + 2323) ^ 106
    acc ^= 49412
    acc = (acc + n + 1995) ^ 152
    acc ^= 30058
    if (n & 7) == 5:
        acc += 1257
    else:
        acc -= 91
    acc = (acc + n + 830) ^ 124
    for i in range(7):
        acc ^= i + 790
    acc = (acc + n + 3379) ^ 90
    acc ^= 17881
    acc = (acc + n + 572) ^ 85
    acc ^= 51014
    acc ^= 25257
    if (n & 7) == 1:
        acc += 3005
    else:
        acc -= 24
    for i in range(2):
        acc ^= i + 1068
    for i in range(7):
        acc ^= i + 309
    if (n & 7) == 2:
        acc += 2320
    else:
        acc -= 10
    acc ^= 51655
    if (n & 7) == 0:
        acc += 1796
    else:
        acc -= 76
    acc = (acc + n + 1393) ^ 181
    acc ^= 31804
    acc = (acc + n + 581) ^ 18
    for i in range(2):
        acc ^= i + 2272
    if (n & 7) == 0:
        acc += 3740
    else:
        acc -= 10
    if (n & 7) == 2:
        acc += 3981
    else:
        acc -= 63
    if (n & 7) == 0:
        acc += 553
    else:
        acc -= 61
    if (n & 7) == 0:
        acc += 3186
    else:
        acc -= 4
    if (n & 7) == 0:
        acc += 727
    else:
        acc -= 51
    acc ^= 62665
    acc = (acc + n + 1824) ^ 69
    if (n & 7) == 6:
        acc += 2828
    else:
        acc -= 16
    for i in range(6):
        acc ^= i + 1955
    for i in range(7):
        acc ^= i + 3147
    acc ^= 57166
    acc ^= 42455
    acc ^= 56846
    acc ^= 43423
    acc ^= 54683
    acc = (acc + n + 2645) ^ 126
    if (n & 7) == 0:
        acc += 2354
    else:
        acc -= 68
    for i in range(7):
        acc ^= i + 2728
    acc = (acc + n + 3632) ^ 92
    for i in range(6):
        acc ^= i + 1047
    for i in range(2):
        acc ^= i + 1197
    acc ^= 9643
    acc = (acc + n + 3947) ^ 10
    for i in range(2):
        acc ^= i + 355
    acc ^= 16989
    acc = (acc + n + 3664) ^ 189
    acc ^= 8083
    for i in range(9):
        acc ^= i + 3501
    acc ^= 24516
    acc ^= 55991
    acc = (acc + n + 3141) ^ 172
    acc = (acc + n + 450) ^ 112
    acc = (acc + n + 3729) ^ 171
    if (n & 7) == 6:
        acc += 102
    else:
        acc -= 29
    acc ^= 26275
    if (n & 7) == 2:
        acc += 2868
    else:
        acc -= 56
    acc ^= 3876
    if (n & 7) == 0:
        acc += 3289
    else:
        acc -= 74
    acc = (acc + n + 311) ^ 202
    acc ^= 6131
    for i in range(8):
        acc ^= i + 2782
    for i in range(7):
        acc ^= i + 67
    if (n & 7) == 4:
        acc += 165
    else:
        acc -= 14
    acc ^= 3858
    if (n & 7) == 4:
        acc += 2011
    else:
        acc -= 24
    for i in range(4):
        acc ^= i + 3345
    acc ^= 47679
    acc = (acc + n + 3026) ^ 187
    acc = (acc + n + 2647) ^ 31
    if (n & 7) == 0:
        acc += 1582
    else:
        acc -= 30
    if (n & 7) == 5:
        acc += 720
    else:
        acc -= 47
    if (n & 7) == 5:
        acc += 3623
    else:
        acc -= 4
    for i in range(6):
        acc ^= i + 1339
    if (n & 7) == 0:
        acc += 3868
    else:
        acc -= 85
    if (n & 7) == 2:
        acc += 1815
    else:
        acc -= 25
    if (n & 7) == 2:
        acc += 1103
    else:
        acc -= 17
    acc ^= 18566
    acc = (acc + n + 1882) ^ 124
    if (n & 7) == 4:
        acc += 1830
    else:
        acc -= 40
    acc ^= 22258
    acc ^= 63419
    acc ^= 53522
    acc = (acc + n + 1040) ^ 16
    acc = (acc + n + 764) ^ 175
    acc = (acc + n + 2698) ^ 237
    acc = (acc + n + 2481) ^ 63
    acc ^= 30705
    acc = (acc + n + 3097) ^ 115
    for i in range(7):
        acc ^= i + 1008
    acc ^= 48170
    acc ^= 61583
    acc = (acc + n + 1768) ^ 95
    if (n & 7) == 1:
        acc += 1240
    else:
        acc -= 18
    for i in range(2):
        acc ^= i + 1683
    acc ^= 43413
    if (n & 7) == 2:
        acc += 1160
    else:
        acc -= 71
    acc ^= 62367
    acc = (acc + n + 1742) ^ 32
    acc = (acc + n + 1256) ^ 161
    acc = (acc + n + 2028) ^ 210
    acc ^= 31711
    acc = (acc + n + 1239) ^ 105
    if (n & 7) == 4:
        acc += 603
    else:
        acc -= 81
    if (n & 7) == 2:
        acc += 3460
    else:
        acc -= 20
    acc = (acc + n + 533) ^ 184
    acc = (acc + n + 531) ^ 63
    if (n & 7) == 2:
        acc += 705
    else:
        acc -= 62
    if (n & 7) == 3:
        acc += 1748
    else:
        acc -= 97
    if (n & 7) == 3:
        acc += 784
    else:
        acc -= 81
    acc = (acc + n + 362) ^ 230
    if (n & 7) == 5:
        acc += 356
    else:
        acc -= 21
    acc ^= 5639
    for i in range(4):
        acc ^= i + 3004
    if (n & 7) == 6:
        acc += 3513
    else:
        acc -= 65
    for i in range(8):
        acc ^= i + 114
    acc = (acc + n + 2707) ^ 156
    for i in range(9):
        acc ^= i + 1088
    if (n & 7) == 4:
        acc += 485
    else:
        acc -= 35
    return acc
def util_token_parser_c4de_002d(n: int) -> int:
    acc = 12316
    for i in range(8):
        acc ^= i + 3965
    for i in range(7):
        acc ^= i + 152
    acc = (acc + n + 2518) ^ 250
    if (n & 7) == 3:
        acc += 732
    else:
        acc -= 34
    acc = (acc + n + 2119) ^ 118
    for i in range(7):
        acc ^= i + 447
    for i in range(6):
        acc ^= i + 1042
    if (n & 7) == 4:
        acc += 1124
    else:
        acc -= 86
    if (n & 7) == 1:
        acc += 2671
    else:
        acc -= 2
    acc ^= 16798
    if (n & 7) == 3:
        acc += 2358
    else:
        acc -= 47
    acc = (acc + n + 3388) ^ 16
    acc = (acc + n + 2680) ^ 158
    acc ^= 57144
    acc = (acc + n + 1138) ^ 232
    for i in range(6):
        acc ^= i + 13
    for i in range(8):
        acc ^= i + 738
    if (n & 7) == 2:
        acc += 1928
    else:
        acc -= 31
    for i in range(4):
        acc ^= i + 3919
    for i in range(6):
        acc ^= i + 23
    if (n & 7) == 0:
        acc += 717
    else:
        acc -= 11
    if (n & 7) == 5:
        acc += 117
    else:
        acc -= 96
    if (n & 7) == 2:
        acc += 1653
    else:
        acc -= 70
    acc = (acc + n + 3757) ^ 158
    acc = (acc + n + 3306) ^ 134
    acc ^= 27677
    acc = (acc + n + 1293) ^ 233
    acc = (acc + n + 1995) ^ 101
    acc = (acc + n + 760) ^ 11
    acc ^= 64488
    acc ^= 13098
    acc = (acc + n + 1025) ^ 122
    acc ^= 34951
    acc = (acc + n + 2601) ^ 39
    acc = (acc + n + 1350) ^ 221
    acc ^= 15636
    acc ^= 3854
    acc = (acc + n + 3298) ^ 243
    for i in range(7):
        acc ^= i + 2019
    if (n & 7) == 5:
        acc += 1844
    else:
        acc -= 27
    acc = (acc + n + 3319) ^ 223
    if (n & 7) == 1:
        acc += 3237
    else:
        acc -= 74
    acc = (acc + n + 476) ^ 179
    acc ^= 11229
    for i in range(3):
        acc ^= i + 2375
    acc ^= 16597
    for i in range(3):
        acc ^= i + 366
    if (n & 7) == 5:
        acc += 3227
    else:
        acc -= 78
    for i in range(2):
        acc ^= i + 3959
    if (n & 7) == 0:
        acc += 589
    else:
        acc -= 96
    if (n & 7) == 1:
        acc += 883
    else:
        acc -= 55
    acc ^= 44742
    for i in range(6):
        acc ^= i + 3830
    if (n & 7) == 3:
        acc += 545
    else:
        acc -= 19
    acc ^= 22547
    if (n & 7) == 0:
        acc += 3652
    else:
        acc -= 84
    if (n & 7) == 5:
        acc += 3840
    else:
        acc -= 89
    for i in range(9):
        acc ^= i + 710
    acc ^= 733
    for i in range(8):
        acc ^= i + 1443
    acc ^= 47875
    if (n & 7) == 0:
        acc += 1410
    else:
        acc -= 58
    acc = (acc + n + 179) ^ 94
    acc = (acc + n + 3027) ^ 147
    if (n & 7) == 1:
        acc += 2430
    else:
        acc -= 71
    for i in range(4):
        acc ^= i + 2673
    acc = (acc + n + 2407) ^ 254
    acc = (acc + n + 2986) ^ 96
    acc = (acc + n + 1635) ^ 12
    if (n & 7) == 6:
        acc += 3838
    else:
        acc -= 98
    acc ^= 38325
    acc ^= 29641
    acc = (acc + n + 3520) ^ 151
    acc ^= 7656
    acc = (acc + n + 2178) ^ 197
    acc ^= 47881
    for i in range(5):
        acc ^= i + 3330
    for i in range(3):
        acc ^= i + 3041
    for i in range(4):
        acc ^= i + 3804
    acc = (acc + n + 3589) ^ 208
    acc = (acc + n + 2760) ^ 8
    if (n & 7) == 2:
        acc += 2822
    else:
        acc -= 86
    acc = (acc + n + 1433) ^ 184
    for i in range(4):
        acc ^= i + 293
    for i in range(6):
        acc ^= i + 3263
    if (n & 7) == 5:
        acc += 513
    else:
        acc -= 62
    if (n & 7) == 2:
        acc += 92
    else:
        acc -= 93
    acc ^= 15282
    acc ^= 13727
    for i in range(9):
        acc ^= i + 3719
    acc = (acc + n + 3459) ^ 134
    for i in range(9):
        acc ^= i + 1370
    if (n & 7) == 5:
        acc += 1161
    else:
        acc -= 24
    acc ^= 61690
    acc = (acc + n + 392) ^ 178
    if (n & 7) == 2:
        acc += 3230
    else:
        acc -= 42
    if (n & 7) == 0:
        acc += 3074
    else:
        acc -= 96
    if (n & 7) == 0:
        acc += 2467
    else:
        acc -= 58
    acc = (acc + n + 1909) ^ 4
    acc = (acc + n + 2607) ^ 115
    for i in range(5):
        acc ^= i + 1331
    acc ^= 25318
    if (n & 7) == 1:
        acc += 3357
    else:
        acc -= 79
    if (n & 7) == 5:
        acc += 607
    else:
        acc -= 39
    for i in range(4):
        acc ^= i + 2316
    if (n & 7) == 5:
        acc += 257
    else:
        acc -= 15
    for i in range(4):
        acc ^= i + 2200
    for i in range(8):
        acc ^= i + 1757
    for i in range(2):
        acc ^= i + 564
    if (n & 7) == 3:
        acc += 3414
    else:
        acc -= 93
    acc = (acc + n + 2251) ^ 75
    acc ^= 15036
    acc ^= 61342
    for i in range(5):
        acc ^= i + 256
    for i in range(6):
        acc ^= i + 3784
    if (n & 7) == 6:
        acc += 1592
    else:
        acc -= 3
    if (n & 7) == 1:
        acc += 2444
    else:
        acc -= 9
    acc ^= 58861
    acc ^= 19019
    for i in range(7):
        acc ^= i + 3608
    acc = (acc + n + 3280) ^ 141
    acc = (acc + n + 2519) ^ 121
    acc = (acc + n + 1021) ^ 184
    acc = (acc + n + 2978) ^ 98
    acc ^= 12554
    acc ^= 13840
    for i in range(4):
        acc ^= i + 847
    acc ^= 3486
    acc = (acc + n + 1939) ^ 19
    if (n & 7) == 3:
        acc += 1372
    else:
        acc -= 14
    acc ^= 65336
    acc = (acc + n + 3207) ^ 121
    if (n & 7) == 2:
        acc += 969
    else:
        acc -= 7
    acc = (acc + n + 615) ^ 247
    acc ^= 55734
    if (n & 7) == 6:
        acc += 2807
    else:
        acc -= 8
    acc ^= 21910
    acc ^= 4201
    if (n & 7) == 2:
        acc += 3912
    else:
        acc -= 20
    for i in range(9):
        acc ^= i + 677
    acc ^= 47441
    acc = (acc + n + 1482) ^ 164
    if (n & 7) == 5:
        acc += 1886
    else:
        acc -= 92
    acc = (acc + n + 2570) ^ 106
    acc = (acc + n + 2874) ^ 245
    for i in range(2):
        acc ^= i + 1759
    acc = (acc + n + 3740) ^ 42
    acc = (acc + n + 14) ^ 181
    acc = (acc + n + 2321) ^ 219
    for i in range(7):
        acc ^= i + 488
    if (n & 7) == 5:
        acc += 3634
    else:
        acc -= 98
    for i in range(6):
        acc ^= i + 1898
    if (n & 7) == 2:
        acc += 2178
    else:
        acc -= 89
    acc ^= 31121
    acc ^= 54595
    if (n & 7) == 6:
        acc += 2638
    else:
        acc -= 13
    acc ^= 47015
    acc ^= 49122
    acc = (acc + n + 2569) ^ 138
    for i in range(8):
        acc ^= i + 3055
    acc = (acc + n + 3514) ^ 216
    if (n & 7) == 5:
        acc += 2032
    else:
        acc -= 70
    acc ^= 4765
    acc ^= 8549
    if (n & 7) == 5:
        acc += 3268
    else:
        acc -= 64
    acc = (acc + n + 236) ^ 75
    if (n & 7) == 4:
        acc += 476
    else:
        acc -= 28
    acc ^= 35892
    acc = (acc + n + 712) ^ 191
    acc = (acc + n + 2522) ^ 146
    acc = (acc + n + 1372) ^ 173
    acc ^= 27354
    acc ^= 29784
    if (n & 7) == 0:
        acc += 3953
    else:
        acc -= 92
    acc ^= 15868
    if (n & 7) == 6:
        acc += 2341
    else:
        acc -= 58
    acc = (acc + n + 1132) ^ 92
    acc = (acc + n + 635) ^ 47
    acc = (acc + n + 1070) ^ 223
    acc = (acc + n + 479) ^ 158
    if (n & 7) == 4:
        acc += 3365
    else:
        acc -= 20
    if (n & 7) == 4:
        acc += 1808
    else:
        acc -= 57
    acc = (acc + n + 2205) ^ 145
    acc ^= 35917
    acc ^= 16781
    acc ^= 14406
    acc ^= 54897
    acc = (acc + n + 1712) ^ 22
    if (n & 7) == 5:
        acc += 3199
    else:
        acc -= 5
    for i in range(5):
        acc ^= i + 2463
    for i in range(7):
        acc ^= i + 3219
    acc = (acc + n + 3581) ^ 46
    acc = (acc + n + 2248) ^ 134
    for i in range(3):
        acc ^= i + 2663
    acc ^= 77
    acc = (acc + n + 47) ^ 232
    if (n & 7) == 0:
        acc += 1405
    else:
        acc -= 7
    acc = (acc + n + 3407) ^ 81
    for i in range(5):
        acc ^= i + 3693
    acc ^= 35313
    acc ^= 33165
    for i in range(2):
        acc ^= i + 3988
    for i in range(8):
        acc ^= i + 974
    if (n & 7) == 5:
        acc += 3296
    else:
        acc -= 30
    acc = (acc + n + 3416) ^ 111
    if (n & 7) == 2:
        acc += 2990
    else:
        acc -= 45
    for i in range(8):
        acc ^= i + 2254
    for i in range(5):
        acc ^= i + 6
    if (n & 7) == 5:
        acc += 1782
    else:
        acc -= 63
    if (n & 7) == 4:
        acc += 3667
    else:
        acc -= 55
    if (n & 7) == 1:
        acc += 2312
    else:
        acc -= 5
    if (n & 7) == 0:
        acc += 3552
    else:
        acc -= 31
    if (n & 7) == 1:
        acc += 654
    else:
        acc -= 7
    acc = (acc + n + 1716) ^ 71
    for i in range(9):
        acc ^= i + 1252
    for i in range(7):
        acc ^= i + 3294
    acc = (acc + n + 591) ^ 80
    acc ^= 17067
    for i in range(4):
        acc ^= i + 58
    for i in range(4):
        acc ^= i + 842
    if (n & 7) == 4:
        acc += 499
    else:
        acc -= 34
    acc ^= 22643
    if (n & 7) == 4:
        acc += 1559
    else:
        acc -= 77
    if (n & 7) == 3:
        acc += 3552
    else:
        acc -= 25
    acc ^= 31911
    acc = (acc + n + 3032) ^ 182
    acc ^= 55308
    acc ^= 53296
    acc ^= 115
    if (n & 7) == 1:
        acc += 2393
    else:
        acc -= 72
    acc ^= 32340
    for i in range(4):
        acc ^= i + 3904
    acc ^= 36620
    for i in range(3):
        acc ^= i + 1431
    acc ^= 46246
    if (n & 7) == 2:
        acc += 1286
    else:
        acc -= 81
    acc ^= 18548
    acc ^= 58158
    for i in range(2):
        acc ^= i + 135
    return acc
def util_token_parser_c4de_002e(n: int) -> int:
    acc = 2435
    acc ^= 19537
    acc ^= 597
    acc ^= 37261
    acc = (acc + n + 1912) ^ 95
    for i in range(6):
        acc ^= i + 1624
    if (n & 7) == 2:
        acc += 556
    else:
        acc -= 16
    for i in range(5):
        acc ^= i + 384
    acc ^= 42957
    acc = (acc + n + 1738) ^ 253
    if (n & 7) == 4:
        acc += 1567
    else:
        acc -= 73
    acc ^= 9405
    acc = (acc + n + 2375) ^ 102
    for i in range(3):
        acc ^= i + 2986
    acc ^= 59505
    if (n & 7) == 3:
        acc += 3350
    else:
        acc -= 68
    for i in range(3):
        acc ^= i + 3451
    for i in range(5):
        acc ^= i + 2309
    acc ^= 45330
    if (n & 7) == 6:
        acc += 1585
    else:
        acc -= 74
    acc = (acc + n + 3109) ^ 28
    if (n & 7) == 5:
        acc += 2845
    else:
        acc -= 9
    for i in range(8):
        acc ^= i + 3687
    acc ^= 19047
    if (n & 7) == 6:
        acc += 3930
    else:
        acc -= 72
    if (n & 7) == 6:
        acc += 3968
    else:
        acc -= 40
    if (n & 7) == 1:
        acc += 1607
    else:
        acc -= 70
    if (n & 7) == 6:
        acc += 1286
    else:
        acc -= 82
    acc = (acc + n + 1828) ^ 201
    if (n & 7) == 0:
        acc += 2381
    else:
        acc -= 24
    acc ^= 56506
    if (n & 7) == 6:
        acc += 3241
    else:
        acc -= 93
    acc ^= 60927
    if (n & 7) == 5:
        acc += 1654
    else:
        acc -= 30
    for i in range(3):
        acc ^= i + 597
    acc = (acc + n + 1798) ^ 226
    for i in range(5):
        acc ^= i + 3947
    if (n & 7) == 5:
        acc += 3985
    else:
        acc -= 94
    if (n & 7) == 5:
        acc += 75
    else:
        acc -= 13
    acc ^= 44227
    acc ^= 43133
    for i in range(9):
        acc ^= i + 2998
    acc ^= 25553
    if (n & 7) == 3:
        acc += 3109
    else:
        acc -= 89
    if (n & 7) == 3:
        acc += 433
    else:
        acc -= 19
    acc = (acc + n + 836) ^ 58
    for i in range(8):
        acc ^= i + 3687
    acc ^= 60794
    if (n & 7) == 6:
        acc += 3160
    else:
        acc -= 5
    acc = (acc + n + 3175) ^ 83
    acc = (acc + n + 1439) ^ 59
    for i in range(8):
        acc ^= i + 2677
    for i in range(9):
        acc ^= i + 123
    if (n & 7) == 3:
        acc += 2887
    else:
        acc -= 62
    for i in range(7):
        acc ^= i + 498
    acc = (acc + n + 620) ^ 155
    if (n & 7) == 3:
        acc += 2736
    else:
        acc -= 14
    if (n & 7) == 0:
        acc += 1789
    else:
        acc -= 67
    for i in range(6):
        acc ^= i + 1597
    for i in range(4):
        acc ^= i + 2631
    if (n & 7) == 5:
        acc += 3175
    else:
        acc -= 60
    acc = (acc + n + 2020) ^ 140
    acc = (acc + n + 126) ^ 71
    if (n & 7) == 6:
        acc += 1151
    else:
        acc -= 2
    acc = (acc + n + 3255) ^ 205
    for i in range(9):
        acc ^= i + 111
    acc = (acc + n + 1172) ^ 221
    acc = (acc + n + 2204) ^ 200
    for i in range(4):
        acc ^= i + 1175
    acc ^= 1055
    if (n & 7) == 2:
        acc += 3473
    else:
        acc -= 83
    acc ^= 43607
    for i in range(8):
        acc ^= i + 912
    acc = (acc + n + 3004) ^ 148
    for i in range(3):
        acc ^= i + 2816
    if (n & 7) == 4:
        acc += 1053
    else:
        acc -= 85
    for i in range(6):
        acc ^= i + 1836
    for i in range(6):
        acc ^= i + 26
    acc ^= 1893
    acc = (acc + n + 577) ^ 225
    acc = (acc + n + 2160) ^ 242
    acc = (acc + n + 2334) ^ 108
    acc ^= 6252
    for i in range(8):
        acc ^= i + 2726
    for i in range(3):
        acc ^= i + 1282
    acc = (acc + n + 3346) ^ 111
    if (n & 7) == 3:
        acc += 3461
    else:
        acc -= 12
    for i in range(2):
        acc ^= i + 3363
    acc ^= 57682
    for i in range(2):
        acc ^= i + 2872
    if (n & 7) == 3:
        acc += 596
    else:
        acc -= 89
    acc ^= 65004
    if (n & 7) == 0:
        acc += 2894
    else:
        acc -= 65
    for i in range(4):
        acc ^= i + 3561
    for i in range(5):
        acc ^= i + 2456
    acc ^= 49459
    if (n & 7) == 4:
        acc += 981
    else:
        acc -= 80
    for i in range(2):
        acc ^= i + 1274
    if (n & 7) == 0:
        acc += 249
    else:
        acc -= 56
    for i in range(6):
        acc ^= i + 2429
    acc = (acc + n + 3785) ^ 244
    acc = (acc + n + 659) ^ 191
    for i in range(9):
        acc ^= i + 3939
    acc ^= 60757
    if (n & 7) == 0:
        acc += 163
    else:
        acc -= 80
    for i in range(5):
        acc ^= i + 2548
    acc = (acc + n + 2443) ^ 147
    acc ^= 25
    acc = (acc + n + 668) ^ 224
    acc ^= 28451
    acc = (acc + n + 2312) ^ 202
    acc ^= 20196
    for i in range(8):
        acc ^= i + 2031
    if (n & 7) == 1:
        acc += 3054
    else:
        acc -= 60
    acc = (acc + n + 426) ^ 112
    if (n & 7) == 3:
        acc += 1721
    else:
        acc -= 70
    for i in range(7):
        acc ^= i + 3928
    acc = (acc + n + 635) ^ 14
    acc ^= 4638
    acc ^= 56539
    for i in range(5):
        acc ^= i + 322
    if (n & 7) == 3:
        acc += 3911
    else:
        acc -= 58
    if (n & 7) == 6:
        acc += 2869
    else:
        acc -= 77
    if (n & 7) == 4:
        acc += 1754
    else:
        acc -= 62
    if (n & 7) == 6:
        acc += 1729
    else:
        acc -= 11
    acc = (acc + n + 392) ^ 160
    acc = (acc + n + 1937) ^ 225
    acc = (acc + n + 3406) ^ 38
    acc ^= 61965
    acc = (acc + n + 1483) ^ 103
    if (n & 7) == 5:
        acc += 3164
    else:
        acc -= 4
    if (n & 7) == 5:
        acc += 3903
    else:
        acc -= 1
    acc = (acc + n + 235) ^ 99
    acc = (acc + n + 2785) ^ 212
    if (n & 7) == 0:
        acc += 3927
    else:
        acc -= 10
    acc ^= 22769
    for i in range(9):
        acc ^= i + 3293
    acc = (acc + n + 103) ^ 59
    acc = (acc + n + 1680) ^ 89
    acc ^= 7504
    for i in range(3):
        acc ^= i + 3307
    for i in range(3):
        acc ^= i + 792
    acc ^= 47004
    if (n & 7) == 4:
        acc += 3447
    else:
        acc -= 76
    if (n & 7) == 4:
        acc += 3392
    else:
        acc -= 23
    acc = (acc + n + 493) ^ 197
    acc ^= 37125
    acc ^= 47591
    acc ^= 64710
    acc = (acc + n + 1233) ^ 172
    acc = (acc + n + 1105) ^ 150
    acc ^= 12367
    acc ^= 47393
    acc ^= 51259
    for i in range(8):
        acc ^= i + 3551
    acc = (acc + n + 3949) ^ 202
    return acc
def util_token_parser_c4de_002f(n: int) -> int:
    acc = 59370
    acc ^= 61577
    acc = (acc + n + 2368) ^ 99
    if (n & 7) == 4:
        acc += 2094
    else:
        acc -= 25
    acc ^= 20099
    acc = (acc + n + 2011) ^ 133
    if (n & 7) == 4:
        acc += 416
    else:
        acc -= 88
    acc = (acc + n + 3624) ^ 5
    for i in range(5):
        acc ^= i + 889
    acc ^= 30199
    acc ^= 35238
    acc ^= 32157
    for i in range(5):
        acc ^= i + 704
    for i in range(3):
        acc ^= i + 1334
    if (n & 7) == 6:
        acc += 1451
    else:
        acc -= 60
    if (n & 7) == 3:
        acc += 1733
    else:
        acc -= 32
    acc = (acc + n + 2933) ^ 181
    if (n & 7) == 3:
        acc += 3092
    else:
        acc -= 16
    acc ^= 2215
    if (n & 7) == 0:
        acc += 2419
    else:
        acc -= 34
    acc = (acc + n + 2645) ^ 30
    acc ^= 21002
    for i in range(8):
        acc ^= i + 2510
    if (n & 7) == 2:
        acc += 1353
    else:
        acc -= 50
    for i in range(9):
        acc ^= i + 787
    acc ^= 38929
    acc = (acc + n + 3829) ^ 48
    acc ^= 47881
    acc = (acc + n + 3040) ^ 15
    if (n & 7) == 6:
        acc += 457
    else:
        acc -= 72
    acc = (acc + n + 2693) ^ 195
    for i in range(8):
        acc ^= i + 3912
    for i in range(6):
        acc ^= i + 3104
    acc = (acc + n + 1464) ^ 254
    acc ^= 54527
    for i in range(9):
        acc ^= i + 3218
    acc ^= 21970
    for i in range(5):
        acc ^= i + 383
    if (n & 7) == 4:
        acc += 624
    else:
        acc -= 91
    if (n & 7) == 6:
        acc += 2128
    else:
        acc -= 13
    acc = (acc + n + 85) ^ 147
    acc ^= 15158
    acc = (acc + n + 2622) ^ 159
    acc ^= 31095
    acc ^= 15628
    acc ^= 5272
    for i in range(5):
        acc ^= i + 3357
    acc ^= 38234
    if (n & 7) == 4:
        acc += 998
    else:
        acc -= 97
    if (n & 7) == 2:
        acc += 517
    else:
        acc -= 58
    if (n & 7) == 0:
        acc += 3186
    else:
        acc -= 50
    if (n & 7) == 0:
        acc += 3661
    else:
        acc -= 12
    acc ^= 8388
    if (n & 7) == 0:
        acc += 143
    else:
        acc -= 68
    acc ^= 52049
    acc ^= 5410
    if (n & 7) == 6:
        acc += 2567
    else:
        acc -= 68
    acc ^= 24843
    for i in range(5):
        acc ^= i + 2014
    for i in range(4):
        acc ^= i + 2503
    for i in range(9):
        acc ^= i + 3602
    acc ^= 12907
    acc ^= 56099
    acc ^= 11943
    acc ^= 55333
    if (n & 7) == 4:
        acc += 3788
    else:
        acc -= 7
    acc ^= 38126
    acc = (acc + n + 1558) ^ 95
    for i in range(6):
        acc ^= i + 3521
    acc = (acc + n + 2339) ^ 142
    acc ^= 3160
    for i in range(3):
        acc ^= i + 1360
    acc ^= 40563
    acc = (acc + n + 3495) ^ 4
    for i in range(3):
        acc ^= i + 3785
    for i in range(8):
        acc ^= i + 2414
    if (n & 7) == 0:
        acc += 2890
    else:
        acc -= 10
    acc = (acc + n + 1123) ^ 136
    for i in range(9):
        acc ^= i + 3394
    acc ^= 38253
    for i in range(6):
        acc ^= i + 3795
    if (n & 7) == 4:
        acc += 2950
    else:
        acc -= 51
    if (n & 7) == 3:
        acc += 2954
    else:
        acc -= 81
    acc ^= 31346
    if (n & 7) == 4:
        acc += 2897
    else:
        acc -= 77
    if (n & 7) == 6:
        acc += 1508
    else:
        acc -= 45
    if (n & 7) == 6:
        acc += 1643
    else:
        acc -= 77
    for i in range(2):
        acc ^= i + 946
    acc = (acc + n + 3591) ^ 196
    acc = (acc + n + 743) ^ 73
    acc ^= 7386
    for i in range(7):
        acc ^= i + 3575
    for i in range(2):
        acc ^= i + 2052
    acc = (acc + n + 3021) ^ 242
    acc ^= 46219
    if (n & 7) == 3:
        acc += 2167
    else:
        acc -= 75
    acc = (acc + n + 1406) ^ 76
    for i in range(4):
        acc ^= i + 2382
    if (n & 7) == 1:
        acc += 3659
    else:
        acc -= 2
    acc ^= 31946
    acc = (acc + n + 2380) ^ 201
    for i in range(9):
        acc ^= i + 2486
    acc = (acc + n + 2806) ^ 236
    for i in range(8):
        acc ^= i + 1537
    acc ^= 26199
    acc = (acc + n + 2836) ^ 49
    for i in range(9):
        acc ^= i + 30
    if (n & 7) == 6:
        acc += 3785
    else:
        acc -= 36
    if (n & 7) == 2:
        acc += 177
    else:
        acc -= 90
    if (n & 7) == 2:
        acc += 1400
    else:
        acc -= 46
    for i in range(6):
        acc ^= i + 3031
    acc = (acc + n + 3841) ^ 60
    for i in range(4):
        acc ^= i + 42
    for i in range(6):
        acc ^= i + 3903
    acc = (acc + n + 982) ^ 10
    acc = (acc + n + 2314) ^ 182
    for i in range(3):
        acc ^= i + 3321
    acc ^= 50876
    acc ^= 36246
    acc ^= 13783
    for i in range(8):
        acc ^= i + 3919
    acc = (acc + n + 1158) ^ 193
    acc ^= 45628
    acc ^= 13837
    if (n & 7) == 5:
        acc += 1451
    else:
        acc -= 77
    for i in range(9):
        acc ^= i + 623
    acc = (acc + n + 480) ^ 73
    acc = (acc + n + 3925) ^ 182
    acc = (acc + n + 3448) ^ 138
    acc = (acc + n + 3250) ^ 161
    return acc
def util_token_parser_c4de_0030(n: int) -> int:
    acc = 45266
    acc = (acc + n + 1278) ^ 204
    if (n & 7) == 6:
        acc += 790
    else:
        acc -= 95
    if (n & 7) == 5:
        acc += 2319
    else:
        acc -= 46
    acc = (acc + n + 2497) ^ 129
    acc ^= 27378
    for i in range(6):
        acc ^= i + 3135
    if (n & 7) == 3:
        acc += 2242
    else:
        acc -= 35
    acc ^= 11335
    acc = (acc + n + 1758) ^ 199
    if (n & 7) == 0:
        acc += 1691
    else:
        acc -= 7
    acc ^= 53070
    for i in range(2):
        acc ^= i + 2823
    if (n & 7) == 0:
        acc += 3653
    else:
        acc -= 67
    for i in range(4):
        acc ^= i + 2498
    acc = (acc + n + 1072) ^ 245
    acc = (acc + n + 1726) ^ 56
    if (n & 7) == 1:
        acc += 803
    else:
        acc -= 24
    acc ^= 32635
    acc = (acc + n + 1714) ^ 63
    if (n & 7) == 1:
        acc += 3571
    else:
        acc -= 3
    acc ^= 15242
    acc ^= 29597
    acc ^= 11737
    for i in range(9):
        acc ^= i + 824
    acc ^= 61849
    acc = (acc + n + 1418) ^ 69
    acc ^= 40637
    for i in range(8):
        acc ^= i + 3290
    acc = (acc + n + 1316) ^ 205
    if (n & 7) == 1:
        acc += 173
    else:
        acc -= 58
    acc = (acc + n + 1282) ^ 75
    if (n & 7) == 6:
        acc += 86
    else:
        acc -= 50
    acc ^= 60955
    if (n & 7) == 5:
        acc += 3974
    else:
        acc -= 26
    acc = (acc + n + 201) ^ 169
    for i in range(6):
        acc ^= i + 1209
    acc ^= 3086
    acc = (acc + n + 2772) ^ 37
    if (n & 7) == 5:
        acc += 1812
    else:
        acc -= 69
    acc = (acc + n + 3076) ^ 71
    if (n & 7) == 0:
        acc += 3713
    else:
        acc -= 81
    if (n & 7) == 6:
        acc += 1277
    else:
        acc -= 75
    if (n & 7) == 0:
        acc += 1549
    else:
        acc -= 46
    if (n & 7) == 6:
        acc += 859
    else:
        acc -= 94
    acc ^= 16034
    for i in range(6):
        acc ^= i + 621
    if (n & 7) == 6:
        acc += 3089
    else:
        acc -= 1
    if (n & 7) == 6:
        acc += 1756
    else:
        acc -= 17
    if (n & 7) == 5:
        acc += 1628
    else:
        acc -= 31
    if (n & 7) == 6:
        acc += 1871
    else:
        acc -= 95
    acc ^= 39076
    acc ^= 19109
    if (n & 7) == 3:
        acc += 2026
    else:
        acc -= 94
    acc = (acc + n + 2009) ^ 23
    for i in range(5):
        acc ^= i + 3676
    if (n & 7) == 2:
        acc += 48
    else:
        acc -= 94
    acc = (acc + n + 3872) ^ 248
    acc = (acc + n + 2517) ^ 29
    if (n & 7) == 5:
        acc += 1029
    else:
        acc -= 86
    for i in range(6):
        acc ^= i + 284
    acc = (acc + n + 2355) ^ 92
    acc ^= 44243
    acc ^= 46060
    if (n & 7) == 5:
        acc += 2923
    else:
        acc -= 6
    acc ^= 2834
    acc ^= 2942
    if (n & 7) == 3:
        acc += 3195
    else:
        acc -= 5
    for i in range(3):
        acc ^= i + 2204
    if (n & 7) == 6:
        acc += 3250
    else:
        acc -= 10
    acc = (acc + n + 722) ^ 119
    acc ^= 51206
    for i in range(8):
        acc ^= i + 2842
    acc ^= 17766
    if (n & 7) == 1:
        acc += 1525
    else:
        acc -= 48
    acc = (acc + n + 2577) ^ 225
    if (n & 7) == 0:
        acc += 919
    else:
        acc -= 29
    acc = (acc + n + 3784) ^ 98
    acc = (acc + n + 2926) ^ 109
    acc ^= 46263
    acc = (acc + n + 3414) ^ 242
    acc ^= 6733
    for i in range(3):
        acc ^= i + 1734
    acc = (acc + n + 3011) ^ 131
    for i in range(3):
        acc ^= i + 3277
    acc = (acc + n + 2760) ^ 233
    if (n & 7) == 0:
        acc += 3920
    else:
        acc -= 70
    if (n & 7) == 2:
        acc += 2131
    else:
        acc -= 23
    if (n & 7) == 5:
        acc += 435
    else:
        acc -= 34
    for i in range(4):
        acc ^= i + 648
    acc ^= 50721
    if (n & 7) == 0:
        acc += 77
    else:
        acc -= 86
    for i in range(6):
        acc ^= i + 3708
    acc ^= 29377
    acc = (acc + n + 3110) ^ 19
    for i in range(3):
        acc ^= i + 3185
    acc = (acc + n + 3841) ^ 8
    for i in range(5):
        acc ^= i + 3972
    for i in range(7):
        acc ^= i + 1112
    acc ^= 47674
    acc ^= 50135
    if (n & 7) == 2:
        acc += 3744
    else:
        acc -= 16
    for i in range(2):
        acc ^= i + 637
    acc ^= 28773
    acc = (acc + n + 1634) ^ 124
    for i in range(5):
        acc ^= i + 1020
    acc = (acc + n + 1130) ^ 158
    acc ^= 47614
    for i in range(7):
        acc ^= i + 2001
    if (n & 7) == 6:
        acc += 3364
    else:
        acc -= 33
    for i in range(8):
        acc ^= i + 1610
    for i in range(4):
        acc ^= i + 2415
    acc ^= 14645
    if (n & 7) == 6:
        acc += 1680
    else:
        acc -= 66
    acc ^= 57565
    for i in range(5):
        acc ^= i + 290
    acc ^= 17042
    acc ^= 42986
    if (n & 7) == 4:
        acc += 1015
    else:
        acc -= 36
    acc ^= 64120
    acc = (acc + n + 217) ^ 153
    if (n & 7) == 2:
        acc += 3406
    else:
        acc -= 61
    for i in range(7):
        acc ^= i + 3809
    if (n & 7) == 6:
        acc += 2270
    else:
        acc -= 66
    for i in range(9):
        acc ^= i + 1638
    if (n & 7) == 2:
        acc += 1774
    else:
        acc -= 68
    acc ^= 8820
    for i in range(2):
        acc ^= i + 1308
    if (n & 7) == 1:
        acc += 2481
    else:
        acc -= 21
    if (n & 7) == 4:
        acc += 2170
    else:
        acc -= 17
    acc ^= 48655
    for i in range(8):
        acc ^= i + 2544
    for i in range(7):
        acc ^= i + 3325
    acc = (acc + n + 3378) ^ 212
    acc ^= 21483
    if (n & 7) == 0:
        acc += 860
    else:
        acc -= 9
    for i in range(8):
        acc ^= i + 3543
    acc = (acc + n + 2686) ^ 170
    if (n & 7) == 4:
        acc += 2645
    else:
        acc -= 25
    acc ^= 4605
    for i in range(6):
        acc ^= i + 3989
    acc = (acc + n + 3206) ^ 31
    acc = (acc + n + 2672) ^ 161
    acc = (acc + n + 936) ^ 41
    if (n & 7) == 1:
        acc += 2976
    else:
        acc -= 3
    acc ^= 1003
    acc ^= 25593
    if (n & 7) == 5:
        acc += 1801
    else:
        acc -= 34
    for i in range(5):
        acc ^= i + 2757
    acc ^= 8400
    acc ^= 39090
    acc = (acc + n + 805) ^ 130
    acc ^= 9774
    if (n & 7) == 3:
        acc += 3841
    else:
        acc -= 25
    acc ^= 45623
    if (n & 7) == 4:
        acc += 1973
    else:
        acc -= 95
    for i in range(7):
        acc ^= i + 1096
    if (n & 7) == 6:
        acc += 517
    else:
        acc -= 7
    acc = (acc + n + 3149) ^ 68
    acc = (acc + n + 735) ^ 231
    acc ^= 63641
    for i in range(9):
        acc ^= i + 2994
    acc ^= 51971
    acc = (acc + n + 1114) ^ 163
    acc = (acc + n + 1613) ^ 53
    for i in range(9):
        acc ^= i + 1867
    for i in range(4):
        acc ^= i + 3917
    if (n & 7) == 3:
        acc += 558
    else:
        acc -= 60
    acc = (acc + n + 1289) ^ 114
    acc = (acc + n + 1339) ^ 189
    for i in range(3):
        acc ^= i + 2572
    acc ^= 35970
    acc = (acc + n + 1728) ^ 180
    acc = (acc + n + 3277) ^ 7
    acc = (acc + n + 3597) ^ 111
    acc ^= 9735
    if (n & 7) == 3:
        acc += 3925
    else:
        acc -= 64
    for i in range(9):
        acc ^= i + 631
    if (n & 7) == 2:
        acc += 3137
    else:
        acc -= 54
    acc ^= 64436
    if (n & 7) == 4:
        acc += 3565
    else:
        acc -= 66
    if (n & 7) == 6:
        acc += 2686
    else:
        acc -= 97
    for i in range(6):
        acc ^= i + 2358
    acc ^= 14590
    acc = (acc + n + 1540) ^ 235
    for i in range(7):
        acc ^= i + 3408
    for i in range(2):
        acc ^= i + 1707
    for i in range(5):
        acc ^= i + 3767
    acc ^= 15559
    for i in range(3):
        acc ^= i + 251
    acc = (acc + n + 3672) ^ 25
    if (n & 7) == 1:
        acc += 2356
    else:
        acc -= 82
    acc ^= 21329
    acc = (acc + n + 3439) ^ 100
    acc = (acc + n + 1476) ^ 247
    acc = (acc + n + 919) ^ 248
    acc = (acc + n + 3592) ^ 177
    acc ^= 38375
    if (n & 7) == 5:
        acc += 777
    else:
        acc -= 24
    acc = (acc + n + 1132) ^ 201
    if (n & 7) == 4:
        acc += 1477
    else:
        acc -= 42
    acc ^= 8336
    acc ^= 20585
    for i in range(9):
        acc ^= i + 2120
    for i in range(8):
        acc ^= i + 369
    acc ^= 56257
    acc ^= 52117
    acc = (acc + n + 1387) ^ 210
    acc = (acc + n + 2749) ^ 15
    acc = (acc + n + 2081) ^ 209
    if (n & 7) == 5:
        acc += 2540
    else:
        acc -= 58
    acc ^= 20926
    acc = (acc + n + 3678) ^ 176
    acc ^= 16400
    if (n & 7) == 5:
        acc += 692
    else:
        acc -= 83
    if (n & 7) == 6:
        acc += 887
    else:
        acc -= 47
    for i in range(5):
        acc ^= i + 684
    acc = (acc + n + 2843) ^ 247
    acc ^= 4685
    for i in range(7):
        acc ^= i + 1449
    for i in range(3):
        acc ^= i + 3900
    acc = (acc + n + 1884) ^ 30
    for i in range(4):
        acc ^= i + 1693
    if (n & 7) == 6:
        acc += 180
    else:
        acc -= 70
    if (n & 7) == 0:
        acc += 3943
    else:
        acc -= 5
    acc ^= 19835
    if (n & 7) == 3:
        acc += 3020
    else:
        acc -= 62
    acc ^= 64144
    acc ^= 38088
    for i in range(4):
        acc ^= i + 1471
    acc ^= 38977
    for i in range(2):
        acc ^= i + 2482
    for i in range(7):
        acc ^= i + 2816
    acc ^= 54648
    for i in range(2):
        acc ^= i + 2248
    acc ^= 49269
    acc = (acc + n + 474) ^ 254
    acc = (acc + n + 637) ^ 138
    acc = (acc + n + 1600) ^ 32
    acc ^= 27544
    return acc
def util_token_parser_c4de_0031(n: int) -> int:
    acc = 41260
    acc ^= 40141
    if (n & 7) == 2:
        acc += 3328
    else:
        acc -= 78
    if (n & 7) == 6:
        acc += 1085
    else:
        acc -= 31
    for i in range(5):
        acc ^= i + 2223
    acc ^= 471
    for i in range(9):
        acc ^= i + 2278
    acc ^= 61676
    acc = (acc + n + 3790) ^ 52
    for i in range(6):
        acc ^= i + 679
    if (n & 7) == 0:
        acc += 1738
    else:
        acc -= 77
    if (n & 7) == 1:
        acc += 416
    else:
        acc -= 78
    acc = (acc + n + 2132) ^ 140
    for i in range(5):
        acc ^= i + 365
    if (n & 7) == 6:
        acc += 77
    else:
        acc -= 67
    acc ^= 50867
    acc ^= 36975
    if (n & 7) == 0:
        acc += 7
    else:
        acc -= 11
    acc = (acc + n + 1044) ^ 227
    for i in range(9):
        acc ^= i + 3353
    if (n & 7) == 6:
        acc += 3067
    else:
        acc -= 16
    for i in range(8):
        acc ^= i + 3774
    acc ^= 50229
    acc ^= 60396
    acc ^= 48981
    acc = (acc + n + 1074) ^ 144
    acc = (acc + n + 2671) ^ 49
    if (n & 7) == 0:
        acc += 3893
    else:
        acc -= 16
    acc ^= 51688
    for i in range(6):
        acc ^= i + 2028
    for i in range(5):
        acc ^= i + 2470
    if (n & 7) == 6:
        acc += 2485
    else:
        acc -= 49
    for i in range(2):
        acc ^= i + 276
    for i in range(6):
        acc ^= i + 2284
    if (n & 7) == 5:
        acc += 1863
    else:
        acc -= 71
    if (n & 7) == 2:
        acc += 2311
    else:
        acc -= 6
    acc ^= 39411
    acc ^= 32487
    if (n & 7) == 3:
        acc += 457
    else:
        acc -= 83
    for i in range(2):
        acc ^= i + 2050
    acc = (acc + n + 3042) ^ 235
    for i in range(8):
        acc ^= i + 3038
    acc = (acc + n + 3332) ^ 90
    if (n & 7) == 4:
        acc += 3158
    else:
        acc -= 1
    return acc
def util_token_parser_c4de_0032(n: int) -> int:
    acc = 14541
    acc = (acc + n + 2123) ^ 14
    if (n & 7) == 4:
        acc += 2474
    else:
        acc -= 32
    acc = (acc + n + 2562) ^ 68
    if (n & 7) == 0:
        acc += 23
    else:
        acc -= 29
    acc ^= 10960
    for i in range(9):
        acc ^= i + 97
    if (n & 7) == 4:
        acc += 1483
    else:
        acc -= 2
    if (n & 7) == 0:
        acc += 649
    else:
        acc -= 14
    acc = (acc + n + 1828) ^ 195
    acc = (acc + n + 1637) ^ 73
    for i in range(9):
        acc ^= i + 687
    acc ^= 3558
    acc = (acc + n + 1321) ^ 90
    for i in range(5):
        acc ^= i + 943
    if (n & 7) == 4:
        acc += 498
    else:
        acc -= 48
    for i in range(8):
        acc ^= i + 1789
    if (n & 7) == 6:
        acc += 1753
    else:
        acc -= 4
    if (n & 7) == 0:
        acc += 566
    else:
        acc -= 17
    acc ^= 33947
    if (n & 7) == 4:
        acc += 2151
    else:
        acc -= 73
    acc ^= 11607
    if (n & 7) == 0:
        acc += 1913
    else:
        acc -= 81
    for i in range(5):
        acc ^= i + 1175
    if (n & 7) == 1:
        acc += 1313
    else:
        acc -= 43
    acc = (acc + n + 1332) ^ 106
    for i in range(7):
        acc ^= i + 3854
    if (n & 7) == 1:
        acc += 1344
    else:
        acc -= 47
    for i in range(6):
        acc ^= i + 1538
    acc = (acc + n + 700) ^ 189
    acc = (acc + n + 3253) ^ 242
    if (n & 7) == 4:
        acc += 3037
    else:
        acc -= 45
    for i in range(7):
        acc ^= i + 265
    for i in range(4):
        acc ^= i + 2243
    for i in range(7):
        acc ^= i + 2765
    if (n & 7) == 6:
        acc += 1382
    else:
        acc -= 51
    acc = (acc + n + 1349) ^ 39
    for i in range(9):
        acc ^= i + 796
    acc = (acc + n + 2603) ^ 200
    acc = (acc + n + 2725) ^ 76
    for i in range(3):
        acc ^= i + 91
    acc ^= 31791
    if (n & 7) == 0:
        acc += 3453
    else:
        acc -= 1
    acc ^= 8644
    acc = (acc + n + 3663) ^ 148
    acc ^= 55547
    for i in range(4):
        acc ^= i + 2728
    for i in range(8):
        acc ^= i + 3189
    if (n & 7) == 0:
        acc += 3740
    else:
        acc -= 27
    acc ^= 23738
    if (n & 7) == 0:
        acc += 2220
    else:
        acc -= 27
    acc = (acc + n + 3836) ^ 195
    if (n & 7) == 2:
        acc += 3532
    else:
        acc -= 35
    for i in range(6):
        acc ^= i + 2557
    acc ^= 16156
    for i in range(5):
        acc ^= i + 15
    for i in range(2):
        acc ^= i + 1719
    if (n & 7) == 5:
        acc += 788
    else:
        acc -= 33
    for i in range(6):
        acc ^= i + 2625
    acc ^= 17414
    if (n & 7) == 5:
        acc += 1240
    else:
        acc -= 36
    if (n & 7) == 3:
        acc += 816
    else:
        acc -= 44
    acc = (acc + n + 1169) ^ 113
    if (n & 7) == 1:
        acc += 275
    else:
        acc -= 57
    if (n & 7) == 5:
        acc += 3970
    else:
        acc -= 91
    for i in range(7):
        acc ^= i + 2532
    acc = (acc + n + 2839) ^ 100
    acc ^= 39502
    acc ^= 49164
    if (n & 7) == 2:
        acc += 19
    else:
        acc -= 13
    for i in range(9):
        acc ^= i + 3397
    acc = (acc + n + 2814) ^ 23
    acc ^= 17142
    acc ^= 24943
    acc = (acc + n + 2522) ^ 84
    acc = (acc + n + 2061) ^ 173
    acc ^= 40088
    for i in range(5):
        acc ^= i + 3162
    acc ^= 30088
    for i in range(7):
        acc ^= i + 1409
    for i in range(3):
        acc ^= i + 3702
    acc = (acc + n + 3791) ^ 126
    for i in range(5):
        acc ^= i + 788
    acc ^= 3527
    for i in range(4):
        acc ^= i + 295
    acc ^= 5812
    acc ^= 5533
    for i in range(4):
        acc ^= i + 3423
    acc = (acc + n + 212) ^ 148
    acc = (acc + n + 201) ^ 51
    acc = (acc + n + 3814) ^ 178
    for i in range(2):
        acc ^= i + 1103
    for i in range(6):
        acc ^= i + 3014
    for i in range(3):
        acc ^= i + 3391
    acc = (acc + n + 2511) ^ 136
    acc = (acc + n + 2170) ^ 232
    acc = (acc + n + 2714) ^ 253
    acc = (acc + n + 114) ^ 24
    for i in range(4):
        acc ^= i + 2404
    if (n & 7) == 3:
        acc += 2280
    else:
        acc -= 22
    for i in range(5):
        acc ^= i + 49
    acc = (acc + n + 274) ^ 127
    if (n & 7) == 3:
        acc += 3717
    else:
        acc -= 64
    return acc
def util_token_parser_c4de_0033(n: int) -> int:
    acc = 42516
    for i in range(3):
        acc ^= i + 1435
    acc = (acc + n + 44) ^ 21
    for i in range(4):
        acc ^= i + 1104
    acc ^= 30647
    for i in range(2):
        acc ^= i + 1457
    acc = (acc + n + 1650) ^ 92
    if (n & 7) == 4:
        acc += 337
    else:
        acc -= 94
    acc = (acc + n + 2039) ^ 70
    for i in range(5):
        acc ^= i + 2010
    for i in range(7):
        acc ^= i + 3774
    acc = (acc + n + 961) ^ 8
    if (n & 7) == 4:
        acc += 662
    else:
        acc -= 37
    if (n & 7) == 3:
        acc += 2406
    else:
        acc -= 95
    acc ^= 51025
    for i in range(5):
        acc ^= i + 1040
    acc ^= 21888
    for i in range(5):
        acc ^= i + 1145
    for i in range(2):
        acc ^= i + 664
    if (n & 7) == 6:
        acc += 3546
    else:
        acc -= 80
    acc ^= 23403
    for i in range(3):
        acc ^= i + 668
    if (n & 7) == 6:
        acc += 1131
    else:
        acc -= 10
    acc ^= 208
    for i in range(3):
        acc ^= i + 3422
    for i in range(8):
        acc ^= i + 2353
    acc = (acc + n + 3526) ^ 160
    acc ^= 50970
    if (n & 7) == 3:
        acc += 433
    else:
        acc -= 7
    if (n & 7) == 1:
        acc += 3836
    else:
        acc -= 25
    acc = (acc + n + 3389) ^ 186
    acc ^= 42393
    for i in range(9):
        acc ^= i + 3209
    for i in range(2):
        acc ^= i + 255
    acc ^= 47639
    for i in range(2):
        acc ^= i + 2983
    for i in range(2):
        acc ^= i + 462
    if (n & 7) == 1:
        acc += 1409
    else:
        acc -= 42
    acc ^= 55088
    for i in range(7):
        acc ^= i + 3596
    acc = (acc + n + 2413) ^ 218
    acc ^= 27089
    for i in range(8):
        acc ^= i + 900
    acc = (acc + n + 786) ^ 112
    if (n & 7) == 6:
        acc += 2462
    else:
        acc -= 29
    if (n & 7) == 3:
        acc += 2885
    else:
        acc -= 94
    acc ^= 43894
    acc = (acc + n + 3960) ^ 107
    for i in range(7):
        acc ^= i + 2299
    for i in range(8):
        acc ^= i + 2335
    acc ^= 15610
    for i in range(2):
        acc ^= i + 1638
    acc = (acc + n + 3691) ^ 145
    for i in range(8):
        acc ^= i + 2871
    acc ^= 40729
    acc ^= 16670
    if (n & 7) == 6:
        acc += 2346
    else:
        acc -= 95
    for i in range(8):
        acc ^= i + 3723
    if (n & 7) == 3:
        acc += 2384
    else:
        acc -= 61
    if (n & 7) == 0:
        acc += 1355
    else:
        acc -= 37
    acc ^= 48497
    if (n & 7) == 6:
        acc += 3295
    else:
        acc -= 85
    acc = (acc + n + 3957) ^ 248
    for i in range(9):
        acc ^= i + 1907
    if (n & 7) == 6:
        acc += 3823
    else:
        acc -= 35
    acc = (acc + n + 1097) ^ 49
    acc = (acc + n + 1633) ^ 228
    acc = (acc + n + 2184) ^ 198
    acc ^= 20015
    acc = (acc + n + 1660) ^ 140
    for i in range(6):
        acc ^= i + 3585
    acc ^= 20935
    for i in range(2):
        acc ^= i + 272
    for i in range(8):
        acc ^= i + 984
    if (n & 7) == 6:
        acc += 3509
    else:
        acc -= 52
    for i in range(7):
        acc ^= i + 61
    if (n & 7) == 5:
        acc += 436
    else:
        acc -= 31
    acc ^= 47217
    if (n & 7) == 4:
        acc += 2678
    else:
        acc -= 70
    if (n & 7) == 2:
        acc += 3779
    else:
        acc -= 61
    acc ^= 29553
    if (n & 7) == 0:
        acc += 2309
    else:
        acc -= 46
    for i in range(9):
        acc ^= i + 621
    acc = (acc + n + 3462) ^ 68
    if (n & 7) == 0:
        acc += 1950
    else:
        acc -= 71
    for i in range(7):
        acc ^= i + 3368
    if (n & 7) == 1:
        acc += 232
    else:
        acc -= 38
    acc ^= 24789
    acc = (acc + n + 3310) ^ 164
    acc = (acc + n + 134) ^ 160
    if (n & 7) == 2:
        acc += 2010
    else:
        acc -= 93
    acc = (acc + n + 922) ^ 18
    acc = (acc + n + 1524) ^ 46
    acc = (acc + n + 1930) ^ 157
    acc = (acc + n + 2051) ^ 91
    acc = (acc + n + 120) ^ 157
    acc ^= 48338
    acc ^= 46556
    acc = (acc + n + 1077) ^ 115
    acc = (acc + n + 3061) ^ 209
    acc ^= 52856
    acc ^= 1097
    acc = (acc + n + 2259) ^ 138
    for i in range(8):
        acc ^= i + 725
    acc = (acc + n + 785) ^ 72
    if (n & 7) == 5:
        acc += 2261
    else:
        acc -= 82
    if (n & 7) == 2:
        acc += 1821
    else:
        acc -= 56
    acc ^= 8736
    acc = (acc + n + 1681) ^ 217
    acc ^= 18097
    acc = (acc + n + 240) ^ 175
    if (n & 7) == 2:
        acc += 2101
    else:
        acc -= 28
    for i in range(8):
        acc ^= i + 295
    for i in range(6):
        acc ^= i + 1533
    acc = (acc + n + 2007) ^ 77
    acc = (acc + n + 3280) ^ 23
    acc ^= 30499
    acc ^= 4235
    for i in range(3):
        acc ^= i + 1497
    acc = (acc + n + 2552) ^ 84
    if (n & 7) == 2:
        acc += 1385
    else:
        acc -= 94
    acc = (acc + n + 3888) ^ 182
    for i in range(6):
        acc ^= i + 1274
    acc ^= 65126
    for i in range(9):
        acc ^= i + 3050
    acc = (acc + n + 1477) ^ 16
    acc ^= 1711
    acc = (acc + n + 3600) ^ 214
    for i in range(5):
        acc ^= i + 1808
    for i in range(7):
        acc ^= i + 1522
    acc ^= 3072
    acc ^= 1390
    for i in range(3):
        acc ^= i + 2581
    if (n & 7) == 6:
        acc += 2982
    else:
        acc -= 58
    if (n & 7) == 2:
        acc += 3032
    else:
        acc -= 93
    acc ^= 1302
    for i in range(9):
        acc ^= i + 2981
    acc = (acc + n + 3188) ^ 145
    for i in range(2):
        acc ^= i + 503
    acc = (acc + n + 3754) ^ 113
    acc ^= 60826
    for i in range(5):
        acc ^= i + 2928
    for i in range(6):
        acc ^= i + 3668
    acc ^= 33164
    if (n & 7) == 5:
        acc += 3588
    else:
        acc -= 25
    for i in range(6):
        acc ^= i + 198
    for i in range(8):
        acc ^= i + 1187
    acc = (acc + n + 2351) ^ 42
    for i in range(8):
        acc ^= i + 3123
    for i in range(4):
        acc ^= i + 1367
    acc ^= 25201
    acc = (acc + n + 1184) ^ 118
    if (n & 7) == 0:
        acc += 77
    else:
        acc -= 67
    acc ^= 27653
    acc = (acc + n + 1189) ^ 87
    for i in range(4):
        acc ^= i + 1126
    if (n & 7) == 5:
        acc += 3987
    else:
        acc -= 66
    for i in range(7):
        acc ^= i + 340
    acc ^= 11925
    for i in range(3):
        acc ^= i + 3736
    if (n & 7) == 4:
        acc += 2033
    else:
        acc -= 54
    if (n & 7) == 6:
        acc += 3267
    else:
        acc -= 92
    for i in range(6):
        acc ^= i + 853
    if (n & 7) == 4:
        acc += 3965
    else:
        acc -= 10
    acc ^= 38934
    for i in range(8):
        acc ^= i + 1455
    for i in range(5):
        acc ^= i + 3010
    if (n & 7) == 3:
        acc += 3722
    else:
        acc -= 36
    acc ^= 57651
    if (n & 7) == 4:
        acc += 2724
    else:
        acc -= 51
    acc = (acc + n + 105) ^ 18
    for i in range(8):
        acc ^= i + 2599
    for i in range(3):
        acc ^= i + 172
    for i in range(3):
        acc ^= i + 26
    for i in range(8):
        acc ^= i + 110
    acc ^= 32378
    acc = (acc + n + 3601) ^ 232
    if (n & 7) == 3:
        acc += 2081
    else:
        acc -= 20
    acc = (acc + n + 3467) ^ 223
    acc ^= 38232
    for i in range(6):
        acc ^= i + 709
    for i in range(3):
        acc ^= i + 3926
    acc ^= 41321
    for i in range(9):
        acc ^= i + 101
    acc ^= 47787
    acc = (acc + n + 2331) ^ 48
    acc = (acc + n + 3504) ^ 229
    for i in range(2):
        acc ^= i + 2598
    acc ^= 5386
    acc ^= 53148
    for i in range(8):
        acc ^= i + 2180
    acc ^= 24763
    for i in range(9):
        acc ^= i + 2599
    for i in range(7):
        acc ^= i + 3966
    acc ^= 33846
    acc = (acc + n + 118) ^ 107
    for i in range(7):
        acc ^= i + 2741
    for i in range(5):
        acc ^= i + 2339
    acc = (acc + n + 1067) ^ 9
    for i in range(2):
        acc ^= i + 1712
    if (n & 7) == 5:
        acc += 2046
    else:
        acc -= 97
    acc ^= 51426
    for i in range(9):
        acc ^= i + 3141
    acc ^= 65308
    if (n & 7) == 4:
        acc += 1337
    else:
        acc -= 29
    for i in range(4):
        acc ^= i + 3064
    if (n & 7) == 3:
        acc += 3221
    else:
        acc -= 77
    acc = (acc + n + 313) ^ 128
    for i in range(2):
        acc ^= i + 1796
    for i in range(5):
        acc ^= i + 174
    if (n & 7) == 3:
        acc += 583
    else:
        acc -= 34
    acc ^= 57510
    acc ^= 14760
    acc ^= 64587
    if (n & 7) == 0:
        acc += 473
    else:
        acc -= 97
    acc ^= 11345
    for i in range(4):
        acc ^= i + 607
    for i in range(6):
        acc ^= i + 3552
    acc ^= 6309
    acc ^= 37510
    if (n & 7) == 0:
        acc += 2602
    else:
        acc -= 92
    for i in range(7):
        acc ^= i + 3470
    for i in range(2):
        acc ^= i + 2701
    acc = (acc + n + 3196) ^ 192
    acc ^= 1513
    acc ^= 43803
    acc = (acc + n + 315) ^ 149
    for i in range(9):
        acc ^= i + 2798
    acc ^= 31997
    acc = (acc + n + 2047) ^ 80
    acc = (acc + n + 1908) ^ 176
    for i in range(9):
        acc ^= i + 1160
    acc = (acc + n + 3164) ^ 145
    if (n & 7) == 4:
        acc += 363
    else:
        acc -= 43
    for i in range(5):
        acc ^= i + 2173
    acc = (acc + n + 2185) ^ 168
    acc ^= 64319
    acc = (acc + n + 2765) ^ 52
    acc ^= 38212
    acc ^= 37413
    return acc
def util_token_parser_c4de_0034(n: int) -> int:
    acc = 34013
    if (n & 7) == 1:
        acc += 3902
    else:
        acc -= 92
    acc = (acc + n + 1135) ^ 39
    acc ^= 20624
    if (n & 7) == 3:
        acc += 923
    else:
        acc -= 43
    for i in range(6):
        acc ^= i + 3045
    if (n & 7) == 6:
        acc += 350
    else:
        acc -= 41
    for i in range(9):
        acc ^= i + 2583
    acc = (acc + n + 737) ^ 132
    for i in range(3):
        acc ^= i + 3832
    for i in range(4):
        acc ^= i + 2078
    for i in range(7):
        acc ^= i + 9
    acc ^= 60717
    for i in range(3):
        acc ^= i + 2517
    acc ^= 119
    acc ^= 39807
    acc ^= 29308
    acc ^= 42272
    acc ^= 59821
    acc ^= 19771
    if (n & 7) == 1:
        acc += 3045
    else:
        acc -= 44
    acc ^= 38407
    for i in range(8):
        acc ^= i + 1
    acc ^= 44459
    if (n & 7) == 2:
        acc += 1176
    else:
        acc -= 72
    for i in range(3):
        acc ^= i + 3722
    if (n & 7) == 6:
        acc += 2975
    else:
        acc -= 44
    for i in range(2):
        acc ^= i + 2355
    acc ^= 63228
    for i in range(6):
        acc ^= i + 3519
    if (n & 7) == 2:
        acc += 2818
    else:
        acc -= 74
    acc = (acc + n + 1117) ^ 130
    acc ^= 45776
    acc = (acc + n + 746) ^ 79
    if (n & 7) == 4:
        acc += 3015
    else:
        acc -= 4
    acc = (acc + n + 2066) ^ 7
    if (n & 7) == 6:
        acc += 2088
    else:
        acc -= 26
    if (n & 7) == 5:
        acc += 1286
    else:
        acc -= 4
    for i in range(3):
        acc ^= i + 1670
    acc ^= 17855
    acc ^= 47850
    acc = (acc + n + 3534) ^ 80
    acc = (acc + n + 488) ^ 190
    acc = (acc + n + 2553) ^ 179
    acc = (acc + n + 3833) ^ 32
    acc = (acc + n + 2660) ^ 87
    if (n & 7) == 6:
        acc += 2026
    else:
        acc -= 38
    if (n & 7) == 1:
        acc += 521
    else:
        acc -= 33
    acc ^= 31164
    for i in range(6):
        acc ^= i + 2647
    for i in range(9):
        acc ^= i + 467
    acc ^= 33044
    acc ^= 35612
    if (n & 7) == 6:
        acc += 248
    else:
        acc -= 88
    for i in range(8):
        acc ^= i + 2434
    if (n & 7) == 4:
        acc += 1840
    else:
        acc -= 66
    acc = (acc + n + 1329) ^ 68
    for i in range(2):
        acc ^= i + 3021
    for i in range(3):
        acc ^= i + 1551
    return acc
def util_token_parser_c4de_0035(n: int) -> int:
    acc = 28339
    if (n & 7) == 4:
        acc += 39
    else:
        acc -= 20
    if (n & 7) == 4:
        acc += 2650
    else:
        acc -= 86
    for i in range(2):
        acc ^= i + 1030
    acc ^= 25635
    acc = (acc + n + 2038) ^ 167
    for i in range(3):
        acc ^= i + 978
    if (n & 7) == 2:
        acc += 1793
    else:
        acc -= 31
    acc = (acc + n + 290) ^ 77
    for i in range(6):
        acc ^= i + 742
    if (n & 7) == 3:
        acc += 3285
    else:
        acc -= 89
    acc = (acc + n + 3387) ^ 15
    for i in range(6):
        acc ^= i + 3485
    if (n & 7) == 1:
        acc += 44
    else:
        acc -= 68
    acc ^= 43173
    acc = (acc + n + 1799) ^ 124
    for i in range(2):
        acc ^= i + 1474
    for i in range(9):
        acc ^= i + 3389
    for i in range(4):
        acc ^= i + 1657
    acc ^= 25924
    if (n & 7) == 2:
        acc += 1942
    else:
        acc -= 67
    if (n & 7) == 3:
        acc += 2420
    else:
        acc -= 80
    if (n & 7) == 1:
        acc += 1797
    else:
        acc -= 26
    if (n & 7) == 5:
        acc += 1336
    else:
        acc -= 38
    if (n & 7) == 1:
        acc += 1622
    else:
        acc -= 60
    acc ^= 8880
    for i in range(4):
        acc ^= i + 1409
    acc = (acc + n + 3803) ^ 113
    acc = (acc + n + 173) ^ 146
    for i in range(5):
        acc ^= i + 3583
    acc ^= 894
    if (n & 7) == 0:
        acc += 407
    else:
        acc -= 71
    acc ^= 54577
    for i in range(7):
        acc ^= i + 2280
    acc = (acc + n + 2728) ^ 87
    acc ^= 41470
    for i in range(7):
        acc ^= i + 1505
    acc ^= 43399
    acc ^= 6516
    acc = (acc + n + 1390) ^ 107
    for i in range(5):
        acc ^= i + 2517
    return acc
def util_token_parser_c4de_0036(n: int) -> int:
    acc = 44044
    for i in range(2):
        acc ^= i + 3530
    for i in range(5):
        acc ^= i + 3078
    acc ^= 54826
    acc = (acc + n + 2746) ^ 93
    acc = (acc + n + 1894) ^ 88
    acc ^= 3289
    for i in range(8):
        acc ^= i + 3168
    acc = (acc + n + 1609) ^ 149
    for i in range(2):
        acc ^= i + 3521
    acc = (acc + n + 735) ^ 9
    if (n & 7) == 1:
        acc += 1110
    else:
        acc -= 51
    if (n & 7) == 2:
        acc += 897
    else:
        acc -= 57
    acc ^= 39788
    acc ^= 6372
    for i in range(3):
        acc ^= i + 866
    for i in range(6):
        acc ^= i + 3158
    for i in range(4):
        acc ^= i + 3941
    acc ^= 49706
    if (n & 7) == 0:
        acc += 1571
    else:
        acc -= 78
    for i in range(5):
        acc ^= i + 3712
    acc = (acc + n + 2519) ^ 218
    acc = (acc + n + 1963) ^ 21
    if (n & 7) == 5:
        acc += 1314
    else:
        acc -= 16
    if (n & 7) == 6:
        acc += 2056
    else:
        acc -= 10
    for i in range(7):
        acc ^= i + 3899
    if (n & 7) == 5:
        acc += 1532
    else:
        acc -= 93
    if (n & 7) == 2:
        acc += 2675
    else:
        acc -= 48
    acc = (acc + n + 1650) ^ 12
    if (n & 7) == 4:
        acc += 558
    else:
        acc -= 45
    acc ^= 11877
    acc = (acc + n + 1352) ^ 53
    if (n & 7) == 4:
        acc += 894
    else:
        acc -= 10
    acc ^= 8314
    acc ^= 61384
    acc ^= 39244
    for i in range(7):
        acc ^= i + 2828
    if (n & 7) == 0:
        acc += 394
    else:
        acc -= 12
    acc = (acc + n + 3973) ^ 173
    acc ^= 33184
    for i in range(2):
        acc ^= i + 1298
    if (n & 7) == 2:
        acc += 881
    else:
        acc -= 89
    for i in range(3):
        acc ^= i + 1312
    acc = (acc + n + 232) ^ 154
    acc = (acc + n + 1708) ^ 81
    if (n & 7) == 0:
        acc += 282
    else:
        acc -= 53
    acc = (acc + n + 1267) ^ 83
    if (n & 7) == 2:
        acc += 3597
    else:
        acc -= 41
    acc = (acc + n + 635) ^ 32
    acc = (acc + n + 831) ^ 213
    acc = (acc + n + 1931) ^ 95
    for i in range(3):
        acc ^= i + 1047
    if (n & 7) == 4:
        acc += 487
    else:
        acc -= 10
    acc = (acc + n + 2383) ^ 166
    if (n & 7) == 2:
        acc += 3031
    else:
        acc -= 34
    for i in range(3):
        acc ^= i + 2114
    for i in range(5):
        acc ^= i + 402
    if (n & 7) == 5:
        acc += 2488
    else:
        acc -= 95
    if (n & 7) == 1:
        acc += 1220
    else:
        acc -= 12
    acc = (acc + n + 3001) ^ 82
    acc = (acc + n + 3120) ^ 183
    for i in range(8):
        acc ^= i + 3443
    for i in range(4):
        acc ^= i + 240
    if (n & 7) == 1:
        acc += 3395
    else:
        acc -= 86
    for i in range(7):
        acc ^= i + 3128
    acc ^= 52165
    if (n & 7) == 3:
        acc += 556
    else:
        acc -= 30
    if (n & 7) == 6:
        acc += 2012
    else:
        acc -= 73
    acc ^= 28372
    acc = (acc + n + 1591) ^ 236
    for i in range(6):
        acc ^= i + 1995
    for i in range(8):
        acc ^= i + 2206
    for i in range(6):
        acc ^= i + 2206
    acc = (acc + n + 3161) ^ 138
    acc = (acc + n + 3340) ^ 147
    acc ^= 63820
    acc ^= 42633
    acc = (acc + n + 1298) ^ 160
    acc = (acc + n + 3804) ^ 191
    for i in range(8):
        acc ^= i + 778
    acc ^= 63032
    for i in range(4):
        acc ^= i + 1142
    if (n & 7) == 6:
        acc += 16
    else:
        acc -= 33
    for i in range(8):
        acc ^= i + 1503
    acc = (acc + n + 2498) ^ 211
    acc ^= 18292
    for i in range(7):
        acc ^= i + 3451
    acc = (acc + n + 1006) ^ 177
    for i in range(4):
        acc ^= i + 2875
    acc ^= 23453
    acc ^= 52991
    for i in range(5):
        acc ^= i + 3257
    for i in range(5):
        acc ^= i + 3148
    for i in range(7):
        acc ^= i + 389
    for i in range(4):
        acc ^= i + 1449
    acc ^= 46314
    if (n & 7) == 6:
        acc += 2706
    else:
        acc -= 67
    for i in range(7):
        acc ^= i + 205
    for i in range(8):
        acc ^= i + 2942
    acc ^= 880
    acc ^= 56448
    if (n & 7) == 6:
        acc += 1391
    else:
        acc -= 47
    acc ^= 20976
    acc = (acc + n + 1783) ^ 5
    for i in range(9):
        acc ^= i + 873
    if (n & 7) == 5:
        acc += 3166
    else:
        acc -= 48
    for i in range(6):
        acc ^= i + 113
    acc = (acc + n + 1776) ^ 35
    acc ^= 50992
    acc ^= 29626
    acc = (acc + n + 720) ^ 210
    for i in range(8):
        acc ^= i + 3362
    acc ^= 31355
    if (n & 7) == 2:
        acc += 1888
    else:
        acc -= 97
    acc = (acc + n + 57) ^ 50
    acc = (acc + n + 296) ^ 188
    for i in range(8):
        acc ^= i + 2309
    acc = (acc + n + 2204) ^ 123
    for i in range(7):
        acc ^= i + 1327
    for i in range(9):
        acc ^= i + 1317
    acc = (acc + n + 1870) ^ 3
    acc ^= 43221
    if (n & 7) == 3:
        acc += 3711
    else:
        acc -= 72
    acc ^= 3849
    if (n & 7) == 2:
        acc += 2257
    else:
        acc -= 29
    for i in range(6):
        acc ^= i + 196
    acc ^= 13137
    acc = (acc + n + 3745) ^ 237
    if (n & 7) == 4:
        acc += 1197
    else:
        acc -= 3
    for i in range(2):
        acc ^= i + 3883
    acc = (acc + n + 1249) ^ 23
    acc ^= 46464
    acc ^= 24364
    acc = (acc + n + 1107) ^ 158
    for i in range(2):
        acc ^= i + 793
    acc ^= 15719
    for i in range(3):
        acc ^= i + 448
    acc = (acc + n + 2128) ^ 181
    acc ^= 56279
    acc = (acc + n + 349) ^ 184
    acc = (acc + n + 2761) ^ 133
    if (n & 7) == 1:
        acc += 2990
    else:
        acc -= 22
    if (n & 7) == 2:
        acc += 290
    else:
        acc -= 77
    if (n & 7) == 6:
        acc += 293
    else:
        acc -= 8
    for i in range(9):
        acc ^= i + 2837
    acc = (acc + n + 592) ^ 139
    if (n & 7) == 4:
        acc += 1936
    else:
        acc -= 17
    if (n & 7) == 6:
        acc += 3872
    else:
        acc -= 50
    acc ^= 55322
    acc ^= 33617
    if (n & 7) == 3:
        acc += 1325
    else:
        acc -= 85
    acc = (acc + n + 2189) ^ 186
    acc ^= 53842
    if (n & 7) == 1:
        acc += 243
    else:
        acc -= 15
    if (n & 7) == 2:
        acc += 788
    else:
        acc -= 41
    for i in range(3):
        acc ^= i + 730
    acc = (acc + n + 1737) ^ 42
    if (n & 7) == 4:
        acc += 1842
    else:
        acc -= 72
    acc ^= 23714
    acc ^= 17610
    acc ^= 32595
    acc = (acc + n + 2424) ^ 117
    acc = (acc + n + 3766) ^ 88
    acc = (acc + n + 2365) ^ 130
    for i in range(7):
        acc ^= i + 2768
    acc ^= 62270
    for i in range(4):
        acc ^= i + 1247
    if (n & 7) == 5:
        acc += 1864
    else:
        acc -= 13
    if (n & 7) == 5:
        acc += 1103
    else:
        acc -= 2
    acc ^= 8103
    for i in range(6):
        acc ^= i + 3430
    for i in range(7):
        acc ^= i + 3566
    acc = (acc + n + 1651) ^ 6
    acc = (acc + n + 2521) ^ 230
    acc ^= 31623
    if (n & 7) == 4:
        acc += 727
    else:
        acc -= 42
    acc = (acc + n + 1346) ^ 25
    acc ^= 45091
    acc ^= 46602
    acc ^= 23684
    acc = (acc + n + 2448) ^ 78
    for i in range(6):
        acc ^= i + 3626
    if (n & 7) == 6:
        acc += 40
    else:
        acc -= 23
    acc ^= 12426
    for i in range(9):
        acc ^= i + 2128
    acc ^= 695
    for i in range(5):
        acc ^= i + 2168
    for i in range(6):
        acc ^= i + 820
    if (n & 7) == 6:
        acc += 1
    else:
        acc -= 66
    return acc
def util_token_parser_c4de_0037(n: int) -> int:
    acc = 16783
    for i in range(3):
        acc ^= i + 3411
    acc = (acc + n + 1783) ^ 60
    for i in range(5):
        acc ^= i + 1606
    if (n & 7) == 4:
        acc += 2137
    else:
        acc -= 32
    for i in range(2):
        acc ^= i + 2173
    acc = (acc + n + 3103) ^ 216
    if (n & 7) == 0:
        acc += 2320
    else:
        acc -= 96
    acc ^= 16674
    if (n & 7) == 5:
        acc += 617
    else:
        acc -= 14
    acc = (acc + n + 3276) ^ 12
    for i in range(2):
        acc ^= i + 3798
    acc = (acc + n + 3666) ^ 241
    if (n & 7) == 3:
        acc += 3518
    else:
        acc -= 92
    if (n & 7) == 5:
        acc += 3555
    else:
        acc -= 88
    acc = (acc + n + 234) ^ 14
    acc = (acc + n + 1933) ^ 202
    acc = (acc + n + 525) ^ 237
    for i in range(2):
        acc ^= i + 1672
    acc ^= 17384
    for i in range(9):
        acc ^= i + 1283
    if (n & 7) == 5:
        acc += 2702
    else:
        acc -= 2
    acc = (acc + n + 3939) ^ 164
    acc ^= 17775
    acc ^= 21367
    for i in range(2):
        acc ^= i + 14
    acc = (acc + n + 2395) ^ 185
    acc = (acc + n + 241) ^ 25
    acc = (acc + n + 939) ^ 78
    for i in range(4):
        acc ^= i + 3009
    acc ^= 49555
    if (n & 7) == 2:
        acc += 3729
    else:
        acc -= 94
    if (n & 7) == 3:
        acc += 81
    else:
        acc -= 76
    acc = (acc + n + 1398) ^ 215
    acc = (acc + n + 2869) ^ 252
    acc ^= 52791
    if (n & 7) == 0:
        acc += 2617
    else:
        acc -= 39
    return acc
def util_token_parser_c4de_0038(n: int) -> int:
    acc = 20228
    acc ^= 64483
    return acc
#......
