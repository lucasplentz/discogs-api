class DiscogsError(Exception):
    """Base exception for Discogs client errors"""


class DiscogsNotFound(DiscogsError):
    pass


class DiscogsAuthError(DiscogsError):
    pass


class DiscogsRateLimitError(DiscogsError):
    pass


class DiscogsServiceError(DiscogsError):
    pass
