# phorest-techtest-BarryCarmody
A command-line fruit machine written in Python using OOP.

## Requirements

- Python 3.9 or newer **or**
- Docker Desktop (see [Running with Docker](#running-with-docker))

No third-party packages are required

## Getting Started
```bash
git clone https://github.com/BarryCarmody/phorest-techtest-BarryCarmody.git
cd phorest-techtest-BarryCarmody
```

## Running with Python
```bash
python src/fruit_machine/__main__.py
```

### Options

| Option | Default | Description |
| --- | --- | --- |
| `--slots` | `4` | Number of slots in fruit machine (minimum 2) |
| `--colours` | `Black White Green Yellow` | Possible colours for slots (minimum 2, no duplicates) |
| `--k` | `2` | Required consecutive slots of same colour for Small Prize (minimum 2) |

Example
```bash
python src/fruit_machine/__main__.py --slots 5 --colours Red Pink Green Blue Gold --k 3
```

## Running with Docker

### Build the Image
```bash
docker build -t fruit-machine .
```

## 2. Run it

**PowerShell:**

```powershell
docker run -it --rm -v "${PWD}/logs:/app/logs" fruit-machine
```

**Command Prompt:** replace `${PWD}` with `%cd%`.
**macOS and Linux:** use `$(pwd)` in place of `${PWD}`.

`-it` is needed because the game reads input. The `-v` option writes the log file to the `logs/` folder in your project.

### 3. Run with options

Put the full command after the image name:

```powershell
docker run -it --rm -v "${PWD}/logs:/app/logs" fruit-machine python __main__.py --slots 5 --colours Red Pink Green Blue Gold
```

## Tests

**Python:**
```bash
python -m unittest discover -s src/fruit_machine/tests/unit -t src/fruit_machine -v
```

**Docker:**

```bash
docker run --rm fruit-machine python -m unittest discover -s tests/unit -t . -v
```

Tests also run on every push through GitHub Actions (`.github/workflows/tests.yml`), including a Docker build.

## Logs

Each run writes to a log file:

- **Docker:** `logs/fruit_machine.log` in the project root
- **Python:** `src/fruit_machine/logs/fruit_machine.log` 