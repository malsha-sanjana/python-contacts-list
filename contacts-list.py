#Contacts_List
contacts={}

while True:
    print("~~~Select Your Choice~~~")
    print("")
    print("01.Add new contact")
    print("02.View contacts")
    print("03.Search contact")
    print("04.Delete contact")
    print("05.Exit")
    print("")

    while True:
        choice=str(input("Enter Your Choice (1/2/3/4/5): "))
        try:
            choice=int(choice)
            break
        except:
            print("Please Try Again.")

    if(choice==1):
        name = input("Enter name: ").strip().lower()

        if(name in contacts):
            print("Contact already exits.")
        else:    
            while True:
                phone=str(input("Enter phone number: "))

                if(phone.isdigit()):
                    break
                else:
                    print("Wrong number. Please try again.")

            contacts[name]=phone
            print("Contact added successfully.")

    elif(choice==2):
        if(len(contacts)==0):
            print("NO contacts")
        else:
            print("~~~Contacts List~~~")
            for name,phone in contacts.items():
                print(name,":",phone)

    elif(choice==3):
        if(len(contacts)==0):
            print("No contacts")
        else:
            searchName=str(input("Enter name to search:  "))
            searchName=searchName.lower() 
            
            if(searchName in contacts):
                print(searchName,":",contacts[searchName])
            else:
                print("Contact not found")

    elif(choice==4):
        if(len(contacts)==0):
            print("No contacts")
        else:    
            deleteName=str(input("Enter name to delete: "))
            deleteName=deleteName.lower()

            if(deleteName in contacts):
                del contacts[deleteName]
                print("Contact deleted successfully.")
            else:
                print("Contact not found")

    elif(choice==5):
        print("Good Bye!")
        break

    else:
        print("Invalid choice. Please try again.")               


