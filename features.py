from urllib.parse import urlparse
import re


def extract_features(url):
    """Take a URL and return a few simple facts about it."""
    try:
        parsed = urlparse(url if "://" in url else "http://" + url)
        hostname = parsed.hostname or ""
    except ValueError:
    # Malformed URL (e.g. stray brackets): treat as having no hostname
        hostname = ""   
    
    features = {
        "url_length": len(url),
        "hostname_length": len(hostname),
        "num_dots": url.count("."),
        "num_hyphens": url.count("-"),
        "has_at_symbol": "@" in url,
        "uses_https": url.startswith("https"),
        # True if the hostname looks like 192.168.1.1 instead of a name
        "has_ip_address": bool(re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}", hostname)),
        "num_digits": sum(c.isdigit() for c in url),
        "num_subdomains": max(len(hostname.split(".")) - 2, 0),
    }
    return features


if __name__ == "__main__":
    url = input("Enter a URL: ").strip()
    for name, value in extract_features(url).items():
        print(f"{name}: {value}")