#Student Management System Using Python and MySQL


from mysql import connector 

def get_connection():
    return connector.connect(
    user='root',
    password='root',
    host='localhost',
    port=3306,
    database='student_db'
    )

#A. Student Record Management

#1.------Add Student-----
def add_student():
    conn=get_connection()
    cursor=conn.cursor(dictionary=True)

    reg_no=int(input("Enter Reg_No:"))
    student_name=input("Enter Student Name:")
    course_name=input("Enter Course:")
    total_fees=int(input("Enter Total Fees:"))
    paid_fees=int(input("Enter Paid Fess:"))

    query="insert into students values( %s,%s,%s,%s,%s)"
    values=(reg_no,student_name,course_name,total_fees,paid_fees)
    cursor.execute(query,values)

    conn.commit()
    cursor.close()

#2.-----Update Student-----
def Update_Student():
    conn=get_connection()
    cursor=conn.cursor()

    print("""what do you want to update:
           
            1.Student Name
            2.Course Name
            3.Total Fees
            4.Paid Fees
        """)
    choice=int(input("Enter your choice:"))
    if choice==1:
          new_name=input("Enter new name:")
          r_no=int(input("Enter reg_no to update name:"))
          query="update students set student_name =%s where reg_no=%s"
          cursor.execute(query,(new_name,r_no))
          conn.commit()
         
    elif choice==2:
            course_name=input("Enter new Course:")
            r_no=int(input("Enter reg_no to update name:"))
            query="update students set course_name =%s where reg_no=%s"
            cursor.execute(query,(course_name,r_no))
            conn.commit()
            
    elif choice==3:
                new_total_fees=int(input("Enter new Total Fees:"))
                r_no=int(input("Enter reg_no to update name:"))
                query="update students set total_fees =%s where reg_no=%s"
                cursor.execute(query,(new_total_fees,r_no))
                conn.commit()
                
    elif choice==4:
                r_no=int(input("Enter reg_no to update name:"))
                new_paid_fees=int(input("Enter new paid Fees:"))
                query="update students set paid_fees =%s where reg_no=%s"
                cursor.execute(query,(new_paid_fees,r_no))
                conn.commit()
    else:
        print("Enter Valid Choice")
    cursor.close()



#3.------delete Student----
def Delete_Student():
       conn=get_connection()
       cursor=conn.cursor()

       r_no=int(input("Enter Reg No To delete record:"))
       query="delete from students where reg_no=%s"
       cursor.execute(query,(r_no,))
       conn.commit()
       cursor.close()
#4.-----Display All Records
def display_records():
       conn=get_connection()
       cursor=conn.cursor(dictionary=True)

       cursor.execute("select * from students")
       records=cursor.fetchall()

       for i in records:
          for key, value in i.items():
              print(key, ":", value)
          print("----------------")
       conn.commit()
       cursor.close()

#5.-------Search Student by Reg No
def Search_ByID():
      conn=get_connection()
      cursor=conn.cursor(dictionary=True)

      r_no=int(input("Enter Reg_No:"))
      query="select * from students where reg_no=%s"
      cursor.execute(query,(r_no,))
      print(cursor.fetchall())
      conn.commit()
      cursor.close()

#6.------Display student by courses---
def Search_ByCourse():
      conn=get_connection()
      cursor=conn.cursor(dictionary=True)
      
      course_name=input("Enter course Name:")
      query="select * from students where course_name=%s"
      cursor.execute(query,(course_name,))
      records=cursor.fetchall()
      for i in records:
            for key, value in i.items():
                    print(key, ":", value)
            print("----------------")
            cursor.close()

#B. Fee Management and Analysis

#7.-----Total Revenue-----
def calculate_total_revenue():
      conn=get_connection()
      cursor=conn.cursor(dictionary=True)

     
      cursor.execute("select sum(paid_fees) as Total_Revenue from students")
      print(cursor.fetchone())
      cursor.close()

#8.-----calculate_pending_fees-----
def calculate_pending_fees():
      conn=get_connection()
      cursor=conn.cursor(dictionary=True)

     
      cursor.execute("select sum(total_fees-paid_fees) as Pending_Fees from students")
      print(cursor.fetchone())
      cursor.close()

#9-----count_total_students()----
def count_total_students():
      conn=get_connection()
      cursor=conn.cursor(dictionary=True)

     
      cursor.execute("select count(reg_no) as Total_Students from students")
      print(cursor.fetchone())
      cursor.close()

#10-----count_students_by_course()----
def count_students_by_course():
      conn=get_connection()
      cursor=conn.cursor()

     
      cursor.execute("select course_name,count(course_name) as Total_Students from students group by course_name")
      print(cursor.fetchall())
      cursor.close()

#11-----count_completed_students()------
def count_completed_students():
      conn=get_connection()
      cursor=conn.cursor()

     
      cursor.execute("select count(*) from students where paid_fees=total_fees")
      print(cursor.fetchall())
      cursor.close()


#12-----count_pending_students() ------
def count_pending_students():
      conn=get_connection()
      cursor=conn.cursor()
      
      cursor.execute("select count(*) from students where paid_fees!=total_fees")
      print(cursor.fetchall())

#13----display_pending_fees_status()------
def display_pending_fees_status():
      conn=get_connection()
      cursor=conn.cursor(dictionary=True)

     
      cursor.execute("select student_name,(total_fees-paid_fees) as pending from students where (total_fees!=paid_fees)")
      records=cursor.fetchall()
      for i in records:
        for key, value in i.items():
                print(key, ":", value)
        print("----------------")
      cursor.close()

#--------- Additional Analysis-------

#14.------display_course_revenue()--
def display_course_revenue():
      conn=get_connection()
      cursor=conn.cursor(dictionary=True)

     
      cursor.execute("select course_name,sum(paid_fees) as revenue_bycourse from students group by course_name")
      records=cursor.fetchall()
      for i in records:
          for key, value in i.items():
                print(key, ":", value)
          print("----------------")
      cursor.close()
#15.------display_top_fee_pending_students()--
def display_top_fee_pending_students():
      conn=get_connection()
      cursor=conn.cursor(dictionary=True)

     
      cursor.execute("select student_name,total_fees-Paid_fees as pending_fees from students  order by pending_fees  desc limit 5")
      records=cursor.fetchall()
      for i in records:
            for key, value in i.items():
                    print(key, ":", value)
            print("----------------")
      cursor.close()
#16.------display_top_fee_pending_students()--
def display_course_fee_summary():
      conn=get_connection()
      cursor=conn.cursor(dictionary=True)

     
      cursor.execute("select course_name,sum(total_fees) as Total_Fees,sum(paid_fees) as Collected_fees,sum(total_fees-paid_fees) as Pending_fees from students group by course_name")
      records=cursor.fetchall()
      for i in records:
            for key, value in i.items():
                          print(key, ":", value)
            print("----------------")

      cursor.close()
#---4. Create a Menu-Driven System---
print("======== STUDENT MANAGEMENT SYSTEM ==========")



while True:
      print("""
        1. Add Student
        2. Update Student
        3. Delete Student
        4. View All Students
        5. Search Student by Registration Number
        6. View Students by Course
        7. Calculate Total Revenue
        8. Calculate Total Pending Fees
        9. Count Total Students
        10. Course-wise Student Count
        11. Count Students with Completed Fees
        12. Count Students with Pending Fees
        13. Display Pending Fees Status
        14. Display Course-wise Revenue
        15. Display Students with Highest Pending Fees
        16. Display Course-wise Fee Summary
        0. Exit
""")
      choice=int(input("Enter Your Choice:"))

      if choice == 1:
            add_student()
      elif choice == 2:
        Update_Student()
      elif choice == 3:
              Delete_Student()
      elif choice == 4:
              display_records()
      elif choice == 5:
              Search_ByID()
      elif choice == 6:
              Search_ByCourse()
      elif choice == 7:
              calculate_total_revenue()
      elif choice == 8:
              calculate_pending_fees()
      elif choice == 9:
              count_total_students()
      elif choice == 10:
                count_students_by_course()
      elif choice == 11:
                count_completed_students()
      elif choice == 12:
                count_pending_students()
      elif choice == 13:
                display_pending_fees_status()
      elif choice == 14:
                display_course_revenue()
      elif choice == 15:
                display_top_fee_pending_students()
      elif choice == 16:
                display_course_fee_summary()
      else:
           print("Invalid choice! Please try again.")
            
