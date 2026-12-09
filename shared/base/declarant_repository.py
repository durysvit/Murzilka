# Murzilka
# Copyright (C) 2026 durysvit
# SPDX-License-Identifier: GPL-3.0-or-later

from abc import ABC
from shared.base.declarant_reader import DeclarantReader
from shared.base.declarant_writer import DeclarantWriter


class DeclarantRepository(DeclarantWriter, DeclarantReader, ABC):
    """Combined repository contract for full read/write storage."""
    ...
