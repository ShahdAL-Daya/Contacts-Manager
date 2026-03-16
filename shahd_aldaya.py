contacts = []
while True:
    print("/n1. Add, 2. Serch Name, 3.search Num , 4. Del Name, 5. Del Num, 6. Show, 7. Exit")
    choice = input ("Enter choice:")
    if choice == '1':
        name = input("Enter Name: ")
        contact_type = input("Enter Type(personal, Work, Family):")
        if contact_type not in ["Personal", "Work", "Family"]:
            contact_type = "Other"
        number = input("Enter Number: ")
        if any(c['number'] == number for c in contacts):
             print("Rejected: Number already exists!") 
        else:
            contacts.append({"name": name,"type": contact_type, "number": number})
            print("Process Success!")
        print("Saved!")
    elif choice == '2':
        search_name = input("Enter name to sarch: ")
        found = False
        for c in contacts:
         if c['name'] == search_name:
                print(f"Found! Name: {c['name']} | Phone: {c['number']}")
                found = True
        if not found:
            print("contact not found!")
    elif choice == '3':
            num = input("Enter number to find: ")
            found = False
            for c in contacts:
                if c['number'] == num:
                    print(f"Found! Name: {c['name']} | Type: {c['type']}")
                    found = True
            if not found: print("Not found")
    elif choice == '4':
            name_del = input("Enter name to delete: ")
            initial_count = len(contacts)
            contacts = [c for c in contacts if c['name'] != name_del]
            deleted = initial_count - len(contacts)
            if deleted > 0:
                print(f"Success! Deleted {deleted} contacts.")
            else:
                print("Not found")
    elif choice == '5':
            num_del = input("Enter number to delet : ")
            initial_count = len(contacts)
            contacts = [c for c in contacts if c['number'] != name_del]
            if len(contacts) < initial_count:
                print("Process success! Contact deleted.")
            else: print("Not found")
    elif choice == '6':
        if  not contacts:
             print("No contacts found!")
        else:
            for c in contacts:
                print(f"Name:{c['name']} | Type: {c['type']} | Number: {c['number']}")
    elif choice == '7':
        print("Exiting...")
        break
    else:
        print("Invalid choice")
