from flask import Flask, render_template, request

app = Flask(__name__)

# Hyperoperation function
def hyper(x, y, n):
    if n == 0:
        return y + 1
    elif n == 1:
        return x + y
    elif n == 2:
        return x * y
    elif n == 3:
        return x ** y
    elif y == 0:
        return 1
    else:
        return hyper(x, hyper(x, y-1, n), n-1)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        try:
            x = int(request.form["x"])
            y = int(request.form["y"])
            op = int(request.form["operation"])
            result = hyper(x, y, op)
        except Exception as e:
            result = f"Error: {e}"
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)