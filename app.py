from flask import Flask

app = Flask(__name__) #for the flask class i create a variable called app
#I storing that small flask web application in a varible claled app

@app.route('/') # hmoe page
@app.route('/index')
def index():
    return '<h1> Tutor Joes </h1> <p> Learn more be smart</p>' #this is the main module when opening it

@app.route('/contact')
def contact():
    return '<h3> Contact us through 9999933444</h3>'
#dynamic routing
@app.route('/users/<name>')
def users(name):
    return "<h3>Welcome {}</h3>".format(name.upper())

if __name__ =='__main__': # to check the __name__ is main function
   app.run(debug=True)

