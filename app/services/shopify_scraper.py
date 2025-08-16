"""
Shopify scraping services for insights extraction.
"""
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import re
from typing import List, Dict, Any

class ShopifyScraper:
    """
    Scraper class for extracting insights from Shopify stores.
    """
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()

    def fetch_product_catalog(self) -> List[Dict[str, Any]]:
        """
        Fetches the entire product catalog from /products.json, handling pagination if available.
        """
        products = []
        page = 1
        while True:
            url = f"{self.base_url}/products.json?limit=250&page={page}"
            try:
                resp = self.session.get(url, timeout=10)
                if resp.status_code != 200:
                    break
                data = resp.json().get('products', [])
                if not data:
                    break
                for prod in data:
                    products.append({
                        "name": prod.get("title"),
                        "price": prod.get("variants", [{}])[0].get("price"),
                        "url": urljoin(self.base_url, f"/products/{prod.get('handle')}/"),
                        "image": prod.get("images", [{}])[0].get("src")
                    })
                if len(data) < 250:
                    break
                page += 1
            except:
                break
        return products

    def fetch_hero_products(self) -> List[Dict[str, Any]]:
        """
        Scrapes homepage for featured/hero products.
        """
        try:
            from bs4 import Tag
            resp = self.session.get(self.base_url, timeout=10)
            soup = BeautifulSoup(resp.text, 'html.parser')
            hero_products = []
            for section in soup.find_all(class_=re.compile(r'featured|hero', re.I)):
                if not isinstance(section, Tag):
                    continue
                title = section.find('h2') or section.find('h3')
                link = section.find('a')
                img = section.find('img')
                name = title.get_text(strip=True) if isinstance(title, Tag) else None
                url = urljoin(self.base_url, str(link['href'])) if isinstance(link, Tag) and link.has_attr('href') else None
                image = img['src'] if isinstance(img, Tag) and img.has_attr('src') else None
                hero_products.append({
                    "name": name,
                    "url": url,
                    "image": image
                })
            return [p for p in hero_products if p["name"] or p["url"]]
        except:
            return []

    def fetch_policy(self, keyword: str) -> str:
        """
        Finds and scrapes a policy page (privacy, refund, return) by keyword.
        """
        try:
            from bs4 import Tag
            resp = self.session.get(self.base_url, timeout=10)
            soup = BeautifulSoup(resp.text, 'html.parser')
            for a in soup.find_all('a', href=True):
                if not isinstance(a, Tag):
                    continue
                href = str(a['href']) if a.has_attr('href') else ''
                if href.startswith(('mailto:', 'tel:', 'javascript:', '#')):
                    continue
                text = a.get_text(strip=True).lower()
                if keyword in text or (isinstance(href, str) and keyword in href.lower()):
                    policy_url = urljoin(self.base_url, str(href))
                    policy_resp = self.session.get(policy_url, timeout=10)
                    policy_soup = BeautifulSoup(policy_resp.text, 'html.parser')
                    text = policy_soup.get_text(separator=' ', strip=True)
                    return text[:2000]
        except:
            pass
        return ""

    def fetch_faqs(self) -> List[Dict[str, str]]:
        """
        Finds FAQ pages/sections and extracts Q&A pairs.
        """
        try:
            from bs4 import Tag
            faqs = []
            resp = self.session.get(self.base_url, timeout=10)
            soup = BeautifulSoup(resp.text, 'html.parser')
            faq_links = []
            for a in soup.find_all('a', href=True):
                if not isinstance(a, Tag):
                    continue
                href = str(a['href']) if a.has_attr('href') else ''
                if href.startswith(('mailto:', 'tel:', 'javascript:', '#')):
                    continue
                text = a.get_text(strip=True).lower()
                if 'faq' in text or (isinstance(href, str) and 'faq' in href.lower()):
                    faq_links.append(href)
            for link in faq_links:
                faq_url = urljoin(self.base_url, link)
                faq_resp = self.session.get(faq_url, timeout=10)
                faq_soup = BeautifulSoup(faq_resp.text, 'html.parser')
                for q in faq_soup.find_all(['h2', 'h3', 'strong']):
                    if not isinstance(q, Tag):
                        continue
                    next_sib = q.find_next_sibling(['p', 'div'])
                    if next_sib and isinstance(next_sib, Tag):
                        faqs.append({"question": q.get_text(strip=True), "answer": next_sib.get_text(strip=True)})
            return faqs
        except:
            return []

    def fetch_social_handles(self) -> Dict[str, str]:
        """
        Extracts social media handles from homepage.
        """
        try:
            from bs4 import Tag
            resp = self.session.get(self.base_url, timeout=10)
            soup = BeautifulSoup(resp.text, 'html.parser')
            socials = {}
            for a in soup.find_all('a', href=True):
                if not isinstance(a, Tag):
                    continue
                href = str(a['href']) if a.has_attr('href') else ''
                if href.startswith(('mailto:', 'tel:', 'javascript:', '#')):
                    continue
                if 'instagram.com' in href:
                    socials['instagram'] = href
                elif 'facebook.com' in href:
                    socials['facebook'] = href
                elif 'tiktok.com' in href:
                    socials['tiktok'] = href
            return socials
        except:
            return {}

    def fetch_contact_details(self) -> Dict[str, List[str]]:
        """
        Extracts emails and phone numbers from homepage.
        """
        try:
            resp = self.session.get(self.base_url, timeout=10)
            emails = re.findall(r'[\w\.-]+@[\w\.-]+', resp.text)
            phones = re.findall(r'\+?\d[\d\s\-]{7,}\d', resp.text)
            return {"emails": list(set(emails)), "phones": list(set(phones))}
        except:
            return {"emails": [], "phones": []}

    def fetch_brand_info(self) -> str:
        """
        Scrapes 'About Us' or similar brand info.
        """
        try:
            from bs4 import Tag
            resp = self.session.get(self.base_url, timeout=10)
            soup = BeautifulSoup(resp.text, 'html.parser')
            for a in soup.find_all('a', href=True):
                if not isinstance(a, Tag):
                    continue
                href = str(a['href']) if a.has_attr('href') else ''
                if href.startswith(('mailto:', 'tel:', 'javascript:', '#')):
                    continue
                text = a.get_text(strip=True).lower()
                if 'about' in text or (isinstance(href, str) and 'about' in href.lower()):
                    about_url = urljoin(self.base_url, str(href))
                    about_resp = self.session.get(about_url, timeout=10)
                    about_soup = BeautifulSoup(about_resp.text, 'html.parser')
                    text = about_soup.get_text(separator=' ', strip=True)
                    return text[:2000]
        except:
            pass
        return ""

    def fetch_important_links(self) -> Dict[str, str]:
        """
        Finds important links like Order Tracking, Contact Us, Blogs, etc.
        """
        try:
            from bs4 import Tag
            resp = self.session.get(self.base_url, timeout=10)
            soup = BeautifulSoup(resp.text, 'html.parser')
            links = {}
            for a in soup.find_all('a', href=True):
                if not isinstance(a, Tag):
                    continue
                text = a.get_text(strip=True).lower()
                href = str(a['href']) if a.has_attr('href') else ''
                if href.startswith(('mailto:', 'tel:', 'javascript:', '#')):
                    continue
                full_href = urljoin(self.base_url, str(href)) if href else None
                if 'order' in text and 'track' in text and full_href:
                    links['order_tracking'] = full_href
                elif 'contact' in text and full_href:
                    links['contact_us'] = full_href
                elif 'blog' in text and full_href:
                    links['blogs'] = full_href
            return links
        except:
            return {}

def fetch_brand_insights(url: str) -> Dict[str, Any]:
    """
    Combines all scraping functions to return a single JSON object with all insights.
    """
    scraper = ShopifyScraper(url)
    return {
        "product_catalog": scraper.fetch_product_catalog(),
        "hero_products": scraper.fetch_hero_products(),
        "privacy_policy": scraper.fetch_policy("privacy"),
        "return_refund_policy": scraper.fetch_policy("return"),
        "faqs": scraper.fetch_faqs(),
        "social_handles": scraper.fetch_social_handles(),
        "contact_details": scraper.fetch_contact_details(),
        "brand_info": scraper.fetch_brand_info(),
        "important_links": scraper.fetch_important_links(),
    }
