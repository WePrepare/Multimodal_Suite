"""M12's tables. Only what identity needs today: who a turn belongs to.

``turn_id`` is the id the *source* module (M06, M20, M14) gave the answer. Two modules may use the same id for two
students' answers, so the key is (source_module, turn_id), never turn_id alone.
"""
from __future__ import annotations

from sqlmodel import Field, SQLModel


class M12Turn(SQLModel, table=True):
    __tablename__ = "m12_turn"

    source_module: str = Field(primary_key=True)
    turn_id: str = Field(primary_key=True)
    candidate_id: str = Field(index=True)
