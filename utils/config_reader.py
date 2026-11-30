"""Central access to config/config.ini and project paths."""
import configparser
import os

from dotenv import load_dotenv

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(ROOT, ".env"))  # secrets such as REQRES_API_KEY
_CONFIG_FILE = os.path.join(ROOT, "config", "config.ini")


class Config:
    """Thin wrapper over ConfigParser so no value is hardcoded in scripts."""

    _parser = None

    @classmethod
    def _load(cls):
        if cls._parser is None:
            cls._parser = configparser.ConfigParser(interpolation=None)
            if not cls._parser.read(_CONFIG_FILE):
                raise FileNotFoundError(f"Config file not found: {_CONFIG_FILE}")
        return cls._parser

    @classmethod
    def get(cls, section, key):
        return cls._load().get(section, key).strip()

    @classmethod
    def get_int(cls, section, key):
        return int(cls.get(section, key))

    @classmethod
    def get_bool(cls, section, key):
        return cls.get(section, key).lower() == "true"

    @classmethod
    def path(cls, key):
        """Absolute path for an entry in the [paths] section."""
        return os.path.join(ROOT, *cls.get("paths", key).split("/"))
