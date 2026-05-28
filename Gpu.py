import splite3

db = splite3.connect('gpu.db')
cursor = db.cursor()
sql = "SELECT * FROM gpu"
cursor.execute(sql)
results = cursor.fetchall()
print(results)
db.close()