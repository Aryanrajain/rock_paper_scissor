import random as r
li=["rock","paper","scissor"]
while True:
 a=(r.choice(li))
 b=input("rock/paper/scissor:")
 c=b.lower()
 if (c!="rock") and (c!="paper") and (c!="scissor"):
    raise ValueError("Not a valid input")
 if a==c:
    print("its a draw!") 
    print(a)
 elif a=="rock" and c=="paper":
    print("you won!")
    print(a)
 elif a=="paper" and c=="scissor":
    print("yay! you won")
    print(a)
 elif a=="scissor" and c=="rock":
    print("yay! you won ")
    print(a)
 else:
    print("you lost!")
    print(a)
 o=input("Do you want to play more(yes/no):")
 oi=o.lower()
 if not oi=="yes":
    print("exiting")
    break