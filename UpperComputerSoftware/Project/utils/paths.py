import sys
from pathlib import Path

def get_base_dir() -> Path:
    """exe 所在目录（打包后）或项目根目录（开发时）"""
    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent
    return Path(__file__).resolve().parent.parent

def get_config_path() -> Path:
    return get_base_dir() / "config.json"

def get_bg_dir() -> Path:
    return get_base_dir() / "backgrounds"

def resolve_path(relative: str) -> Path:
    """配置里的相对路径转绝对路径"""
    return get_base_dir() / relative
