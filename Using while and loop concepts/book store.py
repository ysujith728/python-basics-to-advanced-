fiction=50
nonfiction=30
magazines=20
n=10
while(n!=0):
    choice=input("press a.view stock \n b.to restock \n c.to sell stock \n type exit to exit \n enter your choice from the above options")
    if choice=="a":
        print("fiction",fiction)
        print("nonfiction",nonfiction)
        print("magazines",magazines)
    elif choice=="b":
        k=int(input("1.to add fiction\n2.to add nonfiction\n3.to add magazines\nenter your choice"))
        if(k==1):
            addfiction=int(input("enter the no of fiction books to be added:"))
            fiction+=addfiction
        elif k==2:
            addnonfiction=int(input("enter the no of nonfiction books to be added:"))
            nonfiction+=addnonfiction
        elif k==3:
            addmagazines=int(input("enter the no of fiction books to be added:"))
            magazines+=addmagazines
    elif choice=="c":
        l=int(input("1.to sell fiction\n2.to sell nonfiction\n3.to sell magazines"))
        if l==1:
            sellfiction=int(input("enter the number of fictions to be sold:"))
            if(sellfiction<=fiction):
                fiction-=sellfiction
            else:
                print("no sufficient books")
        elif l==2:
            sellnonfiction=int(input("enter the number of nonfictions to be sold:"))
            if(sellnonfiction<=nonfiction):
                nonfiction-=sellnonfiction
            else:
                print("no sufficient books")
        elif l==3:
            sellmagazines=int(input("enter the number of magazines to be sold:"))
            if(sellmagazines<=magazines):
                magazines-=sellmagazines
            else:
                print("no sufficient books")
    elif choice=="exit":
        break
print("no of fiction left",fiction)
print("no of nonfiction left",nonfiction)
print("no of magazines left",magazines)