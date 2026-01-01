import yaml

def load_config(env):
    with open("config/config.yaml") as f:
        config = yaml.safe_load(f)
    
    with open(f"config/env_{env}.yaml") as f:
        env_config = yaml.safe_load(f)

    config.update(env_config)
    return config