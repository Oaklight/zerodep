"""Report which historical remaining modules have local reference modules on host."""

import importlib.util
import json

REFS = {
    "aes": "Crypto.Cipher.AES",
    "png": "PIL.Image",
    "protobuf": "google.protobuf.message_factory",
    "qr": "qrcode",
    "soup": "bs4",
    "readability": "readability",
    "httpclient": "httpx",
    "multipart": "multipart",
    "sse": "httpx_sse",
    "toon": "toon_format",
    "config": "decouple",
    "structlog": "structlog",
    "jsonschema": "jsonschema",
    "jsonrpc": "jsonrpcserver",
    "scheduler": "schedule",
    "retry": "tenacity",
    "ratelimit": "limits",
    "runner": "sh",
    "useragent": "ua_generator",
    "websocket": "websockets",
}
if __name__ == "__main__":
    result = {m: bool(importlib.util.find_spec(r)) for m, r in REFS.items()}
    print(json.dumps(result, sort_keys=True))
