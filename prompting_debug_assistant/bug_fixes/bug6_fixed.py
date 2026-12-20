import json
import re
import tempfile
import os


def find_email(text):
    """Return the first email address found anywhere in text."""
    match = re.search(r"[\w.]+@[\w.]+\.\w+", text)
    return match.group() if match else None


def sorted_names(names):
    """Return the names sorted alphabetically without changing the input."""
    return sorted(names)


def load_config(path):
    """Load a JSON config file and return it as a dict."""
    with open(path) as f:
        return json.load(f)


if __name__ == "__main__":
    print(find_email("Contact me at ana@example.com"))
    print(sorted_names(["Zoe", "Ana", "Mia"]))
    assert find_email("Contact me at ana@example.com") == "ana@example.com"
    assert find_email("no email here") is None

    original = ["Zoe", "Ana", "Mia"]
    assert sorted_names(original) == ["Ana", "Mia", "Zoe"]
    assert original == ["Zoe", "Ana", "Mia"]  # input not mutated

    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as tmp:
        json.dump({"debug": True}, tmp)
    assert load_config(tmp.name) == {"debug": True}
    os.remove(tmp.name)
    print("All tests passed")
