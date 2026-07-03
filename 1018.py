billetes= int(input())
print(f"{billetes}")

b_100 = billetes // 100
billetes = billetes % 100
print(f"{b_100} nota(s) de R$ 100,00")

b_50 = billetes // 50
billetes = billetes % 50
print(f"{b_50} nota(s) de R$ 50,00")

b_20 = billetes // 20
billetes = billetes % 20
print(f"{b_20} nota(s) de R$ 20,00")

b_10 = billetes // 10
billetes = billetes % 10
print(f"{b_10} nota(s) de R$ 10,00")

b_5 = billetes // 5
billetes = billetes % 5
print(f"{b_5} nota(s) de R$ 5,00")

b_2 = billetes // 2
billetes = billetes % 2
print(f"{b_2} nota(s) de R$ 2,00") 

b_1 = billetes // 1
billetes = billetes % 1
print(f"{b_1} nota(s) de R$ 1,00")