from flask import Flask, render_template
app = Flask(__name__)
@app.route('/')
def home():
    # render_template automatically looks in  the /templates
    return render_template('index.html', title='Home Page')
if __name__ == '__main__':
    #local development server
    app.run(host='127.0.0.1', port=8080, debug=True)