# python-matlab

Simple example API in Python (Flask) that runs Matlab scripts with [GNU Octave](https://www.gnu.org/software/octave/), in a Docker container.

Octave is an open-source interpreter whose syntax is largely compatible with Matlab. The Python side talks to it through [oct2py](https://github.com/blink1073/oct2py).

## Structure

```
app/
├── api.py            # Flask routes
├── octave.py         # Runs the Octave/Matlab scripts with oct2py
├── scripts/          # Matlab (.m) scripts
│   ├── factorial.m
│   └── fibonacci.m
├── requirements.txt
└── Dockerfile
compose.yaml
```

## Run

```sh
docker compose up --build
```

The API is available at http://localhost:5001.

## Endpoints

| Endpoint | Description | Example |
| --- | --- | --- |
| `GET /` | Health check | `{"status": "API working!"}` |
| `GET /factorial/{n}` | Factorial of `n` (0–20), from [factorial.m](app/scripts/factorial.m) | `/factorial/5` → `120` |
| `GET /fibonacci/{n}` | First `n` Fibonacci numbers (1–75), from [fibonacci.m](app/scripts/fibonacci.m) | `/fibonacci/5` → `[1, 1, 2, 3, 5]` |

Values outside the limits return `400`. The limits keep results exact, since Octave works with double-precision numbers.

## Adding a script

1. Add a `.m` file with a function to `app/scripts/`.
2. Call it from `app/octave.py` with `run("function_name", args...)`.
3. Add a route in `app/api.py`.
