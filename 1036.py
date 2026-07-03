import math 

a,b,c = map(float, input().split())

delta = b*b -4*a*c

if a == 0 or delta < 0:    
    print("Impossivel calcular")
else:
    raiz = math.sqrt(delta)
    div = 2*a

    r1 = (-b + raiz) / div
    r2 = (-b - raiz) / div

    print(f"R1 = {r1:.5f}")
    print(f"R2 = {r2:.5f}")