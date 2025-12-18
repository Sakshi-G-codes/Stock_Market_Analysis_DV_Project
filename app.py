import os
from flask import Flask, render_template, send_from_directory, Response


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUTS_DIR = os.path.join(BASE_DIR, "outputs")

# Serve the generated chart files under /outputs/... (Plotly HTML and PNGs)
app = Flask(__name__, static_folder="outputs", static_url_path="/outputs")


@app.route("/")
def index():
    # Files expected from dashboard_viz.py
    context = {
        "plotly_line": "plotly_price_trends.html",
        "avg_volume_bar": "avg_volume_bar.png",
        "market_cap_pie_html": "market_cap_pie.html",  # may be PNG if Plotly missing
        "market_cap_pie_png": "market_cap_pie.png",
        "returns_heatmap": "returns_correlation_heatmap.png",
    }
    # Decide which market cap file exists
    pie_html_path = os.path.join(OUTPUTS_DIR, context["market_cap_pie_html"])
    pie_png_path = os.path.join(OUTPUTS_DIR, context["market_cap_pie_png"])
    if os.path.isfile(pie_html_path):
        context["market_cap_embed"] = f"/outputs/{context['market_cap_pie_html']}"
        context["market_cap_is_html"] = True
    elif os.path.isfile(pie_png_path):
        context["market_cap_embed"] = f"/outputs/{context['market_cap_pie_png']}"
        context["market_cap_is_html"] = False
    else:
        context["market_cap_embed"] = None
        context["market_cap_is_html"] = False
    return render_template("index.html", **context)


@app.route("/d3")
def d3_example():
    # Serve the standalone D3 example file
    d3_path = os.path.join(BASE_DIR, "d3_example.html")
    if not os.path.isfile(d3_path):
        return Response("D3 example not found.", status=404)
    with open(d3_path, "r", encoding="utf-8") as f:
        html = f.read()
    return Response(html, mimetype="text/html")


@app.route("/outputs/<path:filename>")
def outputs(filename: str):
    # Explicit route to serve files from outputs directory
    return send_from_directory(OUTPUTS_DIR, filename)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)


