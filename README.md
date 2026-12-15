# Letter

Thank-you notes for one club. Type a recipient, your name, and the note. Letter sets it as a card.

Flask and Jinja templates. No database.

## Features

- Compose a short note
- Two recent example notes
- Health check at `/health`

## Run locally

Python 3.11+.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://localhost:3000.

## Run with Docker

```bash
docker compose up --build
```

The app listens on port 3000.

## Project layout

```
app.py                 Routes and the note layout
templates/home.html    Form and recent notes
static/style.css
test_app.py            Rendering regression tests
```

## Architecture and security write-up

```text
Browser form ──POST /──> Flask validation and escaping ──> Jinja card layout
     │                                                    │
     └────────────── rendered HTML response <─────────────┘
                      ▲
                      └── hard-coded example notes
```

The app has no database. Example notes are hard-coded in `app.py`. A composed
note is read from the POST request, checked for required fields, and rendered
into the card with the recipient, sender, and note. It is returned in the
response; it is not saved. `/health` returns a simple health status.

The defect was in how a submitted note reached the card: the note was inserted
into Jinja template source before that source was compiled. A note containing
Jinja template syntax could therefore be interpreted by the server instead
of shown as text. The fix keeps the template source fixed and passes the note
as an escaped value. A normal note still appears in the card, while template
syntax and markup in a note remain text.

The regression tests cover ordinary card rendering and verify note content is
not interpreted as template source.

## Assignment notes

Host this somewhere your classmates and instructor can reach. Walk the running app until you can explain:

- what is stored versus what is rendered
- which fields become part of the card
- how the example notes differ from a note you just set
- what `app.py` does with the note before it is shown

Then look for a security defect in the running system, document how to trigger it, and patch it without breaking a normal note. Submit the hosted URL, a short architecture sketch, the writeup, and the patched repo.
