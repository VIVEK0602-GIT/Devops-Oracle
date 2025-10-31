# DevOps Oracle: Prophecies for Coder Woes 🚀

A FastAPI app that dishes DevOps wisdom. Input your mood, and the oracle returns a witty DevOps prophecy — perfect for demos with juniors to illustrate a CI/CD pipeline in less than 200 lines.

Quick Start
```
pip install -r requirements.txt && python app.py
# then visit http://localhost:8000/docs for interactive API docs
```

DevOps Pipeline (ASCII)
```
Git Push → [CI: Lint/Test] → [Build Docker] → [Push to Docker Hub] → [Deploy to Render]
           ↓ Fail Fast! Logs = Your Crystal Ball
```

Why this project
- Tiny FastAPI app (no DB)
- Shows Code → Test → Build → Push → Deploy flow
- Easy to run locally and deploy via Docker image to free tiers (e.g., Render)

Setup Notes
- Add Docker login secrets in GitHub repo settings: `DOCKER_USERNAME` and `DOCKER_PASSWORD` so the GitHub Actions workflow can push images.
- To deploy on Render: create a new Web Service using the Docker image pushed to Docker Hub (use the image tag created by the Action).

Run Me!
1. Initialize git, commit, push to your GitHub repo.
2. Build and run locally with Docker:

```powershell
docker build -t myoracle . ; docker run -p 8000:8000 myoracle
```

3. Curl test (local running):

```powershell
curl -s -X POST http://localhost:8000/oracle -H "Content-Type: application/json" -d '{"mood":"stressed about deploys"}' | jq
```

4. Push to `main` → GitHub Actions will run tests and, if on `main`, build & push image to Docker Hub.

Notes for juniors
- “Fail early, ship often!” — small iterations reduce risk.
- Read logs in Actions when tests fail — logs are your crystal ball. 🔮

Enjoy—this is intentionally playful to make DevOps approachable. ✨


python -c "import os, uvicorn; os.chdir(r'C:\Users\vivek\Desktop\DevOps\devops-oracle'); uvicorn.run('app:app', host='127.0.0.1', port=8000)"