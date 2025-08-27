# wiegand.com.cn
import sys

__all__ = [
    "m1001CloudServer",
    "m1001CloudServerTCP",
    "m1001CloudServerUDP",
    "m1002CloudServerWEBAPI",
    "m1004websocketServer",
    "m1005rsa",
    "m1005rsacls",
    "mMonitorInfo",
    "sm4",
    "wgAppConfig",
    "wgpacket",
]

# if sys.version_info[:2] >= (3, 6):
#     from ._next_gen import define, field, frozen, mutable  # noqa: F401
#     __all__.extend(("define", "field", "frozen", "mutable"))
