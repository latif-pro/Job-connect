from flask import  Flask
app = Flask(__name__)

@app.route('/')
def home():
   return"""
        <style>
          h1{font-size:30px;color:gold;text-align:center}
          p{font-size:50;color:black;text-align:center}
         body{background-color:white;}
         button{background-color:blue;color:white;width:50px}
        </style>
       <body>
         <h1>WELCOME TO THE SOURCE OF MONEY</h1>
           <p>This is where job seekers join job creators<p>
         <p>join for free</p>
       <p>Here you will find people who seek for jobs and people who seek for workers</p
       <a href="/join"><button><join us></button></a>
       </body>
        """
@app.route('/join')
def join_us():
    return"""
        <style>
          h1{color:white;background-color:blue;font-size:60px;}
          p{color:white;background-color:black;font-size:60px;}
         body{background-color:black;color:white}
        </style>
       <h1>JOIN US</h1>
       <p>who are you</p>
       <p>Are you intrested in us</p>
       <br><br>
       <p>for more information</p>
       <p>Tell|0754118651
              |0763408746</p>
        <br><br>
       <a href="/">Go back home</a>
          
        """
if __name__=='__main__':
    app.run(host='0.0.0.0',port=5000)

 
