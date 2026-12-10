# import flast module
from flask import Flask
from threading import Thread
# instance of flask application
app = Flask(__name__)


# home route that returns below text when root url is accessed
@app.route("/")
def home1():
  return open("home.txt","r").read()


@app.route("/command/<switch>")
def home2(switch):
  open("home.txt","w").write(f'{switch}')
  return f"<p>Swithced to {switch} !</p>"

def run():
  if __name__ == '__main__':
    app.run()

def keep_alive():
  server = Thread(target=run)
  server.start()

keep_alive()