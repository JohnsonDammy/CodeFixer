import os

from flask import Flask, render_template, request
from dotenv import load_dotenv
from openai import OpenAI


# -----------------------------------
# LOAD API KEY
# -----------------------------------

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")


if api_key:
    print("✅ OpenAI API key loaded successfully!")
else:
    print("❌ OpenAI API key was NOT found.")


# -----------------------------------
# CREATE OPENAI CLIENT
# -----------------------------------

client = OpenAI(
    api_key=api_key
)


# -----------------------------------
# CREATE FLASK APP
# -----------------------------------

app = Flask(__name__)


# -----------------------------------
# AI FUNCTION
# -----------------------------------


def fix_code_with_ai(code, language):

    prompt = f"""
You are CodeFixer, an AI programming assistant.

The user has provided {language} code.

Your job is to:

1. Find all errors in the code.
2. Explain what is wrong in simple beginner-friendly language.
3. Mention line numbers when possible.
4. Correct the code.
5. Keep the original purpose of the code.
6. Do not unnecessarily rewrite working code.

You MUST return your answer using exactly this format:

---EXPLANATION---

Write the explanation here.

---FIXED_CODE---

Write only the corrected code here.

Do not put Markdown code fences around the fixed code.

Programming Language:
{language}

Broken Code:

{code}
"""

    response = client.responses.create(
        model="gpt-5.6-luna",
        input=prompt
    )

    result = response.output_text.strip()

    explanation = ""
    fixed_code = ""

    if "---FIXED_CODE---" in result:

        parts = result.split(
            "---FIXED_CODE---",
            1
        )

        explanation = parts[0]

        explanation = explanation.replace(
            "---EXPLANATION---",
            ""
        ).strip()

        fixed_code = parts[1].strip()

    else:

        explanation = (
            "CodeFixer analyzed the code, "
            "but the response format was unexpected."
        )

        fixed_code = result

    return explanation, fixed_code

# -----------------------------------
# HOME PAGE
# -----------------------------------

@app.route("/", methods=["GET", "POST"])
def home():

    original_code = ""
    fixed_code = ""
    explanation = ""
    message = ""
    language = "Python"


    if request.method == "POST":

        original_code = request.form.get(
            "code",
            ""
        )

        language = request.form.get(
            "language",
            "Python"
        )


        if original_code.strip():

            try:

                # Send the broken code to AI
                explanation,fixed_code = fix_code_with_ai(
                    original_code,
                    language
                )

                message = (
                    "✅ CodeFixer AI analyzed "
                    "and fixed your code."
                )

            except Exception as error:

                message = (
                    "❌ AI Error: "
                    + str(error)
                )

        else:

            message = (
                "Please paste some code first."
            )


    return render_template(
        "index.html",
        original_code=original_code,
        fixed_code=fixed_code,
        explanation=explanation,
        message=message,
        language=language
    )


# -----------------------------------
# START APPLICATION
# -----------------------------------

if __name__ == "__main__":

    app.run(
        debug=True
    )