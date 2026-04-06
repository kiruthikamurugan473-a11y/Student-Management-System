import mysql.connector

db = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="kmt@123",
    database="std"
)

cursor = db.cursor()

while True:

    print("\n----- STUDENT MANAGEMENT SYSTEM -----")

    print("1. Insert Multiple Students")
    print("2. Display All Students")
    print("3. Display Students from Chennai")
    print("4. Count Total Students")
    print("5. Update Student City")
    print("6. Delete Student")
    print("7. Display Students in Ascending Order")
    print("8. Find Highest ID")
    print("9. Search Student by Name")
    print("10. Display Students Count City Wise")
    print("11. Check Student Exists")
    print("12. Display First Student")
    print("13. Display Last Student")
    print("14. Display Students Name Only")
    print("15. Delete All Students")
    print("16. Exit")

    print("\nEnter Your Choice:")
    c = int(input())

# 1 Insert Students
    if c == 1:

        print("Enter number of students:")
        n = int(input())

        for i in range(n):

            id = int(input("Enter id: "))
            name = input("Enter name: ")
            city = input("Enter city: ")

            sql = "INSERT INTO student VALUES (%s,%s,%s)"
            cursor.execute(sql,(id,name,city))

        db.commit()
        print("Students inserted successfully")


# 2 Display All
    elif c == 2:

        cursor.execute("SELECT * FROM student")

        res = cursor.fetchall()

        for i in res:
            print(i)


# 3 Chennai Students
    elif c == 3:

        cursor.execute("SELECT * FROM student WHERE city='Chennai'")

        res = cursor.fetchall()

        for i in res:
            print(i)


# 4 Count Students
    elif c == 4:

        cursor.execute("SELECT COUNT(*) FROM student")

        res = cursor.fetchone()
        for i in res:
            
            print("Total Students:",res)


# 5 Update City
    elif c == 5:

        id = int(input("Enter student id: "))
        city = input("Enter new city: ")

        sql = "UPDATE student SET city=%s WHERE id=%s"

        cursor.execute(sql,(city,id))

        db.commit()

        print("City updated")


# 6 Delete Student
    elif c == 6:

        id = int(input("Enter student id: "))

        sql = "DELETE FROM student WHERE id=%s"

        cursor.execute(sql,(id,))

        db.commit()

        print("Student deleted")


# 7 Ascending Order
    elif c == 7:

        cursor.execute("SELECT * FROM student ORDER BY id ASC")

        res = cursor.fetchall()

        for i in res:
            print(i)


# 8 Highest ID
    elif c == 8:

        cursor.execute("SELECT MAX(id) FROM student")

        res = cursor.fetchone()

        print("Highest ID:",res[0])


# 9 Search by Name
    elif c == 9:

        name = input("Enter student name: ")

        sql = "SELECT * FROM student WHERE name=%s"

        cursor.execute(sql,(name,))

        res = cursor.fetchall()

        for i in res:
            print(i)


# 10 City Wise Count
    elif c == 10:

        cursor.execute("SELECT city,COUNT(*) FROM student GROUP BY city")

        res = cursor.fetchall()

        for i in res:
            print(i)


# 11 Check Student Exists
    elif c == 11:

        id = int(input("Enter student id: "))

        sql = "SELECT * FROM student WHERE id=%s"

        cursor.execute(sql,(id,))

        res = cursor.fetchone()

        if res:
            print("Student Exists:",res)
        else:
            print("Student Not Found")


# 12 First Student
    elif c == 12:

        cursor.execute("SELECT * FROM student ORDER BY id ASC LIMIT 1")

        res = cursor.fetchone()

        print(res)


# 13 Last Student
    elif c == 13:

        cursor.execute("SELECT * FROM student ORDER BY id DESC LIMIT 1")

        res = cursor.fetchone()

        print(res)


# 14 Display Names Only
    elif c == 14:

        cursor.execute("SELECT name FROM student")

        res = cursor.fetchall()

        for i in res:
            print(i[0])


# 15 Delete All Students
    elif c == 15:

        cursor.execute("DELETE FROM student")

        db.commit()

        print("All records deleted")


# Exit
    elif c == 16:
        print("Program Closed")
        break

    else:
        print("Invalid Choice")
