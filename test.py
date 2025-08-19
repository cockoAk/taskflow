import pymysql

try:
    conn = pymysql.connect(
        host='127.0.0.1',
        port=3307,
        user='root',
        password='12345',
        database='taskflow'
    )
    print("Conexión exitosa")
except Exception as e:
    print("Error de conexión:", e)