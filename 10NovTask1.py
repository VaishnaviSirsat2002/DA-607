
from mysql import connector 

conn= connector.connect(
    user='root',
    password='root',
    host='localhost',
    port=3306,
    database='student_db'
    )

cursor=conn.cursor(dictionary=True)

query="select * from students"
cursor.execute(query)
all_records=cursor.fetchall()


try:
    for record in all_records:
        if record['course_name'] == 'Python':
                query2="insert into python_addmission values (%s,%s,%s,%s,%s)"
                value=tuple(record.values())
                cursor.execute(query2,value)
               
except connector.errors.IntegrityError: 
          print("Something went wrong")             

conn.commit()          
cursor.close()




     