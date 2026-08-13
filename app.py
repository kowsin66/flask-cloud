from flask import Flask
app=Flask(_name_)
@app.route('/')
def home():
      return"<h1>Hello from Cloud!</h><p>Deployed on Render</p>"
@app.route('/status')
def status ():
    return{
     "status":"running",
     "server":"Render"
}
if name=="_main_":
app.run(host="0.0.0.0",post=5000)