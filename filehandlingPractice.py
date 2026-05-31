from pathlib import Path
import os
#  To create or write something in a file 
# r = open("superman.txt", "w")
# r.write("superman is an alien. ")
# r.close()

# to append something in the file 
# r= open("superman.txt", "a")
# r.write("He lives as Clark Kent among humans and stands as a symbol of hope, justice, and courage")



# def createfile():
#     pass

def readfileandfolder():
    path = Path(".")
    items = list(path.rglob("*"))
    for i, items in enumerate(items):
        print(f"{i+1} : {items}")

def createfile():
   try:
        readfileandfolder()
        name = input("Enter the file name : ")
        p = Path(name)
        if not p.exists():
            with open(p,"w") as fs:
                data = input("data you want to write in this file : ")
                fs.write(data)
            print("file successfully created!")     
        else:
            print("this file already exist")
             
   except Exception as err:
       print(f"an error occured as {err}")


def readfile():
    try:
           readfileandfolder()
           name = input("name of the file ")
           p = Path(name)
           if p.exists() and p.is_file():
             with open(p, "r") as fs:
                   data = fs.read()
                   print(data)
             print("we have read the file")  
           else:
               print("the file does not exist")
    except Exception as err:
        print(f"an error occured as {err}")


def updatefile():
    try:
        readfileandfolder()
        name = input("file name which you want to update : ")
        p = Path(name)
        if p.exists() and p.is_file():
         print("press 1 for updating the name of the file :")
         print("press 2 for overwriting the data :")
         print("press 3 for appending the data :")

        res = input("response : ")

        if res == "1":
            name2 = input("tell your new file name : ")
            p2 = Path(name2)
            p.rename(p2)

        if  res == "2":
            with open(p, "w") as fs:
                data = input("what do you want to update : ")    
                fs.write(data)

        if res == "3":
             with open(p, "a") as fs:
                data = input("what do you want to append in this file : ")    
                fs.write(data)
    
    except Exception as err:
        print(f"an error occured as {err}")

def deletefile():
    try:
          readfileandfolder()
          name = input("the file you want to delete :")
          p = Path(name)
          if p.exists and p.is_file():   
            os.remove(p)  

            print("file has been removed successfully")
          else:
           print("no such file exists")
     
    except Exception as err:
        print(f"An error occured as {err}") 
 


print("Press 1 for creating a file : ")
print("Press 2 for reading a file : ")
print("Press 3 to update a file : ")
print("Press 4 to delete a file : ")

choice = int(input("Enter the number of your choice : "))


if choice == 1:
    createfile()
if choice ==2:
    readfile() 
if choice == 3:
    updatefile()   
if choice == 4:
    deletefile()    



