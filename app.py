"""DevOps Oracle - tiny FastAPI service.
Send your mood, receive a friendly DevOps prophecy + luck score.
"""
from fastapi import FastAPI
from pydantic import BaseModel
import random
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse


class Query(BaseModel):
    mood: str


ORACLES = [
    "Low-key your pipeline just needs a timeout tweak — calm down, retry, sip tea. ☕",
    "Wrap it in a Docker hug and it won't ghost you on other machines. Container = secure clout. 🐳",
    "Commit fast, commit often. Your future self will thank you (and so will CI). 💾✨",
    "When the pipeline cries, read the logs like tea leaves — spoilers: it's usually a typo. 🔍👀",
    "IaC = infrastructure as code, not infrastructure as chaos. Write the script, avoid the drama. 🛠️",
    "Blue/green deploys be like: swap vibes, no outage — flex-level: effortless. 🟦🟩",
    "Microservices > monolith: scale sideways, dodge the big sad blob. 📦➡️📦📦",
    "Containerization: fewer 'works on my machine' meltdowns, more 'works everywhere' wins. ✨🚀",
    "Hot tip: a good README is the best onboarding — leave breadcrumbs for the next dev hero. 🧭",
    "If tests act sus, mock the drama and test the behavior. Trust the tests, they don't lie. ✅",
]

app = FastAPI(title="DevOps Oracle")

# Serve a tiny frontend for juniors: static files are mounted at /static
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
async def root():
    """Redirect root to the simple static UI for easy testing."""
    return RedirectResponse(url="/static/index.html")


@app.get("/health")
async def health():
    """Simple health check for loaders and load balancers."""
    return {"status": "ok"}


@app.post("/oracle")
async def oracle(q: Query):
    """Return a whimsical DevOps prophecy based on provided mood."""
    pick = random.choice(ORACLES)
    prophecy = f"For a {q.mood} soul: {pick}"
    return {"prophecy": prophecy, "luck": random.randint(1, 10)}


if __name__ == "__main__":
    import uvicorn

    # Run dev server: uvicorn app:app --reload
    uvicorn.run("app:app", host="0.0.0.0", port=8000)
