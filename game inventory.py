while True:
    mylist=[]

    try:
        f=open("inventory.txt","r")
        game=eval(f.read())
        f.close()
    except:
        game=[]
        print("no existing list")

    print("INVENTORY")
    print("=========")
    print("1:add")
    print("2:view")
    print("3:remove")
    while True:
        try:
            choice=int(input())
            break
        except:
            print("you can only use whole numbers 1,2 or 3.try again")
    if choice==1:
        item=input("item to add >")
        game.append(item)
        f=open("inventory.txt","w")
        f.write(str(game))
    elif choice==2:
            if not game:
                print("Inventory is empty.")
            else:
                for item in set(game): 
                    amount = game.count(item)
                    print(f"{item}: {amount}")
    elif choice==3:
        remove=input("item to remove> ")
        game.remove(remove)
        f=open("inventory.txt","w")
        f.write(str(game))
    else:
        print("item not found")
