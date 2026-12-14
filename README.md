# Lucky 101 — Roulette number game

A small Flask web application based on the supplied Python program. It supports up to four players, number picks from 0–100, individual bet entries, a random draw, and a results screen.

## Run on your computer

You need Python 3.10 or newer.

```bash
python -m venv .venv
```

Activate the virtual environment:

- Windows PowerShell: `.venv\Scripts\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install packages:

```bash
pip install -r requirements.txt
```

Start the app:

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Publish it online with Render

1. Create a GitHub repository and upload the contents of this folder.
2. In Render, create a new **Web Service** and connect that repository.
3. Use these settings:
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:app`
4. Deploy. Render will assign a public URL to the app.

## Notes

- The original number range and payout calculation are preserved.
- The original program says “up to four players”; this web version supports four players.
- The app is a game simulation. It does not collect payments, move money, or connect to a wallet.
- The app uses Google Fonts when an internet connection is available; system serif and sans-serif fonts are used as fallbacks.
