# Sample Application for Demo 020-100

This is the sample Python application used with the **Advanced Buildspec Usage** demo.

## Usage

Push this directory to a GitHub repository to use as the source for the CodeBuild
project. You can do this automatically with `demo.sh`:

```bash
# Create a GitHub repo and push sample-app in one step
./demo.sh setup-repo
```

Or manually:

```bash
cd sample-app/
git init
git add .
git commit -m "Initial commit"
gh repo create 020-100-sample-app --public --source=. --push
```

## What's Included

| File | Purpose |
|------|---------|
| `buildspec.yml` | Advanced buildspec with all four phases, env vars, reports, artifacts, caching |
| `requirements.txt` | Python dependencies (Flask, pytest, flake8) |
| `src/app.py` | Minimal Flask application with health-check endpoint |
| `tests/test_app.py` | Unit tests that run during the Build phase |

## Advanced Buildspec Features

This buildspec demonstrates exam-critical concepts:

- **All four build phases** with proper ordering (install, pre_build, build, post_build)
- **on-failure: CONTINUE** on pre_build to show failure handling
- **exported-variables** for pipeline integration
- **JUNITXML reports** for CodeBuild test reporting
- **Primary and secondary artifacts** configuration
- **S3 pip caching** for faster builds
- **CODEBUILD_BUILD_SUCCEEDING** for conditional post-build logic

## Running Locally

```bash
pip install -r requirements.txt

# Run tests
python -m pytest tests/

# Run linting (same checks as buildspec pre_build phase)
python -m flake8 src/ --count --select=E9,F63,F7,F82 --show-source

# Start the app
python -m src.app
```
