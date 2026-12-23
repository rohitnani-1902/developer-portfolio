# Local portfolio review companion

Use Python 3.12 in a virtual environment. From this folder run
`python -m pip install -r requirements.txt` and `python test_review.py`.
Set GEMINI_API_KEY and GEMINI_MODEL in the server environment only, run
`python server.py`, and open http://127.0.0.1:8791/ on this computer.
Choose a workflow and paste a result with supporting evidence. The companion is independent of the public demos. Never expose the local server publicly.

Each consented submission makes two Gemini calls through LangChain and LangGraph. The second pass revises the first and can still make mistakes. SQLite records only project, timestamp and character counts. Delete reviews.sqlite to remove local metadata. Avoid personal or client data. Tests use a fake model and temporary database. Live Gemini access requires a valid model and quota.
