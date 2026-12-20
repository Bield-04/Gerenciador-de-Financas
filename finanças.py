# Guarda as informações
salario = int(input("Digite o seu salario: "))
conta = int(input("Digite quanto vc gasta com as suas contas (luz,água,internet etc): "))
financiamentoOUaluguel = input("Você paga aluguel ou tem algo financia uma casa/apartamento ?: ")

if financiamentoOUaluguel == "sim" :
    financiamentoOUaluguel = int(input("Quanto você paga por mês ?: "))

elif financiamentoOUaluguel == "não" :
    print("blz")

else:
    print("Digite algo certo pfv")

comida = int(input("Quanto vc gasta com comida por mês ?: "))
imposto = input("Você paga imposto ?: ")

if imposto == "sim" :
    imposto = int(input("Digite quanto você paga por mês juntando todos os impostos: "))

elif imposto == "não" :
    print("blz")

else :
    print("Digite certo pfv")

# Junta as despesas
despesas = salario + conta + financiamentoOUaluguel + comida + imposto

restosalario = salario - despesas

print(f"Sobrou R${restosalario} eu recomendo pegar 15% do que sobrou do seu salario no caso R${restosalario / 100 * 15} e investiria em algo")
