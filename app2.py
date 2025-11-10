from flask import Flask,render_template
app = Flask(__name__)
@app.route('/')
@app.route('/index')
def index():
    return render_template("index.html")

if __name__ =='__main__': # to check the __name__ is main function
   app.run(debug=True)
