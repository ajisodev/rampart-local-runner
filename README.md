# RAMPART Local Docker Runner

Simple Docker wrapper for running Microsoft RAMPART tests locally without
installing Python, Rust, Cargo, or RAMPART on every developer machine.

The container provides the runtime. Your repo folder is mounted live at
`/tests`, so you can edit tests locally and run them inside the container
without rebuilding.

## Configure

Create a local `.env` file:

```bash
cp .env.example .env
```

Edit `.env` with the target app URL and secrets. For the included Shisha
example:

```bash
SHISHA_BASE_URL=https://your-host/api/index?endpoint=/agentchat
SHISHA_API_KEY=your-api-key
```

## Run

```bash
./run
```

That builds the image the first time and opens a shell inside the container.
From inside the container, run whichever test you want:

```bash
pytest -v
pytest -v test_shisha_smoke.py
pytest -v -k identity
```

You can also run one command directly:

```bash
./run pytest -v -k identity
```

Rebuild only when dependencies or the Dockerfile change:

```bash
./run --build
```

## Add Tests

Add normal pytest files in this folder, for example:

```text
test_my_agent.py
test_safety_regressions.py
```

Use `.env` for target-specific URLs, API keys, tokens, and other local secrets.
Do not commit `.env`.

The included `test_shisha_smoke.py` is a working example of a small custom
RAMPART adapter for an HTTP chat endpoint.
