dinero = float(input())
centavos = int(round(dinero * 100))
print("NOTAS:")

b_100 = centavos // 10000
centavos = centavos % 10000
print(f"{b_100} nota(s) de R$ 100.00")

b_50 = centavos // 5000
centavos = centavos % 5000
print(f"{b_50} nota(s) de R$ 50.00")

b_20 = centavos // 2000
centavos = centavos % 2000
print(f"{b_20} nota(s) de R$ 20.00")

b_10 = centavos // 1000
centavos = centavos % 1000
print(f"{b_10} nota(s) de R$ 10.00")

b_5 = centavos // 500
centavos = centavos % 500
print(f"{b_5} nota(s) de R$ 5.00")

b_2 = centavos // 200
centavos = centavos % 200
print(f"{b_2} nota(s) de R$ 2.00")

print("MOEDAS:")

m_1 = centavos // 100
centavos = centavos % 100
print(f"{m_1} moeda(s) de R$ 1.00")

m_05 = centavos // 50
centavos = centavos % 50
print(f"{m_05} moeda(s) de R$ 0.50")

m_025 = centavos // 25
centavos = centavos % 25
print(f"{m_025} moeda(s) de R$ 0.25")

m_010 = centavos // 10
centavos = centavos % 10
print(f"{m_010} moeda(s) de R$ 0.10")

m_005 = centavos // 5
centavos = centavos % 5
print(f"{m_005} moeda(s) de R$ 0.05")

m_001 = centavos
print(f"{m_001} moeda(s) de R$ 0.01")
