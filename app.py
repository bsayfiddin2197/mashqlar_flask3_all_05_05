from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return f"HOME:\b /name, /age, /city, /school, /course, /color, /food, /hobby"



@app.route("/name")
def name():
    return f"mening ismim kamoljonb"

@app.route("/age")
def age():
    return f"yoshim 25 da"

@app.route("/city")
def city():
    return f"Toshkentda yashayman"


@app.route("/school")
def school():
    return f"men universitetda o\'qiyman"

@app.route("/course")
def course():
    return f"python kursida oqiyman"


@app.route("/color")
def color():
    return f"meni sevimli rangim (   )"


@app.route("/food")
def food():
    return f"sevimli ovqatim OSH"

@app.route("/hobby")
def hobby():
    return f"hobbiyim fudbol"


if __name__ == "__main__":
    app.run(debug=True)
