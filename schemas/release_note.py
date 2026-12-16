from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class ReleaseSection(BaseModel):
    """Represents one category of release notes."""

    model_config = ConfigDict(extra="forbid")

    category: Literal[
        "New Features",
        "Bug Fixes",
        "Improvements",
        "Documentation"
    ]

    items: list[str] = Field(min_length=1)


class ReleaseNote(BaseModel):
    """Defines the complete release note output."""

    model_config = ConfigDict(extra="forbid")

    title: str = Field(min_length=1)
    summary: str = Field(min_length=1)

    sections: list[ReleaseSection]

    uncertainties: list[str] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)
