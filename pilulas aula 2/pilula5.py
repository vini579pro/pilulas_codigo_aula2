import locale 
locale.setlocale(locale.LC_ALL, "pt_br.UTF-8")
r1= float(input("receita 1: "))
r2= float(input("receita 2: "))
r3= float(input("receita 3: "))
total= r1 + r2 + r3
print(f"mês 1 {locale.currency(r1,grouping=True)}")
print(f"mês 2 {locale.currency(r1,grouping=True)}")
print(f"mês 3 {locale.currency(r1,grouping=True)}")
print(f"total {locale.currency(r1,grouping=True)}")