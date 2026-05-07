import os
import configparser

def get_config(filename="settings.ini"):
    config = configparser.ConfigParser()
    
    
    archiving = {
        "default_parse_amount": "5"
    }

    if not os.path.exists(filename):
        config['archiving'] = archiving
        with open(filename, 'w', encoding='utf-8') as configfile:
            config.write(configfile)
    else:
        config.read(filename, encoding='utf-8')
        
    return config
