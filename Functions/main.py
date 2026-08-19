import os
from typing import List, Union

import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

try:
    from .schema import SentimentRequest
    from .sentiment_analyzer import Sentiment_analysis
except ImportError:  # pragma: no cover - supports script execution
    from schema import SentimentRequest
    from sentiment_analyzer import Sentiment_analysis


app = FastAPI(title="Performance Sentiment API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "healthy"}


@app.post("/classify-sentiment")
def classify_sentiment(request: SentimentRequest):
    try:
        comments: Union[List[str], str] = request.comments
        if isinstance(comments, str):
            comments = [comments]
        if not comments:
            raise HTTPException(status_code=400, detail="comments must not be empty")

        sentiment = Sentiment_analysis(comments)
        return {"sentiment": sentiment}
    except Exception as exc:  # pragma: no cover - defensive fallback
        raise HTTPException(status_code=500, detail=str(exc)) from exc


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=False)
