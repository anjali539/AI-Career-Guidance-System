from flask import Flask, render_template,session, request,redirect
from flask_mysqldb import MySQL
from sklearn.tree import DecisionTreeClassifier
import numpy as np

app = Flask(__name__)
app.secret_key = "career_secret"

@app.route('/') 
def home(): 
    return render_template("index.html")

# MySQL configuration
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'anjali123'   # agar password hai to yaha likho
app.config['MYSQL_DB'] = 'career_db'

mysql = MySQL(app)
# -------- MACHINE LEARNING MODEL --------

X = [
[3,3,1,3],
[3,2,1,3],
[2,3,1,2],
[3,3,1,1],
[1,1,3,1],
[1,1,3,1],
[1,1,1,1]
]

y = [
"AI Engineer",
"Machine Learning Engineer",
"Data Scientist",
"Software Developer",
"Network Engineer",
"Cyber Security Analyst",
"Technical Support"
]

model = DecisionTreeClassifier()
model.fit(X,y)
course_data = {

"AI Engineer":[
"Machine Learning",
"Deep Learning",
"TensorFlow",
"Python for AI"
],

"Data Scientist":[
"Statistics",
"Machine Learning",
"Data Analysis",
"Pandas and NumPy"
],

"Software Developer":[
"Data Structures",
"Algorithms",
"Web Development",
"System Design"
]

}

company_data = {

"AI Engineer":[
"Google",
"Microsoft",
"Amazon",
"NVIDIA"
],

"Data Scientist":[
"Netflix",
"Meta",
"Amazon",
"IBM"
],

"Software Developer":[
"TCS",
"Infosys",
"Wipro",
"Accenture"
]

}

roadmap_data = {

"AI Engineer":[
"Learn Python",
"Learn Mathematics for AI",
"Study Machine Learning",
"Study Deep Learning",
"Build AI Projects"
],

"Data Scientist":[
"Learn Python",
"Learn Statistics",
"Learn Data Analysis",
"Learn Machine Learning",
"Work on Data Projects"
]

}

#@app.route('/')
#def home():
    #return "Home Page"

@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO users(username,password) VALUES(%s,%s)", (username,password))
        mysql.connection.commit()
        cur.close()

        return "Registration Successful"

    return render_template('register.html')

@app.route('/login', methods=['GET','POST'])
def login():
     if request.method == 'POST':

        username = request.form.get('username')
        password = request.form.get('password')

        cur = mysql.connection.cursor()

        cur.execute(
            "SELECT * FROM users WHERE username=%s AND password=%s",
            (username, password)
        )

        user = cur.fetchone()

        cur.close()

        if user:
            session['username'] = username
            return redirect('/main')
        else:
            return "Invalid username or password"
        
     return render_template("login.html")

@app.route('/main')
def main(): 
    return render_template("main.html", username=session.get('username'))

@app.route('/test')
def test():
    return render_template("test.html")

@app.route('/predict', methods=['POST'])
def predict():

    db_skill = request.form['db']
    prog_skill = request.form['programming']
    net_skill = request.form['network']
    ai_skill = request.form['ai']


    # Convert skill level to score
    skill_map = {
        "Beginner":1,
        "Intermediate":2,
        "Advanced":3
    }

    db_score = skill_map.get(db_skill,1)
    prog_score = skill_map.get(prog_skill,1)
    net_score = skill_map.get(net_skill,1)
    ai_score = skill_map.get(ai_skill,1)


    total = db_score + prog_score + net_score + ai_score


    # Simple career prediction logic
    data = np.array([[db_score, prog_score, net_score, ai_score]])

    prediction = model.predict(data)

    career = prediction[0]
    learning = course_data.get(career, ["Basic IT Skills"])
    companies = company_data.get(career, ["Various IT Companies"])
    roadmap = roadmap_data.get(career, ["Learn basic programming"])
    # Learning recommendation
    career1 = career
    career2 = "Related IT Career"
    career3 = "Another IT Career"


    return render_template(
        "result.html",
        c1=career1,
        c2=career2,
        c3=career3,
        learning=learning,
        companies=companies,
        roadmap=roadmap
    )


# ---------------- LOGOUT ----------------
@app.route('/logout')
def logout():

    session.pop('username',None)

    return redirect('/login')

@app.route('/knowledge')
def knowledge():
    return render_template("knowledge.html")

if __name__ == '__main__':
    app.run(debug=True)