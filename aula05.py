#1.criando um dicinário com os dados
alunos={
    "nome": input("digite o nome do aluno:"),
    "diciplina":"python básico",
    "nota": float(input("digite a nota final (ex:8.5: "))
}
print("/n---analisando resultado---")
print("aluno:",alunos["nome"])
print("nota:",alunos["nota"])

#2. Usando IF e ELSE para tomar decisão
#Se a nota for maior ou igual a 6.0, ele passar,SENÃO(else),reprova
if alunos["nota"]>=6.0:
    print("situação:aprovado!parabéns!")
else:
    print("situação: reprovado.precisa estudar mais.")
