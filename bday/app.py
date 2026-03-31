from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/choice')
def choice():
    return render_template('choice.html')

@app.route('/birthday')
def birthday():
    return render_template('birthday.html')

@app.route('/love')
def love():
    return render_template('love.html')

@app.route('/cake')
def cake():
    return render_template('cake.html')

if __name__ == '__main__':
    app.run(debug=True)
