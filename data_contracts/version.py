from typing import Callable, Dict, Tuple


CURRENT_SCHEMA_VERSION = "2.0"

# (from_version, to_version) -> migration_function
SCHEMA_MIGRATIONS: Dict[Tuple[str, str], Callable] = {}


def register_migration(from_version: str, to_version: str, fn: Callable):
    SCHEMA_MIGRATIONS[(from_version, to_version)] = fn


def validate_schema_compatibility(
    producer_version: str,
    consumer_version: str
) -> bool:
    """
    Ensures schema compatibility between agents.
    Returns True if compatible, raises Exception otherwise.
    """

    # Exact match — always safe
    if producer_version == consumer_version:
        return True

    # Direct migration path exists
    if (producer_version, consumer_version) in SCHEMA_MIGRATIONS:
        return True

    raise RuntimeError(
        f"Incompatible schema versions: "
        f"producer={producer_version}, consumer={consumer_version}"
    )
