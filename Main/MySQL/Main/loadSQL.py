import mysql.connector

connection = mysql.connector.connect(
    host = 'localhost',
    port = '3306',
    # TODO: 请替换为您的数据库用户名
    user = 'your_db_username',
    # TODO: 请替换为您的数据库密码
    password = 'your_db_password'
)

cursor = connection.cursor()

cursor.execute('SHOW DATABASES;')
records = cursor.fetchall()
print(records)