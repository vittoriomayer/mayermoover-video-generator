import requests
from bs4 import BeautifulSoup
import re
import json
from urllib.parse import urljoin, urlparse
from PIL import Image
from io import BytesIO
import os

class MayerMooverScraper:
    """
    Scraper per estrarre prodotti, codici, prezzi e immagini da mayermoover.com
    """

    def __init__(self):
        self.base_url = "https://www.mayermoover.com"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })

    def search_products(self, query):
        """
        Cerca prodotti sul sito MayerMoover
        Ritorna lista di prodotti con codice, prezzo, immagini
        """
        try:
            # Prova a cercare nella sezione prodotti
            search_results = []

            # Tenta diverse strategie di ricerca
            strategies = [
                f"{self.base_url}/search?q={query}",
                f"{self.base_url}/prodotti?search={query}",
                f"{self.base_url}/catalogo?q={query}",
                f"{self.base_url}/?s={query}"
            ]

            for url in strategies:
                try:
                    response = self.session.get(url, timeout=10)
                    if response.status_code == 200:
                        results = self._parse_search_results(response.text, query)
                        if results:
                            search_results.extend(results)
                            break
                except Exception as e:
                    continue

            # Se non trova risultati con la ricerca, prova a navigare le categorie
            if not search_results:
                search_results = self._scrape_from_categories(query)

            return search_results

        except Exception as e:
            print(f"Error searching products: {e}")
            return []

    def _parse_search_results(self, html, query):
        """
        Parse dei risultati di ricerca dal HTML
        """
        soup = BeautifulSoup(html, 'html.parser')
        products = []

        # Cerca elementi comuni per prodotti in e-commerce
        product_selectors = [
            {'container': 'div.product', 'title': '.product-title', 'price': '.product-price', 'image': 'img.product-image'},
            {'container': 'article.product', 'title': 'h2', 'price': '.price', 'image': 'img'},
            {'container': '.product-item', 'title': '.title', 'price': '.price', 'image': 'img'},
            {'container': '[class*="product"]', 'title': '[class*="title"]', 'price': '[class*="price"]', 'image': 'img'}
        ]

        for selector_set in product_selectors:
            product_elements = soup.select(selector_set['container'])

            for element in product_elements:
                try:
                    product_data = self._extract_product_data(element, selector_set)
                    if product_data:
                        products.append(product_data)
                except Exception as e:
                    continue

            if products:
                break

        return products[:10]  # Ritorna max 10 risultati

    def _extract_product_data(self, element, selectors):
        """
        Estrae dati del prodotto da un elemento HTML
        """
        product = {}

        # Titolo
        title_elem = element.select_one(selectors['title'])
        if title_elem:
            product['name'] = title_elem.get_text(strip=True)
        else:
            return None

        # Prezzo
        price_elem = element.select_one(selectors['price'])
        if price_elem:
            price_text = price_elem.get_text(strip=True)
            # Estrai il numero del prezzo
            price_match = re.search(r'[\d.,]+', price_text)
            if price_match:
                product['price'] = price_match.group()
            else:
                product['price'] = price_text

        # Immagine
        img_elem = element.select_one(selectors['image'])
        if img_elem:
            img_src = img_elem.get('src') or img_elem.get('data-src')
            if img_src:
                product['image_url'] = urljoin(self.base_url, img_src)

        # Codice prodotto (cerca in vari modi)
        code_patterns = [
            r'cod[ice]*[:\s]+([A-Z0-9\-]+)',
            r'sku[:\s]+([A-Z0-9\-]+)',
            r'art[icolo]*[:\s]+([A-Z0-9\-]+)',
            r'ref[erenza]*[:\s]+([A-Z0-9\-]+)'
        ]

        element_text = element.get_text()
        for pattern in code_patterns:
            match = re.search(pattern, element_text, re.IGNORECASE)
            if match:
                product['code'] = match.group(1)
                break

        # Link al prodotto
        link_elem = element.find('a')
        if link_elem:
            product['url'] = urljoin(self.base_url, link_elem.get('href', ''))

        return product if product.get('name') else None

    def _scrape_from_categories(self, query):
        """
        Scrape prodotti dalle pagine di categoria
        """
        products = []

        try:
            # Carica homepage
            response = self.session.get(self.base_url, timeout=10)
            if response.status_code != 200:
                return products

            soup = BeautifulSoup(response.text, 'html.parser')

            # Trova link alle categorie
            category_links = []
            for link in soup.find_all('a', href=True):
                href = link['href']
                text = link.get_text(strip=True).lower()
                if any(keyword in text for keyword in ['prodotti', 'catalogo', 'categoria', query.lower()]):
                    full_url = urljoin(self.base_url, href)
                    if full_url not in category_links:
                        category_links.append(full_url)

            # Scrape dalle prime 3 categorie rilevanti
            for cat_url in category_links[:3]:
                try:
                    cat_response = self.session.get(cat_url, timeout=10)
                    if cat_response.status_code == 200:
                        cat_products = self._parse_search_results(cat_response.text, query)
                        products.extend(cat_products)
                except:
                    continue

        except Exception as e:
            print(f"Error scraping categories: {e}")

        return products

    def get_product_details(self, product_url):
        """
        Ottiene dettagli completi di un prodotto dalla sua pagina
        """
        try:
            response = self.session.get(product_url, timeout=10)
            if response.status_code != 200:
                return None

            soup = BeautifulSoup(response.text, 'html.parser')

            details = {
                'name': '',
                'code': '',
                'price': '',
                'description': '',
                'images': [],
                'specs': {}
            }

            # Titolo prodotto
            title_selectors = ['h1.product-title', 'h1', '.product-name', '[class*="product-title"]']
            for selector in title_selectors:
                title_elem = soup.select_one(selector)
                if title_elem:
                    details['name'] = title_elem.get_text(strip=True)
                    break

            # Prezzo
            price_selectors = ['.product-price', '.price', '[class*="price"]']
            for selector in price_selectors:
                price_elem = soup.select_one(selector)
                if price_elem:
                    details['price'] = price_elem.get_text(strip=True)
                    break

            # Codice prodotto
            text_content = soup.get_text()
            code_patterns = [
                r'cod[ice]*[:\s]+([A-Z0-9\-]+)',
                r'sku[:\s]+([A-Z0-9\-]+)',
                r'art[icolo]*[:\s]+([A-Z0-9\-]+)'
            ]
            for pattern in code_patterns:
                match = re.search(pattern, text_content, re.IGNORECASE)
                if match:
                    details['code'] = match.group(1)
                    break

            # Immagini
            img_elements = soup.find_all('img')
            for img in img_elements:
                src = img.get('src') or img.get('data-src')
                if src and not any(x in src.lower() for x in ['logo', 'icon', 'button']):
                    full_url = urljoin(self.base_url, src)
                    if full_url not in details['images']:
                        details['images'].append(full_url)

            # Descrizione
            desc_selectors = ['.product-description', '.description', '[class*="description"]']
            for selector in desc_selectors:
                desc_elem = soup.select_one(selector)
                if desc_elem:
                    details['description'] = desc_elem.get_text(strip=True)[:500]
                    break

            return details

        except Exception as e:
            print(f"Error getting product details: {e}")
            return None

    def download_product_image(self, image_url, save_path):
        """
        Scarica immagine del prodotto
        """
        try:
            response = self.session.get(image_url, timeout=10)
            if response.status_code == 200:
                img = Image.open(BytesIO(response.content))
                img = img.convert('RGB')
                img.save(save_path, 'JPEG', quality=95)
                return save_path
            return None
        except Exception as e:
            print(f"Error downloading image: {e}")
            return None

    def get_all_product_images(self, query, max_products=5):
        """
        Ottiene tutte le immagini disponibili per una ricerca
        """
        products = self.search_products(query)
        all_images = []

        for product in products[:max_products]:
            # Immagine principale dalla ricerca
            if product.get('image_url'):
                all_images.append({
                    'url': product['image_url'],
                    'name': product.get('name', ''),
                    'code': product.get('code', ''),
                    'price': product.get('price', '')
                })

            # Immagini aggiuntive dalla pagina del prodotto
            if product.get('url'):
                details = self.get_product_details(product['url'])
                if details and details.get('images'):
                    for img_url in details['images'][:3]:  # Max 3 immagini per prodotto
                        all_images.append({
                            'url': img_url,
                            'name': details.get('name', ''),
                            'code': details.get('code', ''),
                            'price': details.get('price', '')
                        })

        return all_images
