from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/fart", response_class=HTMLResponse)
def root():
    return """
    <html>
        <head>
            <title>Nyarf?</title>
        </head>
        <body>
            <h1>Nick likes to eat his own butt 🍑</h1>
        </body>
    </html>
    """