import os
from flask import Flask, render_template, request, redirect, url_for
from dotenv import load_dotenv
from flask_mysqldb import MySQL

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Configure MySQL from environment variables
app.config['MYSQL_HOST'] = os.environ.get('MYSQL_HOST', 'localhost')
app.config['MYSQL_USER'] = os.environ.get('MYSQL_USER', 'root')
app.config['MYSQL_PASSWORD'] = os.environ.get('MYSQL_PASSWORD', '#W15w2020#')
app.config['MYSQL_DB'] = os.environ.get('MYSQL_DB', 'college')

# Initialize MySQL
mysql = MySQL(app)

# Create 'messages' table if it doesn't exist
with app.app_context():
    cur = mysql.connection.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INT AUTO_INCREMENT PRIMARY KEY,
            message TEXT NOT NULL
        )
    ''')
    mysql.connection.commit()
    cur.close()

@app.route('/')
def hello():
    cur = mysql.connection.cursor()
    cur.execute('SELECT message FROM messages')
    posts = cur.fetchall()  # This returns a list of tuples
    cur.close()

    # Check if any messages exist
    if len(posts) > 0:
        return render_template('index.html', posts=posts)
    else:
        return render_template('nomessage.html')

@app.route('/submit', methods=['POST'])
def submit():
    new_message = request.form.get('new_message')

    if not new_message or new_message.strip() == "":
        # Ignore empty messages
        return redirect(url_for('hello'))

    cur = mysql.connection.cursor()
    cur.execute('INSERT INTO messages (message) VALUES (%s)', [new_message])
    mysql.connection.commit()
    cur.close()

    return redirect(url_for('hello'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=2000, debug=True)
