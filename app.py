from flask import Flask,render_template,redirect,request
from main import get_readme
app = Flask(__name__)



@app.route("/",methods=["POST","GET"])
def home():
    if request.method == "POST":
        name = request.form.get("name")
        tech_stack = request.form.get("stack")
        key_features = request.form.get("key")
        

        readme = get_readme(name,tech_stack,key_features)

        return render_template("home.html",readme = readme)
    return render_template("home.html")

app.run(debug=True)
