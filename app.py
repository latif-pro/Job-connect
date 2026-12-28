from flask import Flask, request, redirect, session
app = Flask(__name__)
app.secret_key = "jobconnect123"
users = {}
STYLE = """<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body{background:black;color:white;font-family:Arial;text-align:center;padding:25px;margin:0}
h1{font-size:34px;color: gold}
p{font-size:19px}
button{background:green;color:white;padding:16px 30px;border:0;border-radius:10px;font-size:20px;margin:8px;width:85%;max-width:340px}
input,select{padding:16px;width:85%;max-width:340px;margin:10px;border-radius:10px;font-size:18px;box-sizing:border-box}
a{color:lightgreen}
</style>"""
@app.route('/')
def home():
    return STYLE+"""
    <h1>WELCOME TO THE SOURCE OF MONEY</h1>
    <p>By latif kayanja|0754118651</p>
    <p>This is where job seekers join for free</p>
    <p>Here you will find people who need workers</p>
    <a href="/register"><button>Register</button></a>
    <a href="/login"><button>Login</button></a>
    """
@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email'].lower()
        password = request.form['password']
        role = request.form['role']
        if email in users:
            return STYLE + "<h2>Email already registered</h2><a href='/login'>Login</a>"
        users[email] = {'name':name,'password':password,'role':role}
        session['email'] = email
        return redirect('/dashboard')
    return STYLE + """
    <h1>REGISTER</h1>
    <form method="POST">
    <input name="name" placeholder="Your name" required><br>
    <input name="email" type="email" placeholder="Email" required><br>
    <input name="password" type="password" placeholder="Password" required><br>
    <select name="role">
      <option>Job Seeker</option>
      <option>Employer</option>
    </select><br>
    <button>Create Account</button>
    </form>
    <p>Already have account? <a href="/login">Login</a></p>
    """

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form['email'].lower()
        password = request.form['password']
        user = users.get(email)
        if user and user['password'] == password:
            session['email'] = email
            return redirect('/dashboard')
        return STYLE + "<h2>Wrong email or password</h2><a href='/login'>Try again</a>"
    return STYLE + """
    <h1>LOGIN</h1>
    <form method="POST">
    <input name="email" type="email" placeholder="Email" required><br>
    <input name="password" type="password" placeholder="Password" required><br>
    <button>Login</button>
    </form>
    <p>No account? <a href="/register">Register</a></p>
    """

@app.route('/dashboard')
def dashboard():
    email = session.get('email')
    if not email or email not in users:
        return redirect('/login')
    user = users[email]
    return STYLE + f"""
    <h1>Welcome {user['name']}!</h1>
    <p>You are logged in as: {user['role']}</p>
    <p>Email: {email}</p>
    <a href="/logout"><button>Logout</button></a>
    """

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')
    @app.route("/salon")
def salon():
    return STYLE + """
    <div class=card>
    <h1>💇‍♀️ Glow Beauty Salon</h1>
    <p>Kampala | Open Mon-Sat 8am-9pm</p>
    <h2>Services</h2>
    <p>Braids - 30,000 UGX</p>
    <p>Makeup - 50,000 UGX</p>
    <p>Nails - 20,000 UGX</p>
    <a href="https://wa.me/256700000000"><button>Book on WhatsApp</button></a>
    </div>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
