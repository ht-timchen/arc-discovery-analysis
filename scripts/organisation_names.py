"""Administering organisation names used when aggregating grants for charts."""

ORGANISATION_ALIASES = {"The University of Adelaide": "Adelaide University"}


def chart_organisation_name(name: str) -> str:
    name = name.strip()
    return ORGANISATION_ALIASES.get(name, name)
