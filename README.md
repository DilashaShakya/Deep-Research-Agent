# Deep Research

Deep Research takes a question, looks it up on the web, and writes a report for you.

You type a topic. The app plans a few searches, reads the results, writes a report, and emails it to you.

## Demo

Watch the demo video: [deep-research-demo.mp4](https://github.com/DilashaShakya/Deep-Research-Agent/raw/main/demo/deep-research-demo.mp4)

## How it works

1. You enter a question and click Investigate.
2. The app plans a set of web searches.
3. It runs those searches and collects short summaries.
4. It writes a full report from those summaries.
5. It emails the report, then shows the report on the page.

While it runs, the page shows short status updates. The example questions hide after you start.

## Setup

You need Python 3.10 or newer and an OpenAI API key.

1. Install the packages:

```bash
pip install -r requirements.txt
```

2. Create a `.env` file in this folder:

```bash
OPENAI_API_KEY=your_openai_api_key
EMAIL_ADDRESS=your_email@example.com
EMAIL_SMTP_SERVER=smtp.example.com
EMAIL_APP_PASSWORD=your_email_app_password
```

Email is on by default. The report is sent to the same address in `EMAIL_ADDRESS`.

If you want a phone notification instead of email, add this to `.env`:

```bash
USE_EMAIL=false
PUSHOVER_USER=your_pushover_user
PUSHOVER_TOKEN=your_pushover_token
```

## Run

```bash
python app.py
```

Open the local link shown in the terminal. Enter a question, or pick an example, then click Investigate.

## Notes

- Keep your `.env` file private. Do not commit it.
- A run can take a few minutes because the app searches the web and writes a long report.
- You can change the model with `DEFAULT_MODEL_NAME` and the number of searches with `HOW_MANY_SEARCHES`.
