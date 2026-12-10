"""Configuration shared by the organizer."""
import os

USER_SPECIFIED_STRINGS_FILE = "user-specified-strings.txt"


def get_api_key():
    key = os.environ.get("OMDB_API_KEY")
    if key:
        return key
    try:
        from keys import OMDB_API_KEY
    except ImportError:
        return None
    return OMDB_API_KEY
