import psycopg2


def table():
    connect = psycopg2.connect(
        host="localhost",
        port=5432,
        user="postgres",
        password="12345",  # the one you set during install
        database="postgres"
    )
    print("connected successfully")
    cursor = connect.cursor()
    cursor.execute(''' create table employees(Name Text, ID int, Age int); ''')
    print("Table created successfully")
    connect.commit()
    connect.close()


def data():
    connect = psycopg2.connect(
        host="localhost",
        port=5432,
        user="postgres",
        password="12345",  # the one you set during install
        database="postgres"
    )
    print("connected successfully")
    cursor = connect.cursor()
    Name = input("Enter name: ")
    ID = input("Enter ID: ")
    Age = input("Enter Age: ")
    query = ''' insert into employees(Name,ID,Age) values(%s,%s,%s); '''
    cursor.execute(query, (Name,ID,Age))
    print("Data added successfully")
    connect.commit()
    connect.close()


def extract():
    connect = psycopg2.connect(
        host="localhost",
        port=5432,
        user="postgres",
        password="12345",  # the one you set during install
        database="postgres"
    )
    print("connected successfully")
    cursor = connect.cursor()
    cursor.execute(''' select * from employees; ''')
    print(cursor.fetchone())
    print("Data extracted successfully")
    connect.commit()
    connect.close()

data()
#extract()
