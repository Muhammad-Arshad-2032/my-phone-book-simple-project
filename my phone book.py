contect={}
def AddContect():
        name=input("Enter the name of the contect  to add ").strip()
        number =int(input("Enter the contect number "))
        contect[name]=number
        print("Your contact is added succesfully")
        print(contect)
def Searchontect():
        name=input("Enter the name that you want ot search ")
        if name in contect:
                print("f{name} 's and phone number is {contect[name]}")
        else:
                print("unfortunatly the contect number and name is not found ")
def deleteContect():
        name=input("Enter the name that you want to delete it ")
        if name in contect:
                del contect[name]
                print(" The number is deleted succssefully ")
        else:
                print("The name is not pressnt in your contect or enter the valid name  ")
print("*********** well come to my phone book *******************")
print("1**** for add the contect")
print("2**** for search the contect")
print("3**** for delete  the contect")
print("4**** exit ")
  
while True:
        choice=int(input("Enter your choice please "))
        if choice==1:
                AddContect()
        elif choice==2:
                Searchontect()
        elif choice==3:
                deleteContect()
        elif choice==4:
                print("Thanks for using the my conect book")
        else:
                print("You choose the invalid option ")
