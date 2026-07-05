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
initial commit on branch `main`. Step-by-step to get it onto GitLab:

1. **Log in to GitLab** (gitlab.com, or your self-hosted instance's URL).
2. Click **New project** (top left "+" icon, or the "New project" button on
   your dashboard) → **Create blank project**.
3. Fill in:
   - **Project name**: `solarpods-crew` (or whatever you'd like)
   - **Project URL**: pick the namespace/group it should live under
   - **Visibility level**: Private/Internal/Public, your call
   - **IMPORTANT**: leave "Initialize repository with a README" **unchecked**
     — this repo already has one, and an extra commit on GitLab's side will
     conflict with the push below.
4. Click **Create project**. GitLab will show a page with clone URLs — copy
   either the **SSH** or **HTTPS** URL.
5. Back in your terminal, from inside the `solarpods-crew` folder:
   ```bash
   git remote add origin <paste-the-url-here>
   git push -u origin main
   ```
   - **SSH URL** (e.g. `git@gitlab.com:your-namespace/solarpods-crew.git`)
     works if you already have an SSH key added to your GitLab account under
     *User Settings → SSH Keys*.
   - **HTTPS URL** (e.g. `https://gitlab.com/your-namespace/solarpods-crew.git`)
     will prompt for a username/password — use a GitLab
     [personal access token](https://docs.gitlab.com/ee/user/profile/personal_access_tokens.html)
     (with `write_repository` scope) as the password.
6. Refresh the GitLab project page — your files, commit, and the CI pipeline
   (see below) should now be visible.

If you're on a **self-hosted GitLab instance**, the steps are identical —
just substitute your instance's domain for `gitlab.com` in the clone URL.

## Continuous Integration

A `.gitlab-ci.yml` is included with two stages, both of which run without
needing real API keys or network calls to OpenAI/DALL·E:

- **lint**: runs [`ruff`](https://docs.astral.sh/ruff/) over `src/` to catch
  style and correctness issues.
- **test** (`syntax_and_import_check`): byte-compiles every file and imports
  each module, using a placeholder `OPENAI_API_KEY` so import-time env checks
  don't fail — this catches broken imports/typos on every push and merge
  request without ever calling a paid API in CI.

To extend this later with real integration tests, add a job that loads your
`OPENAI_API_KEY` from a [GitLab CI/CD variable](https://docs.gitlab.com/ee/ci/variables/)
(masked, never committed) and runs `python -m solarpods_crew.main`.

## CI (GitLab)

A `.gitlab-ci.yml` is included with two jobs that run automatically on
pushes to `main` and on merge requests:

- **lint** — runs [`ruff`](https://docs.astral.sh/ruff/) against `src/`.
- **syntax_and_import_check** — compiles every module and imports the
  package to catch broken imports/syntax errors. It uses a placeholder
  `OPENAI_API_KEY` and makes no real API or network calls, so it's safe to
  run on every commit without burning credits.

Nothing further to configure — GitLab picks it up automatically once the
repo is pushed, as long as CI/CD is enabled for the project (it is by
default on gitlab.com, with shared runners available).

## Notes / next steps

- `knowledge/past_campaigns.py` has 3 placeholder case studies — swap in real
  campaign data (CSV, database, CRM export) whenever you have it.
- The Chroma store is currently in-memory and rebuilt on every run; for a
  persistent store, pass a `persist_directory` to `Chroma.from_documents`.
- The CI pipeline checks syntax/imports/lint only — it doesn't run the crew
  end-to-end (that needs a real OpenAI key and would cost API credits on
  every commit). Add a manual-trigger job later if you want an on-demand
  smoke test.
