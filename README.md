# SolarPods Crew 🎧☀️

A 3-agent [CrewAI](https://github.com/crewAIInc/crewAI) "digital marketing agency" that
launches a product from a single idea:

1. **Lead Brand Strategist** — retrieves grounding context from a **ChromaDB**
   vector store of past campaign case studies, then outputs a strict
   **Pydantic**-validated JSON brief.
2. **Viral Content Creator** — turns the brief into a 3-part Twitter/X thread.
3. **Creative Director** — generates a photorealistic promotional image with
   DALL·E.

Adapted from the "Week 5: Multi-Agent Orchestration" notebook into a
standalone, VSCode-ready Python project.

## Project layout

```
solarpods-crew/
├── .env.example              # copy to .env and add your OpenAI key
├── .vscode/                  # workspace settings (interpreter, PYTHONPATH)
├── requirements.txt
├── pyproject.toml
└── src/solarpods_crew/
    ├── models.py              # StrategistBrief pydantic schema
    ├── knowledge/
    │   └── past_campaigns.py  # seed case studies for ChromaDB
    ├── vectorstore.py         # embeds + retrieves grounding context
    ├── agents.py               # the 3 CrewAI Agents
    ├── tasks.py                 # the 3 CrewAI Tasks
    ├── crew.py                   # assembles + runs the Crew
    └── main.py                    # CLI entry point
```

## Setup (VSCode)

1. **Open the folder in VSCode**: `File > Open Folder... > solarpods-crew`
2. **Create a virtual environment** (integrated terminal, Ctrl+` / Cmd+`):
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate      # Windows: .venv\Scripts\activate
   ```
3. **Select the interpreter**: Cmd/Ctrl+Shift+P → "Python: Select Interpreter" → `.venv`
   (the included `.vscode/settings.json` points there automatically).
4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   pip install -e .
   ```
5. **Add your API key**:
   ```bash
   cp .env.example .env
   # then edit .env and paste your real OPENAI_API_KEY
   ```

## Run it

```bash
python -m solarpods_crew.main
# or with a custom product idea:
python -m solarpods_crew.main --product "GlowPack - solar-charging backpacks"
```

You'll see the three agents work sequentially in the terminal, followed by:
- The structured JSON strategy brief
- The Twitter/X thread
- The DALL·E image description + URL

## Pushing this repo to GitLab

This project has already been initialized as a local git repository with an
initial commit. To push it to GitLab:

1. On GitLab, create a **new empty project** (no README/license, so it
   doesn't conflict with this repo's history) — note its remote URL, e.g.
   `git@gitlab.com:your-namespace/solarpods-crew.git`.
2. From the project folder:
   ```bash
   git remote add origin git@gitlab.com:your-namespace/solarpods-crew.git
   git branch -M main
   git push -u origin main
   ```

If you use HTTPS instead of SSH, use the HTTPS clone URL GitLab gives you
instead, and authenticate with a GitLab [personal access token](https://docs.gitlab.com/ee/user/profile/personal_access_tokens.html)
when prompted for a password.

## Notes / next steps

- `knowledge/past_campaigns.py` has 3 placeholder case studies — swap in real
  campaign data (CSV, database, CRM export) whenever you have it.
- The Chroma store is currently in-memory and rebuilt on every run; for a
  persistent store, pass a `persist_directory` to `Chroma.from_documents`.
- Consider adding a `.gitlab-ci.yml` for linting/tests if this grows beyond a
  script-style project.
