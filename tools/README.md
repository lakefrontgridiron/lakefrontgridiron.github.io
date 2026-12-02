# Builder

`bears_builder.py` (v8.0) builds the Lakefront Gridiron site and the email from one content file.

    python3 tools/bears_builder.py content.json logos out [last_issue.json]

It writes `out/index.html`, `out/archive/DATE.html`, `out/data/latest.json`, `out/email_short.html` (Gmail draft copy) and `out/email_kit.html` (Kit broadcast copy). Copy `index.html`, the new archive page and `data/latest.json` into the repo root to publish.
