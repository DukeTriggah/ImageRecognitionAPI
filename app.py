from flask import Flask, render_template

# Create the app
app = Flask(__name__)

# Define a route
@app.route('/')
def home():
    return render_template('index.html', title='Home Page')

@app.route("/about")
def about():
    return "This is the about page"


# Run the app
if __name__ == "__main__":
    app.run(debug=True)