# ==============================
# IMPORTS
# ==============================
from flask import Flask, render_template, request

# Create Flask app
app = Flask(__name__)

# ==============================
# ROUTE FOR HOME PAGE
# ==============================
@app.route("/", methods=["GET", "POST"])
def home():
    # Store the current expression
    expression = ""
    result = ""

    if request.method == "POST":
        # Get button pressed
        button = request.form["button"]

        # Handle special buttons
        if button == "C":
            expression = ""
            result = ""
        elif button == "=":
            # Evaluate expression safely
            try:
                result = str(eval(request.form["expression"]))
                expression = result
            except Exception:
                result = "Error"
                expression = ""
        else:
            # Continue building the expression
            expression = request.form["expression"] + button

    return render_template("index.html", expression=expression, result=result)


# ==============================
# RUN SERVER
# ==============================
if __name__ == "__main__":
    app.run(debug=True)
