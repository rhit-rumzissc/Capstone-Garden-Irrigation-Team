import flask
import threading

app = flask.Flask(__name__, static_url_path="", static_folder="public")

serial_lock = threading.Lock()


@app.route("/")
def naked_domain_route():
    return flask.redirect("/index.html")

if __name__ == "__main__":
    print("Running flask!")
    app.run(host="0.0.0.0", port=8080, debug=True, use_reloader=True)