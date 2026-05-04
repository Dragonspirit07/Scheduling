"""Implementare un programma in un linguaggio a scelta (python o C/C++), che risolve i
problemi di scheduling fatti a fine anno. Il programma riceve in input il numero N di
processi in arrivo, successivamente, per ciascuno degli N processi, l'utente inserisce due
interi (Ti, Di ),con Ti >= 0 il tempo di arrivo e Di>0 la durata del processo.
Il programma deve:
- Calcolare Tw (Average wait Time) e Tr (Average Turnaround Time) per
i gli algoritmi studiati FCFS, SJF (RR solo per i più ardimentosi)
- Visualizzare i diagrammi temporali delle soluzioni (lascio a voi di trovare un modo)"""
def FCFS(lista):
    Tw=0
    Tr=0
    tmp=0
    for i in range(0,(N*2)-2,2):
        for j in range(i+2,N*2,2):
            if(lista[i] > lista [j]):
                lista[i], lista[j] = lista[j], lista[i]
                lista[i+1], lista[j+1] = lista[j+1], lista[i+1] 
    for i in range(N*2):
        if i==0:
            Tw+=lista[i] 
        elif i%2==0:
            Tw+=tmp-lista[i]
        else:
            tmp+=lista[i]
            Tr+=(tmp-lista[i-1])
    Tw/=N
    Tr/=N
    return Tw,Tr

def stampaFCFS(lista):
    tmp=1
    for i in range(1,N*2,2):
        match lista[i]:
            case 1:
                print(f"|{tmp}", end="")
                tmp+=1
            case 2:
                print(f"|PR{tmp}", end="")
                tmp+=1
            case 3:
                print(f"| PR{tmp} ", end="")
                tmp+=1
            case _:
                print("| ", end="")
                if lista[i]%2==0:
                    for j in range(lista[i]-1):
                        if j==lista[i]//2-1:
                            print(f"PR{tmp}",end="")
                            tmp+=1
                        elif j==lista[i]//2-2:
                            print(" ",end="")
                        else:
                            print("  ",end="")
                else:
                    for j in range(1,lista[i]-1):
                        if j==lista[i]//2:
                            print(f"PR{tmp} ",end="")
                            tmp+=1
                        else:
                            print("  ",end="")
    print("|")
    for _ in range(6):
        print("^ ",end="")
        print("· · · · ", end="")
    print("^")
    for i in range(0,31,5):
        if i<10:
            print(f"{i}         ", end="")
        elif i==30:
            print(f"{i}        ")
        else:
            print(f"{i}        ", end="")

def listaSJF(lista):
    listaS=lista[:]
    ciclo=2
    minn=1000000000
    ind=0
    tmp1=listaS[0]+listaS[1]
    numeri=[]
    for i in range(N):
        numeri.append(i)
    for i in range(2,N*2-2,2):
        for j in range(ciclo,N*2,2):
            if listaS[j]<tmp1 and listaS[j+1]<minn:
                minn=listaS[j+1]
                ind=j
        listaS[i], listaS[ind]=listaS[ind], listaS[i]
        listaS[i+1], listaS[ind+1]=listaS[ind+1], listaS[i+1]
        numeri[i//2], numeri[ind//2]=numeri[ind//2], numeri[i//2]
        minn=1000000000
        ciclo+=2
        tmp1+=listaS[i+1]
    for i in range(N):
        numeri[i]+=1
    return listaS,numeri

def SJF():
    listaS=listaSJF(lista)[0]
    Tw=0
    Tr=0
    tmp=0
    for i in range(N*2):
        if i==0:
            Tw+=listaS[i] 
        elif i%2==0:
            Tw+=tmp-listaS[i]
        else:
            tmp+=listaS[i]
            Tr+=(tmp-listaS[i-1])
    Tw/=N
    Tr/=N
    return Tw,Tr

def stampaSJF():
    listaS, numeri =listaSJF(lista)
    tmp=0
    for i in range(1,N*2,2):
        match listaS[i]:
            case 1:
                print(f"|{numeri[tmp]}", end="")
                tmp+=1
            case 2:
                print(f"|PR{numeri[tmp]}", end="")
                tmp+=1
            case 3:
                print(f"| PR{numeri[tmp]} ", end="")
                tmp+=1
            case _:
                print("| ", end="")
                if listaS[i]%2==0:
                    for j in range(listaS[i]-1):
                        if j==listaS[i]//2-1:
                            print(f"PR{numeri[tmp]}",end="")
                            tmp+=1
                        elif j==listaS[i]//2-2:
                            print(" ",end="")
                        else:
                            print("  ",end="")
                else:
                    for j in range(1,listaS[i]-1):
                        if j==listaS[i]//2:
                            print(f"PR{numeri[tmp]} ",end="")
                            tmp+=1
                        else:
                            print("  ",end="")
    print("|")
    for _ in range(6):
        print("^ ",end="")
        print("· · · · ", end="")
    print("^")
    for i in range(0,31,5):
        if i<10:
            print(f"{i}         ", end="")
        elif i==30:
            print(f"{i}        ")
        else:
            print(f"{i}        ", end="")

N=int(input("inserisci quanti processi sono in arrivo: "))
lista=[]
for i in range(N):
    Ti=int(input(f"inserisci il tempo di arrivo del {i+1} processo: "))
    Di=int(input(f"inserisci la durata del {i+1} processo: "))
    lista.append(Ti)
    lista.append(Di)

print("FCFS")
print(f"L'average wait time è {FCFS(lista)[0]}")
print(f"L'average turnaround time è {FCFS(lista)[1]}")
stampaFCFS(lista)
print("SJF")
print(f"L'average wait time è {SJF()[0]}")
print(f"L'average turnaround time è {SJF()[1]}")
stampaSJF()