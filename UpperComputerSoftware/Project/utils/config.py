import json
from utils.paths import get_config_path

DEFAULT_CONFIG = {
    "serial": {
        "port": "",
        "baud": "115200",
        "data": "8",
        "stop": "1",
        "parity": "None",
    },
    "mode": {
        "tx": "ascii",
        "rx": "ascii",
    },
    "frame_build":{
        "ifuse":"false",
        "if_header":"true",
        "header":"AA 55",
        "if_tailer":"true",
        "tailer":"0D 0A",
        "if_verify":"true",
        "format_verify":"crc8",
        "if_LEN":"true",
        "length_LEN":"1",
        "LEN_byte":"little"
    },
    "commands": {
    "btn_tx": "",
    "tx_btn1": "",
    "tx_btn1_2": "",
    "tx_btn1_3": "",
    "tx_btn1_4": "",
    "tx_btn1_5": "",
    "tx_btn1_6": "",
    "tx_btn1_7": "",
    "tx_btn1_8": "",
    "tx_btn1_9": "",
    "tx_btn1_10": "",
    "tx_btn1_11": "",
    "tx_btn1_12": "",
    "tx_btn1_13": "",
    "tx_btn1_14": "",
    "tx_btn1_15": "",
    "tx_btn1_16": "",
    "tx_btn1_17": "",
    "tx_btn1_18": "",
    "tx_btn1_19": "",
    "tx_btn1_20": ""
  },
    "background": {
        "path": "",   # 空表示用 qrc 默认图
    }
}

def load_config() -> dict:
    path = get_config_path()
    if not path.exists():
        return dict(DEFAULT_CONFIG)
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        merged = dict(DEFAULT_CONFIG)
        merged.update(data)
        return merged
    except (OSError, json.JSONDecodeError):
        return dict(DEFAULT_CONFIG)

def save_config(cfg: dict) -> bool:
    path = get_config_path()
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(cfg, f, ensure_ascii=False, indent=4)
        return True
    except OSError:
        return False

