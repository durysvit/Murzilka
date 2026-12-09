# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from pydantic import BaseModel, model_validator
from shared.db.url_builder import build_database_url


class ApplicationSettings(BaseModel):
    environment: str = "dev"
    api_base_url: str
    timeout: float = 10.0
    endpoint_path: str
    database_url: str
    logs_dir: str
    logging_config_path: str
    
    @model_validator(mode="after")
    def apply_db_env_overrides(self) -> "ApplicationSettings":
        self.database_url = build_database_url(self.database_url)
        return self

    @classmethod
    def from_json_file(cls, path: str) -> "ApplicationSettings":
        with open(path, "r", encoding="utf-8") as f:
            return cls.model_validate_json(f.read())
