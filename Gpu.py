#DocString- Gursimarjeet Singh- Best Graphic cards
#imports
import sqlite3
#contants and variables
DATABASE = 'gpu.db'



#Functions
def print_all_gpu():
    '''Print all GPU from the database'''
    db = sqlite3.connect(DATABASE)
    cursor = db.cursor()
    sql = "SELECT * FROM gpu"
    cursor.execute(sql)
    results = cursor.fetchall()
    #loop through results and print each GPU
    print(f"name                         price   vRAM core boost memory")
    for gpu in results:
        print(f"{gpu[1]:<30} {gpu[2]:<8} {gpu[3]:<6} {gpu[4]:<6} {gpu[5]:<6} {gpu[6]:<6}")
    #The end of the loop
    db.close()

#Main code
While True:
    User_input = input("\nWhat would you like to do?\n1. Print all GPU\n2. Exit\n")
    if User_input == '1':
        print_all_gpu()
    if User_input == '2':
        print("Thank you")
        break
    else:
        print("Invalid input, please try again")
        break