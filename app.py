from flask import Flask, render_template, request
from inference_engine import forward_chaining, get_all_gejala, get_rule_count, get_gejala_count, get_kerusakan_count

app = Flask(__name__)

CONFIDENCE_MAP = {
    "yakin": 1.0,
    "cukup": 0.7,
    "ragu": 0.4,
}


@app.route("/", methods=["GET", "POST"])
def index():
    all_gejala = get_all_gejala()
    results = None
    selected = []
    cf_values = {}

    if request.method == "POST":
        selected = request.form.getlist("gejala")
        for g in selected:
            val = request.form.get(f"cf_{g}", "yakin")
            cf_values[g] = CONFIDENCE_MAP.get(val, 1.0)

        if selected:
            results = forward_chaining(selected, cf_values)

    return render_template(
        "index.html",
        gejala=all_gejala,
        results=results,
        selected=selected,
        cf_values=cf_values,
        rule_count=get_rule_count(),
        gejala_count=get_gejala_count(),
        kerusakan_count=get_kerusakan_count(),
    )


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
