"""League-owned configuration for a thin Pitch Oracle consumer."""

from dataclasses import replace

from pitch_oracle_core import ThemeConfig, get_league_config


# Replace with any key in pitch_oracle_core.BUILTIN_LEAGUES.
LEAGUE_CONFIG = replace(
    get_league_config("portugal"),
    theme=ThemeConfig(
        primary="#0a5c36",
        primary_dark="#063d24",
        sidebar="#eef5f0",
        page="#ffffff",
        border="#d6e4da",
        muted="#64748b",
    ),
)
