#project contact application:-
contacts={'1234':'abcd','4567':'defg','7890':'ghij'}
while True:
    ch=int(input("\n\nEnter the choice:\n1.show all contacts\n2.Add contacts\n3.Update contacts\n4.Delete a contact\n 5.Exit:"))
    if ch==1:
        print('---->1.Show All Contacts')
        print("MONO NAME")
        for MONO, NAME in contacts.items():
            print(MONO,NAME)
    elif ch==2:
        print('---->2.Add a Contact')
        mono=input("Enter your mono to add")
        name=input("Enter your name to add")
        contacts[mono]=name
        print('Contact Added!')
    elif ch==3:
        print('---->3.UPdate a contact')
        mono=input("Enter the mono to update")
        name=input("Enter the name to update")
        contacts.update({mono:name})
        print('Contact Updated!')
    elif ch==4:
        print('---->4.Delete a contact')
        mono=input("Enter mono to delete")
        contacts.pop(mono)
        print('Contacts Deleted !')
    elif ch==5:
        print('---->5.Exit')
        break
    else:
        print('----> Invalid Choice!')
        
