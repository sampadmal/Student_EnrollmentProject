import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sampad@2003",
    database="course_db"
)

cursor = db.cursor()