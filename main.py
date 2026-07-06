from flask import Flask, render_template
app = Flask(__name__,template_folder="htmlpage")
countr =0

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/inc')
def inc():
    global countr
    countr +=1
    return render_template('index.html',count=countr)

@app.route('/dec')
def dec():
    global countr
    countr -=1
    return render_template('index.html',count=countr)

@app.route('/reset')
def reset():
    global countr
    countr =0
    return render_template('index.html',count=countr)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8000, debug=True)
 