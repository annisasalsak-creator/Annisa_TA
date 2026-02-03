from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username == 'admin' and password == 'admin123':
            return redirect(url_for('Dashbord'))
        else:
            error = "Username atau password salah"

    return render_template('login.html', error=error)

@app.route('/Dashbord')
def Dashbord():
    return render_template('Dashbord.html')

if __name__ == '__main__':
    app.run(debug=True)
