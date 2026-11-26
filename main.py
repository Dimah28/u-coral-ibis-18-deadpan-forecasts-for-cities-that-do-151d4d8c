"""Deadpan Forecasts for Cities That Do Not Exist: one line, written to a file.

The program drops a single 133-character forecast into /output/entry.txt:
a deadpan TV weather line for the invented city of Vostrel, where the
rain is made entirely of applause and falls upward from the parade
route. Standard library only, no network access, no secrets, and the
same bytes come out on every run.
"""

import os

# Split across lines only for readability; the value is one line.
FORECAST = (
    "In Vostrel, a high of 41 degrees and light rain made entirely of "
    "applause, falling upward from the parade route until further notice."
)

LIMIT = 160


def reject(message):
    """Abort the run with a plain-language reason."""
    raise SystemExit(message)


def check_shape(text):
    """Run the bounty gate over the cleaned forecast text.

    The gate: 1 to LIMIT characters, not blank, a single line.
    """
    if not text:
        reject("forecast is empty or only whitespace")
    if "\n" in text or "\r" in text:
        reject("forecast must fit on one line")
    if len(text) > LIMIT:
        reject(f"forecast is {len(text)} characters, over the {LIMIT} limit")


def validate_forecast(raw):
    """Clean the forecast and run the bounty gate; return the cleaned text."""
    text = raw.strip()
    check_shape(text)
    return text


def main():
    forecast = validate_forecast(FORECAST)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(forecast + "\n")


if __name__ == "__main__":
    main()
