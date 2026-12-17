# Sourced by the Python adapters: a virtual environment with exactly what requirements.txt pins.
# python_build <the library's name on PyPI>
python_build() {
  rm -rf "$OUT/venv"
  python3 -m venv "$OUT/venv"
  "$OUT/venv/bin/pip" install --quiet --disable-pip-version-check -r requirements.txt
  "$OUT/venv/bin/python" -c 'import sys; from importlib.metadata import version; print(version(sys.argv[1]))' "$1" > "$OUT/VERSION"
}
