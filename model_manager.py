"""
Caches and provides VOSK models for multiple languages.
"""
from pathlib import Path
from vosk import Model

_models = {}
_loaded = {}

def register_model(lang: str, path: str):
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Model not found: {path}")
    _models[lang] = str(p)

def get_model(lang: str):
    if lang in _loaded:
        return _loaded[lang]
    if lang not in _models:
        raise KeyError(f"Language model not registered: {lang}")
    model = Model(_models[lang])
    _loaded[lang] = model
    return model
"""
Caches and provides VOSK models for multiple languages.
"""
from pathlib import Path
from vosk import Model

_models = {}
_loaded = {}

def register_model(lang: str, path: str):
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Model not found: {path}")
    _models[lang] = str(p)

def get_model(lang: str):
    if lang in _loaded:
        return _loaded[lang]
    if lang not in _models:
        raise KeyError(f"Language model not registered: {lang}")
    model = Model(_models[lang])
    _loaded[lang] = model
    return model
"""
Caches and provides VOSK models for multiple languages.
"""
from pathlib import Path
from vosk import Model

_models = {}
_loaded = {}

def register_model(lang: str, path: str):
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Model not found: {path}")
    _models[lang] = str(p)

def get_model(lang: str):
    if lang in _loaded:
        return _loaded[lang]
    if lang not in _models:
        raise KeyError(f"Language model not registered: {lang}")
    model = Model(_models[lang])
    _loaded[lang] = model
    return model

