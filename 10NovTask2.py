from mysql import connector 

conn= connector.connect(
    user='root',
    password='root',
    host='localhost',
    port=3306,
    database='student_db'
    )

cursor=conn.cursor(dictionary=True)

cursor.execute("select * from students")
all_records=cursor.fetchall()


for record in all_records:
    course=record['course_name']

    if course =='Python':
        query="insert into python_addmission values (%s,%s,%s,%s,%s)"
        value=tuple(record.values())
        cursor.execute(query,value)

    elif course =='Data Analytics':
         query="insert into data_anlytics_addmission values (%s,%s,%s,%s,%s)"
         value=tuple(record.values())
         cursor.execute(query,value)

    elif course =='Power BI':
        query="insert into  Power_Bi_addmission values (%s,%s,%s,%s,%s)"
        value=tuple(record.values())
        cursor.execute(query,value)

    elif course =='Data Science':
        query="insert into  Data_Science_addmission values (%s,%s,%s,%s,%s)"
        value=tuple(record.values())
        cursor.execute(query,value)

    else:
           print("something wrong")
           
conn.commit()