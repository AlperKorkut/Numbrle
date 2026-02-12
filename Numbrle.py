import random
n=[]
g=[]
r=[]
A = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
C = {0:"Zero", 1:"One", 2:"Two", 3:"Three", 4:"Four", 5:"Five", 6:"Six", 7:"Seven", 8:"Eight", 9:"Nine"}
cor = []
def generate_number():
    first=random.choice(A)
    A.remove(first)
    second=random.choice(A)
    A.remove(second)
    third=random.choice(A)
    A.remove(third)
    fourth=random.choice(A)
    A.remove(fourth)
    fifth=random.choice(A)
    A.remove(fifth)
    n.append(first)
    n.append(second)
    n.append(third)
    n.append(fourth)
    n.append(fifth)

def player_guess():
    b=int(input("Enter a five digit number: "))
    b1=b//10000
    b2=b//1000-b//10000*10
    b3=b//100-b//1000*10
    b4=b//10-b//100*10
    b5=b-b//10*10
    g.append(b1)
    g.append(b2)
    g.append(b3)
    g.append(b4)
    g.append(b5)


def player_check(number,guess):
    i=0
    k=0
    while i<5:
        if guess[i] == number[i]:
            r.append(guess[i])
            i+=1
            k+=1
        elif guess[i] in n:
            r.append(C.get(guess[i]))
            i+=1
        else:
            r.append("X")
            i+=1
    print(r)
    cor.append(k)
    k=0


def numbrle():
    t=0
    generate_number()
    while t<6:
        player_guess()
        player_check(n,g)
        if 5 in cor:
            if t==1:
                print("Congratulations. You correctly guessed the number after",t,"try.")
                cor.clear()
                break
            else:
                print("Congratulations. You correctly guessed the number after",t,"tries.")
                cor.clear()
                break
        else:
            t+=1
            r.clear()
            g.clear()
            cor.clear()
    print("Game Over.")
    n.clear()
    r.clear()
    g.clear()
    cor.clear()
    p=input("Enter Y if you want to play again. ")
    if p=="Y":
        numbrle()
    else:
        exit()


numbrle()




























