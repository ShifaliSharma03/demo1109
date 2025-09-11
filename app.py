from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Needed for session

@app.route('/', methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        session['name'] = request.form['name']
        session['email'] = request.form['email']
        return redirect(url_for('display'))
    return render_template('form.html')

@app.route('/display')
def display():
    name = session.get('name')
    email = session.get('email')
    return render_template('display.html', name=name, email=email)

if __name__ == '__main__':
    app.run(debug=True)
