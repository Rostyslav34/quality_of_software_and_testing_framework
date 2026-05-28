import os
from config.environments.dev import config as dev_config

def get_config():
    env = os.getenv("TEST_ENV", "dev")
    if env == "dev":
        return dev_config
    return dev_config