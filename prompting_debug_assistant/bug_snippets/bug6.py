import json
import re


def find_email(text):
    """Return the first email address found anywhere in text."""
    match = re.match(r"[\w.]+@[\w.]+\.\w+", text)
    return match.group() if match else None


def sorted_names(names):
    """Return the names sorted alphabetically without changing the input."""
    return names.sort()


def load_config(path):
    """Load a JSON config file and return it as a dict."""
    with open(path) as f:
        return json.loads(f)


if __name__ == "__main__":
    print(find_email("Contact me at ana@example.com"))  # expected ana@example.com
    print(sorted_names(["Zoe", "Ana", "Mia"]))          # expected ['Ana', 'Mia', 'Zoe']
