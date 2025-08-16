"""
Validator utilities for Shopify store URLs.
"""
import requests
from urllib.parse import urljoin

def is_valid_shopify_store(url: str) -> bool:
    """
    Checks if the given URL is a reachable Shopify store by verifying /products.json or myshopify.com references.
    Returns True if valid, False otherwise.
    """
    try:
        resp = requests.get(url, timeout=5)
        if resp.status_code != 200:
            return False
        # Check for /products.json
        products_url = urljoin(url, "/products.json")
        prod_resp = requests.get(products_url, timeout=5)
        if prod_resp.status_code == 200:
            return True
        # Check for myshopify.com reference
        if "myshopify.com" in resp.text:
            return True
        return False
    except Exception:
        return False
