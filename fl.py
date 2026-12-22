from flask import *

app = Flask('admit')

@app.route("/news")
def home_page():
    return render_template("news.html")