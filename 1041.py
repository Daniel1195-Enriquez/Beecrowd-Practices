c_1, c_2 = map(float, input().split())

if c_1 > 0 and c_2 > 0:
    print("Q1")
elif c_1 < 0 and c_2 > 0:
    print("Q2")
elif c_1 < 0 and c_2 < 0:
    print("Q3")
elif c_1 > 0 and c_2 < 0:
    print("Q4")
elif c_1 == 0 and c_2 ==0:
    print("Origem")
elif c_2 == 0:
    print("Eixo X")
elif c_1 == 0:
    print("Eixo Y")