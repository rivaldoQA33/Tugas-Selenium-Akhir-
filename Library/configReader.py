
import configparser, os
CONFIG_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "Config", "config.cfg")
_cfg = configparser.ConfigParser()
_cfg.read(CONFIG_PATH, encoding="utf-8")

def get_valid_user():
    return (_cfg.get("credentials", "username"), _cfg.get("credentials", "password"))

def get_invalid_pass():
    return (_cfg.get("credentials", "username"), "wrong_password")
