from flask import Flask, render_template, request
import random

app = Flask(__name__)

# Generate a random number
secret_number = random.randint(1, 10)

@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    global secret_number
    
    if request.method == "POST":
        guess = int(request.form["guess"])
        
        if guess == secret_number:
            message = "🎉 Correct! You guessed the number!"
            secret_number = random.randint(1, 10)  # Reset game
        elif guess < secret_number:
            message = "Too low! Try again."
        else:
            message = "Too high! Try again."

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)
