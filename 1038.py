code, canti = map(int, input().split())

if code == 1:
    tot = 4.00 * canti
if code == 2:
    tot = 4.50 * canti
if code == 3:
    tot = 5.00 * canti
if code == 4:
    tot = 2.00 * canti
if code == 5:
    tot = 1.50 * canti

print(f"Total: R$ {tot:.2f}")