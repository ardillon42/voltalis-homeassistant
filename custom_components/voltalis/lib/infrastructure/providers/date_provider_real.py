from datetime import datetime, tzinfo

from custom_components.voltalis.lib.domain.shared.providers.date_provider import DateProvider


class DateProviderReal(DateProvider):
    """Real date provider."""

    def __init__(self, *, default_tz: tzinfo | None = None) -> None:
        """Initialize the real date provider."""
        self._default_tz = default_tz

    def get_now(self, tz: tzinfo | None = None) -> datetime:
        """Get the current date and time."""
        if tz is not None:
            return datetime.now(tz).replace(microsecond=0)
        if self._default_tz is not None:
            return datetime.now(self._default_tz).replace(tzinfo=None, microsecond=0)
        return datetime.now().replace(microsecond=0)
