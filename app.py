from flask import *
import pymysql
# create a flask application and give it an name
app = Flask(__name__) 



# below is the signup route
@app.route("/api/signup", methods = ["POST"])
def signup():
    if request.method=="POST":
        # extract details entered on the form
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        phone = request.form ["phone"]

        # by use of the print function lets print all those details sent with the upcoming request
        # print(username, email , password,phone)

        # establish a connection between  flask/python and mysql
        connection = pymysql.connect(host="localhost", user="root", password="",database="sokogarden")

        # create a cirsor to execute the sql queries 
        cursor = connection.cursor()

        # structure an sql to insert  
        # the %s is a placeholder -> A place holder it stands in places of actual values i.e. we shall replace later on
        sql = "INSERT INTO users(username,email,phone,password) VALUES(%s,%s,%s,%s)"

        # create a tuple will hold all the data gotten from the form
        data = (username, email , phone , password)

        # by use of the cursor, execute the sql as you replace the placeholder with the actual values
        cursor.execute(sql,data)

        # commit the changes to the database
        connection.commit()
        return jsonify({"message":" User registered successfully."})
    

    # below is the login route 

@app.route("/api/login", methods=["POST"])
def login():
    
    if request.method == "POST":
      email = request.form["email"]
      password = request.form["password"]

    #   establish a connection to the database 
    connection = pymysql.connect(host="localhost", user="root", password="",database="sokogarden")
    # create a cursor
    cursor = connection.cursor()
    

    # srtucture an sql query that will check the email and the password are correct
    sql = "SELECT * FROM users WHERE email = %s AND password = %s"

    # put the data  received from the form into a tuple
    data = (email,password)

    # by use of the cursor execute the sql 
    cursor.execute(sql,data) 

    # check whether there are rows returned and store the same on a variable
    count = cursor.rowcount
    # print(count)

    # if there are records returned it mean the password and the email are correct otherwise it means they are wrong 
    if count == 0:
        return jsonify({"message":"login failed"})
    else:
        # there must be a user so we create a variable that will hold detals of the user fetched from the database 
        user=cursor.fetchone()
        return jsonify({"message":"user login successfully","user":user}) 
        
    




    



















# run the application
app.run(debug=True)
