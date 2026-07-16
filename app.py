from flask import Flask, render_template, request, redirect, flash

app = Flask(__name__)
app.secret_key = "supersecretkey"

gifts = []


@app.route("/", methods=["GET", "POST"])
def index():
    result = None


    if request.method == "POST":
        new_gift = request.form.get("gift", "").strip()

        if new_gift == "":
            flash("Порожній подарунок не можна додати!")
        else:
            gifts.append(new_gift)
            flash("Подарунок додано!")
        return redirect("/")


    search_query = request.args.get("search")
    if search_query:
        if search_query in gifts:
            result = "Такий подарунок вже є у списку"
        else:
            result = "Такого подарунка ще немає у списку"

    return render_template("index.html", gifts=gifts, result=result)


if __name__ == "__main__":
    app.run(debug=True)
