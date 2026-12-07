# CodeFixer AI

A Flask web app that sends broken code to OpenAI, explains the problems in beginner-friendly language, and displays suggested corrections beside the original code.

Built by [JohnsonDammy](https://github.com/JohnsonDammy).

## Screenshot

![CodeFixer AI showing JavaScript input and the side-by-side fixed code panel](docs/codefixer-screenshot.png)

The screenshot shows the interface before a successful AI response. Generating corrections requires an API key with available API credits.

## Features

- Paste code and choose its programming language.
- View original and corrected code side by side.
- Read an explanation of the errors, with line numbers when available.
- Choose Python, PHP, Laravel, JavaScript, TypeScript, HTML, CSS, SQL, Java, C#, or C++.
- See request errors on the page if the AI service cannot respond.

## Built with

Python, Flask, the OpenAI Python SDK (Responses API), python-dotenv, HTML, and CSS.

## Run locally

Install Python 3.10 or later and Git. You will also need an OpenAI API key, available API credits, and access to the model configured in `app.py`.

```bash
git clone https://github.com/JohnsonDammy/CodeFixer.git
cd CodeFixer
python -m venv venv
```

Activate the virtual environment on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Or on macOS / Linux:

```bash
source venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env`, then replace the placeholder with your own key:

```dotenv
OPENAI_API_KEY=your_openai_api_key_here
```

Keep `.env` private. It is excluded from Git along with the virtual environment.

Start the app:

```bash
python -X utf8 app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000), paste code, select a language, and click **Fix My Code**. The UTF-8 option allows the app's startup symbols to print on Windows terminals.

## API configuration

The model is currently set to `gpt-5.6-luna` in `app.py` and `test_ai.py`. If your API project cannot access that model, replace it with a Responses-compatible model available to your project.

To make a separate live API test request:

```bash
python -X utf8 test_ai.py
```

This sends a request to OpenAI and uses API credits. It is a manual integration check, not an automated test suite.

## Troubleshooting and current limitations

- **Empty Fixed Code box:** check the error below the editors. A failed API request leaves the output empty.
- **`credit_balance_exhausted` / `insufficient_quota`:** check the API organization's billing and available credits. Creating another key in the same organization does not add credits.
- **Missing API key:** check that `.env` contains `OPENAI_API_KEY`, then restart the app.
- **File selection:** the interface includes a file picker, but the backend does not yet read uploaded files. Paste code into the editor for now.
- AI suggestions need review and testing. The app displays corrections; it does not execute or validate them.
- The app starts Flask's development server with debug mode enabled. Use it locally; production hosting needs a production server and debug mode disabled.

## Project structure

```text
CodeFixer/
|-- app.py                     # Flask routes and AI request handling
|-- test_ai.py                 # Manual API smoke test
|-- requirements.txt           # Python dependencies
|-- .env.example               # API configuration template
|-- .gitignore                 # Keeps local secrets and generated files out of Git
|-- templates/
|   `-- index.html             # Main page
|-- static/
|   `-- style.css              # Styling
`-- docs/
    `-- codefixer-screenshot.png
```
