
import mysql.connector
from flask import Flask, jsonify
from flask_cors import CORS


app = Flask(__name__)
cors = CORS(app, resources= {r"/api/*": {"origins": "http://localhost:5173"}})

mydb = mysql.connector.connect(
    host="127.0.0.1",
    user = "root",
    password="MyPassword",
    database="dictionary",
    use_pure = True
)

mycursor = mydb.cursor()

mycursor.execute("select * from word")

result = mycursor.fetchall()

items = [dict(zip([key[0] for key in mycursor.description], row)) for row in result]



@app.route("/api/words", methods=['GET'])
def words():

    mydb = mysql.connector.connect(
    host="127.0.0.1",
    user = "root",
    password="Ehhtoo165154!",
    database="dictionary",
    use_pure = True
)

    mycursor = mydb.cursor()

    mycursor.execute("select * from word")

    result = mycursor.fetchall()

    items = [dict(zip([key[0] for key in mycursor.description], row)) for row in result]


    return jsonify({'items' : items})


if __name__ == "__main__":
    app.run(debug=True, port=8080)