# Flask

from Flask import Flask

my app = Flask(__name__)

@my app.route('/')
def home():
    return "Hello, Flask!"

    if __name__ == '__main__':
   my app.run()