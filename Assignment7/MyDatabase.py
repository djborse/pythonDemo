import datetime
import psycopg2

def PrintEmployeedata():
    conn = psycopg2.connect(dbname="postgres", user="postgres", password="Demo123", host="localhost", port="5432")

    cursor = conn.cursor()
    cursor.execute('''select * from employees2;''')
    print("All Employees Info: ")
    rows = cursor.fetchall()
    print(rows)
    print("Name\tID\tAge")
    for one in rows:
        print(f"{one[0]}\t{one[1]}\t{one[2]}")
    conn. commit()
    conn. close()
PrintEmployeedata()


cursor = conn. cursor()
#cursor.execute('''create table employees(Name Text, ID int, Age int);''')
cursor.execute('''INSERT INTO employees(Name, ID,Age) values ('Nick', 125, 55);''')
print(f"Date Time :{formatted_time}, Data added in Table  successfully")
conn. commit()
conn.close()

def PrintEmployeedata():
    # Get the current date and time
    now = datetime.datetime.now()
    formatted_time = now.strftime("%Y-%m-%d %H:%M:%S")
    conn = psycopg2.connect(dbname="postgres", user="postgres", password="Demo123", host="localhost", port="5432")

    cursor = conn.cursor()
    cursor.execute('''select * from employees;''')
    print ( f"Date Time :{formatted_time}, All Employees Info...\n" )
    rows = cursor.fetchall()
    print(rows)
    print("Name\tID\tAge")
    for one in rows:
        print(f"{one[0]}\t{one[1]}\t{one[2]}")
    conn. commit()
    conn. close()

def InsertData():
    now = datetime.datetime.now()
    formatted_time = now.strftime("%Y-%m-%d %H:%M:%S")
    conn = psycopg2.connect(dbname="postgres", user="postgres", password="Demo123", host="localhost", port="5432")

    name = input('Enter name: ')
    id = input('Enter id: ')
    age = input('Enter age: ')

    query = '''insert  into   employees(Name, ID, Age) values( %s, %s, %s);'''

    cursor = conn.cursor()
    cursor.execute(query, (name, id, age))

    print(f' Time: {formatted_time}: Data added successfully')
InsertData()


