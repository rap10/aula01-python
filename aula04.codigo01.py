#criar uma lista de strings  chamada FRUTAS com 5 elementos
frutas = ['maça', ' banana','manga','kiwi','abacaxi',]
print(frutas)

#conta a quantidade de elementos na lista "frutas" e guarda a várialvel
#"total_frutas"
total_frutas = len(frutas)

#exibe na tela o valor da váriavel 'total_frutas'(que é 5)
print("total de frutas na nossa lista é :", total_frutas)
print("--------lista de alunos--------")

#criar uma nova lista de chamada " alunos " com 5 nomes
alunos = ["ana", "carlos", "maria","júlia", "ricardo"]

#exibe o primeiro elemento da lista 'alunos'(indice 0 é "ana")
print(f"{alunos[0]}\n{alunos[1]}\n{alunos[2]}\n{alunos[3]}\n{alunos[4]}")

#inserção: adicionar o nome de "ana" no final da lista
alunos.append('pedro herinque')
print(alunos)

#mudar a posição de pedro
alunos.insert(4,"pedro")
print(alunos)

#exclusão: remover um aluno da lista procurando pelo nome
alunos.remove("pedro")#pode colocar o nome do aluno dentro das aspas"
print(alunos)
