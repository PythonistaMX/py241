#! /usr/bin/bash
cd "$(dirname "$0")/src/abc_alumnos/"
export FLASK_APP="$PWD/main.py"
flask run --host=127.0.0.1 --port=3000 --no-reload
