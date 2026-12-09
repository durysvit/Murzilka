# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

import os
from sqlalchemy.engine import make_url


def build_database_url(base_database_url: str) -> str:
    url = make_url(base_database_url)

    raw_user = os.getenv("MURZILKA_DB_USER")
    raw_password = os.getenv("MURZILKA_DB_PASSWORD")
    raw_database = os.getenv("MURZILKA_DB_NAME")
    raw_host = os.getenv("MURZILKA_DB_HOST")
    raw_port = os.getenv("MURZILKA_DB_PORT")

    user = raw_user if raw_user not in (None, "") else url.username
    password = raw_password if raw_password not in (None, "") else url.password
    database = raw_database if raw_database not in (None, "") else url.database
    host = raw_host if raw_host not in (None, "") else url.host

    if host == "localhost":
        host = "127.0.0.1"

    port = int(raw_port) if raw_port not in (None, "") else url.port

    updated_url = url.set(
        username=user,
        password=password,
        database=database,
        host=host,
        port=port,
    )
    return updated_url.render_as_string(hide_password=False)