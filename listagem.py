import os
os.system("cls" if os.name == "nt" else "clear")

tarefas = ["Estudar Python", "Fazer exercícios", "Revisar código"]
tarefas_concluidas = []
while True:
    print(f"{"Suas tarefas":=^30}")
    for i,v in enumerate(tarefas, 1):
        print(f"{i}°. {v}")
    print("=" * 30)
    try:
        opção = int(input("Qual opção você quer fazer?(número): "))
        idx = opção - 1
        if 0 <= idx < len(tarefas):
            print(f"inciciando: {tarefas[idx]}")
            tarefas_concluidas.append(tarefas[idx])
            tarefas.pop(idx)
            print(f"A tarefa foi concluida!")
        else:
            print("Tarefa não existe!")
            continue
    except ValueError:
        print("APENAS OS NÚMEROS DA TAREFA!")
        continue   

    if len(tarefas) > 0:
        while True:
            escolha = input("Você quer continuar concluindo as tarefas? [S/N] ").upper().strip()
            if escolha not in "SN" or escolha == "":
                print("Resposta inválida, digite entre S (sim) ou N (não).")
                continue
            else:
                break
    if escolha == "S":
        continue
    if escolha == "N":
        break

print(f"{"Todas as atividades completas":=^60}")
if len(tarefas_concluidas) > 0:
    for i,f in enumerate(tarefas_concluidas, 1):
        print(f"{i}°. {f} ✅")
else:
    print("Nenhuma tarefa foi concluida!")

    
            


