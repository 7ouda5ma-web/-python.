import time


class user:

    def __init__(self, first_name, last_name, id, status="inactive"):
        self.first_name = first_name
        self.last_name = last_name
        self.id = id
        self.status = status


Members = []


def add_user():
    first_name = input("Enter your first name: ")
    last_name = input("Enter your last name: ")
    id = input("Enter your membership ID: ")
    status = input("Enter your membership status, or press Enter: ")
    return user(first_name, last_name, id, status)


def show_member(member):
    print("Member found:")
    print(f" First name: {member.first_name}")
    print(f" Last name: {member.last_name}")
    print(f" Membership ID: {member.id}")
    print("Membership status: inactive" if member.status == "" else f"Membership status: {member.status}")
    print("-" * 20)


while True:
    time.sleep(1)
    print("\033[H\033[J", end="")
    print("\nWelcome to Gym Membership Management\n")
    print("Choose an Action:")
    print("""
 1.Add new Member 
 2.Display all Members
 3.Search for a member 
 4.Exit      
 """)
    choose = input("Enter your choice: ")
    if choose == "1":
        print("\033[H\033[J", end="")
        member = add_user()
        Members.append(member)
        print("Member added successfully!\n")
    elif choose == "2":
        print("\033[H\033[J", end="")
        print("Displaying all Members....")
        for member in Members:
            print(f"First Name: {member.first_name}")
            print(f"Last Name: {member.last_name}")
            print(f"Membership ID: {member.id}")
            print("Membership Status: inactive" if member.status == "" else f"Membership Status: {member.status}")
            print("-" * 20)
        time.sleep(5)
    elif choose == "3":
        print("\033[H\033[J", end="")
        print("""
Search by:
1.Membership ID
2.First Name 
3.Membership Status
""")
        search = input("Enter your choice: ")
        found = False
        if search == "1":
            member_id = input("Enter the membership ID to search: ")
            for member in Members:
                if member.id == member_id:
                    show_member(member)
                    found = True
        elif search == "2":
            member_first_name = input("Enter the membership first name to search: ")
            for member in Members:
                if member.first_name == member_first_name:
                    show_member(member)
                    found = True
        elif search == "3":
            member_status = input("Enter the membership status to search (active/inactive): ")
            for member in Members:
                if member.status == member_status:
                    show_member(member)
                    found = True
                elif member_status == "inactive" and member.status == "":
                    show_member(member)
                    found = True
        if not found:
            print("No member found.")
        time.sleep(5)
    elif choose == "4":
        print("Exiting...")
        break
    else:
        print("Invalid option. Choose from the list of suggestions!")
