"""A thin Python client for the Ganakix astrology API: one method per route, no dependencies."""

from ._client import DEFAULT_BASE_URL, VERSION, Client, GanakixError, Transport, build_url

__all__ = ["Client", "GanakixError", "Transport", "DEFAULT_BASE_URL", "VERSION", "build_url"]
__version__ = VERSION
