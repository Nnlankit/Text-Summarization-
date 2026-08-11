from flask import Flask, render_template, request

from main import chain


# ============================================================
# FLASK APPLICATION
# ============================================================

app = Flask(__name__)


# ============================================================
# HOME ROUTE
# ============================================================

@app.route("/", methods=["GET", "POST"])
def index():

    result = None
    text = ""
    error = None

    if request.method == "POST":

        text = request.form.get("text", "")

        # ----------------------------------------------------
        # Validate Input
        # ----------------------------------------------------

        if not text.strip():

            error = "Please enter some text before generating a summary."

        else:

            try:

                # ------------------------------------------------
                # Run LangChain + Ollama
                # ------------------------------------------------

                result = chain.invoke({
                    "input": text
                })

            except Exception as e:

                error = (
                    "Unable to generate the summary. "
                    "Make sure Ollama is running and the model is available."
                )

                print("ERROR:", e)

    return render_template(
        "index.html",
        result=result,
        text=text,
        error=error
    )


# ============================================================
# RUN FLASK
# ============================================================

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )