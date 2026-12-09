"""Shared, offline validation for canonical catalog paths and skill IDs."""
import re

_SECTION = re.compile(r"[a-z][a-z0-9-]{1,80}")
# Existing imported names are stable IDs, not new aliases.
_LEGACY = frozenset({
    "public_model_facts", "study_sessions_from_source_material",
    "3d-virtual-tour", "3d-sky-background",
    "3d-high-resolution-textures", "3d-high-poly-models",
})


def valid_id(slug):
    return isinstance(slug, str) and (slug in _LEGACY or _SECTION.fullmatch(slug) is not None)


def valid_parts(parts, slug):
    return (
        len(parts) == 4 and parts[0] == "skills" and parts[-1] == slug
        and valid_id(slug)
        and all(_SECTION.fullmatch(section) for section in parts[1:3])
    )
