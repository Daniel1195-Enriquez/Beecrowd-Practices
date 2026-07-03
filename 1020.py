dias=int(input())

anios = dias // 365
dias = dias % 365
meses = dias // 30
dias = dias % 30

print(f"{anios} ano (s)") 
print(f"{meses} mes (es)")
print(f"{dias} dia (s)")