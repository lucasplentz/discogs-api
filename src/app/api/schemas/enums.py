from enum import StrEnum


class Currency(StrEnum):
    USD = "USD"
    EUR = "EUR"
    GBP = "GBP"
    CAD = "CAD"
    AUD = "AUD"
    CHF = "CHF"
    MNX = "MNX"
    BRL = "BRL"
    JPY = "JPY"
    NZD = "SEK"
    ZAR = "ZAR"


class Sort(StrEnum):
    released = "released"
    title_ = "title"
    format_ = "format"
    label = "label"
    catno = "catno"
    country = "country"
