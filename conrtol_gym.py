import time
class user:

    def __init__(self,frist_name,last_name,id,status="inactive"):
        self.frist_name=frist_name
        self.last_name=last_name
        self.id=id
        self.status=status
Members=[]              
def Add_user():
    frist_name=input("Enter you frist name:")
    last_name=input("Enter you last name:")
    id=input("Enter you membership ID:")
    status=input("Enter you membership status, Or click enter:")    
    return user(frist_name,last_name,id,status)   
def search_Member():
   print("\033[H\033[J", end="")
   print("Members found:")
   print(f" Frist name:{user_all.frist_name}\n List name :{user_all.last_name}\n Membership ID:{user_all.id}")
   print("Membership status:inactive" if user_all.status=="" else f"Membership status:{user_all.status}")                 
   print("-"*20)
   
while True:
 time.sleep(1)
 print("\033[H\033[J", end="")  
 print("\nwelcome to Gym Membership Management \n")
 print("Choose an Action:")
 print("""
 1.Add new Member 
 2.Display all Members
 3.Search for a member 
 4.Exit      
 """)
 choose=input("Enter your choice:")
 if choose=="1": 
    print("\033[H\033[J", end="")
    user_all=Add_user()
    Members.append(user_all)
    print("member added successfully!\n")
    
 elif choose=="2": 
    print("\033[H\033[J", end="")
    print("Displaying all Members....")
    for user_all in Members:  
     print(f"Frist Name:{user_all.frist_name}")
     print(f"Last Name:{user_all.last_name}")
     print(f"Membership ID:{user_all.id}")
     print("Membership Status:inactive" if user_all.status=="" else f"Membership Status:{user_all.status}")
     print("-"*20)
    time.sleep(5)
 elif choose=="3":
    print("\033[H\033[J", end="")
    print("""
search by:
1.Membership ID
2.Frist Name 
3.Membership Status
""")
    search=input("Enter your choice:")
    if search=="1":
       member_id=input("Enter you membership ID to search:")
       for user_all in Members:
          if user_all.id==member_id:
            search_Member()
       time.sleep(5)
             
    elif search=='2':
       member_Frist_name=input("Enter you membership frist name to search:")
       for user_all in Members:
          if user_all.frist_name==member_Frist_name:
            search_Member()
       time.sleep(5)
    elif search=="3":
       member_status=input("Enter you membership status to search (active/inactive):")
       for user_all in Members:
          if user_all.status==member_status:
            search_Member()
          elif member_status=="inactive" and user_all.status=="":
             search_Member() 
       time.sleep(5)
 elif choose=="4": 
    print("Exiting...")
    break 
   
 else:
    print("Invalid option .Choose from the list of suggestions!")
