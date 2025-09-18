import configparser
import os

def get_config(section, key):
    """
    Reads a value from the config.ini file.
    """
    config = configparser.ConfigParser()
    # Construct the path to the config.ini file relative to this script
    config_path = os.path.join(os.path.dirname(__file__), '..', 'config.ini')
    config.read(config_path)
    return config.get(section, key)