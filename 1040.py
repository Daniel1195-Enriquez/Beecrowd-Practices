n1, n2, n3, n4 = map(float, input().split())

media = round((n1*2 + n2*3 + n3*4 + n4) / 10, 1)
print(f"Media: {media}")

if media < 5.0:
    print("Aluno reprovado.")
elif media < 7.0:
    print("Aluno em exame.")
    n5 = float(input())
    print(f"Nota do exame: {n5}")

    media_final = round((media + n5) / 2, 1)

    if media_final >= 5.0:
        print("Aluno aprovado.")
    else:
        print("Aluno reprovado.")

    print(f"Media final: {media_final}")
else:
    print("Aluno aprovado.")
