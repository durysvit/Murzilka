# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

import json
from pathlib import Path
from application_settings import ApplicationSettings


class JsonSettingsProvider:
    def __init__(self, file_path: str | Path):
        self._file_path = Path(file_path)
    
    def get_settings(self) -> ApplicationSettings:
        if not self._file_path.exists():
            raise FileNotFoundError (
                f"Settings file not found: {self._file_path}"
            )
        
        try:
            with open(self._file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            
            return ApplicationSettings(
                environment=data.get("environment", "dev"),
                api_base_url=data["api_base_url"],
                endpoint_path=data["endpoint_path"],
                timeout=float(data["timeout"]),
                logs_dir=data["logs_dir"],
                logging_config_path=data["logging_config_path"],
            )
        except (KeyError, ValueError) as exception:
            raise ValueError (
                f"Invalid settings structure in {self._file_path}: {exception}"
            ) from exception