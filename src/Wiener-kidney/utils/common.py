import os
from box.exceptions import BoxValueError
import yaml
import json
import joblib
from ensure import ensure_annotations
from box import ConfigBox, config_box
from pathlib import Path
from typing import Any
import base64

# funcs needed for project (ensure not double written)


@ensure_annotations
def read_yaml(path_to_yam: Path) -> ConfigBox:
    """reads yaml and returns
    args: path_to_yam -> str
    raises: ValueError: if yaml empty
    returns ConfigBox
    """
    try:
        with open(path_to_yam) as yaml_file:
            content = yaml.safe_load(yaml_file)
            logger.info(f"file {path_to_yam} loaded")
            return ConfigBox(content)
    except BoxValueError:
        raise ValueError("yaml file empty")
    except Exception as e:
        raise e


@ensure_annotations
def get_size(path: Path) -> str:
    """get size in KB"""
    size_kb = round(os.path.getsize(path) / 1024)
    return f"~{size_kb}KB"


def decodeimg(imgstring, fileName):
    imgdata = base64.b64decode(imgstring)
    with open(fileName, "wb") as f:
        f.write(imgdata)
        f.close()


def encodeimg(croppedImagePath):
    """encodes image base 64"""
    with open(croppedImagePath, "rb") as f:
        return base64.b64encode(f.read())
