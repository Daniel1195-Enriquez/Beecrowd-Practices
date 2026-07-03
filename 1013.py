a, b, c = map(int, input().split())

MaiorAB=int(a+b+abs(a-b)) // 2
MaiorAB=int(MaiorAB+c+abs(MaiorAB-c)) // 2

print(MaiorAB,"eh o maior")