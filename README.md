<h1 align="center">defna.org</h1>
<p>
  <a href="https://github.com/DEFNA/defna.org/actions" target="_blank">
    <img alt="CI" src="https://github.com/DEFNA/defna.org/workflows/CI/badge.svg" />
  </a>
</p>

> The website for the Django Events Foundation North America (DEFNA).

> [!NOTE]
> DEFNA is the 501(c)(3) non-profit that supports Django events in North America,
> including DjangoCon US. This is the content management site for events, blog
> posts, board members, grants, and sponsorships.

## :triangular_flag_on_post: Core Stack

- Django 6.1
- Python 3.14 (Docker base image `ghcr.io/astral-sh/uv:python3.14-trixie-slim`)
- PostgreSQL (`pgautoupgrade`, auto major-version upgrades)
- Tailwind CSS 4.x (via `django-tailwind-cli`, no npm)
- Docker Compose for local development
- Justfile recipes for common tasks
- uv for dependency management
- pre-commit (run via prek)

## :triangular_flag_on_post: Django Features

- django-allauth (GitHub social login)
- django.contrib.redirects (old-URL redirects)
- django-markdownx (Markdown editing for blog posts)
- django-q2 (async task worker)
- django-health-check (`/health/`)
- django-browser-reload
- django-click
- django-prodserver[gunicorn]
- environs[django]
- whitenoise (static file serving)

## :shirt: Linting / auto-formatting

Pre-commit hooks handle all formatting:

- Standard hooks (check-added-large-files, check-json, check-toml, check-yaml, etc.)
- ruff (linting and formatting)
- pyupgrade (Python 3.13+)
- django-upgrade (Django 5.0+)
- djade (Django template linting)
- djhtml / djcss / djjs (Django template formatting)
- rustywind (Tailwind CSS class ordering)

### :green_heart: Testing

- pytest / pytest-django
- django-test-plus
- model-bakery

## :wrench: Getting Started

You'll need [Docker](https://www.docker.com/) (the author prefers
[OrbStack](https://orbstack.dev/)), [just](https://github.com/casey/just), and
[uv](https://github.com/astral-sh/uv).

```shell
# Clone the repository
$ git clone https://github.com/DEFNA/defna.org.git
$ cd defna.org

# One-time setup: copies .env-dist to .env, locks deps, builds containers
$ just bootstrap

# Apply database migrations
$ just migrate

# Create a Django superuser
$ just manage createsuperuser

# Run the site on http://localhost:8000/
$ just up
```

Configuration is read from environment variables (see `.env-dist` for defaults).
GitHub social login requires `GITHUB_CLIENT_ID` and `GITHUB_CLIENT_SECRET`.

## :rocket: Common Commands

```shell
# Bootstrap the project (one-time)
$ just bootstrap

# Build the Docker containers
$ just build

# Run migrations / create migrations
$ just migrate
$ just makemigrations

# Run Django on http://localhost:8000/
$ just up

# Run in detached/background mode
$ just start

# Stop running containers
$ just down

# Open a bash console in the utility container
$ just console

# Run any Django management command
$ just manage <command>

# Run the test suite
$ just test

# Run a specific test
$ just test config/tests/test_version_txt.py

# Run pre-commit / lint the whole project
$ just lint

# Back up / restore the database
$ just pg_dump [file]
$ just pg_restore [file]
```

## `just` Commands

```shell
$ just --list
```
<!-- [[[cog
import subprocess
import cog

list = subprocess.run(['just', '--list'], stdout=subprocess.PIPE)
cog.out(
    f"```\n{list.stdout.decode('utf-8')}```"
)
]]] -->
```
Available recipes:
    bootstrap *ARGS           # Initialize project with dependencies and environment
    build *ARGS               # Build Docker containers with optional args
    console                   # Open interactive bash console in utility container
    console-db                # Open interactive bash console in database container
    down *ARGS                # Stop and remove containers, networks
    lint *ARGS                # Run pre-commit hooks on all files
    lint-autoupdate *ARGS     # Update pre-commit hooks to latest versions
    lock *ARGS                # Lock dependencies with uv
    logs *ARGS                # Show logs from containers
    makemigrations *ARGS      # Create Django database migration files
    manage *ARGS              # Run Django management commands
    migrate *ARGS             # Apply Django database migrations
    pg_dump file='db.dump'    # Dump database to file
    pg_restore file='db.dump' # Restore database dump from file
    pull *ARGS                # Pull Docker images
    restart *ARGS             # Restart containers
    run *ARGS                 # Run command in utility container
    start *ARGS="--detach"    # Start services in detached mode by default
    stop *ARGS                # Stop services
    tail                      # Show and follow logs
    test *ARGS                # Run pytest with arguments
    up *ARGS                  # Start containers
    update                    # Update dependencies and pre-commit hooks
    upgrade                   # Upgrade dependencies and lock
    watch *ARGS               # Watch for file changes and rebuild Docker services
```
<!-- [[[end]]] -->

## :whale: Docker Services

- **db** — PostgreSQL (`pgautoupgrade:17-alpine`)
- **web** — Django dev server (port 8000)
- **worker** — Django-Q2 async task worker
- **tailwind** — Tailwind CSS watcher
- **utility** — one-off management commands

## CI/CD

GitHub Actions runs the test suite on every PR and push. On `main`, the version
is auto-bumped (CalVer, `YYYY.MM.INC1`) with bumpver and force-pushed to the
`production` branch, which Coolify deploys.

The running version is served as plain text at
[`/version.txt`](https://defna.org/version.txt).

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the
[issues page](https://github.com/DEFNA/defna.org/issues).

## 📝 License

See [LICENSE](LICENSE).
