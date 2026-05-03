from flask import Flask
app=Flask(__name__)
@app.route("/about")
def home():
    return """
    <h1>uttam kumar pandey</h1>
    <h2>school</h2>
    <h3>10th</h3>
    <h4>St.paul sasaram </h4>
    <h3>12th</h3>
    <h4>eden international school(Bhilwara)  =64  </h4>
    <h2>Skill</h2>
    <ul>
    <h3>c programing language</h3>
    <h3>c++ programing language</h3>
    <h3>python programing language(intermidiate)</h3>
    <h3>Data structure (intermidiate)</h3>
    </ul>
    """
@app.route("/")
def about():
    return """
    <link href="https://share.google/images/ycyxEcB3kqG3lyK1Q"
    rel="hulala"/>
    """
@app.route("/hobby")
def hoby():
    return """
    <h1>Hobby</h1>
    <ul>
    <h3>Explore new things</h3>
    <h3>reading intresting books </h3>
    <h3>playing some games</h3>
    <h3>Eating delisious food</h3>
    </ul>
    """

if __name__=="__main__":
    app.run(debug=True)



