import sys
import os
import re

# Allow importing database.py from the parent directory
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database import save_price


class EcomercestartPipeline:
    def process_item(self, item, spider):
        raw_price = item.get('price')
        clean_price = 0.0

        if raw_price:
            # Extract numbers and decimal separators
            price_text = re.sub(r'[^\d.,]', '', str(raw_price))
            try:
                # Standardize format: remove thousands separator, ensure dot for decimal
                if ',' in price_text and '.' in price_text:
                    if price_text.find(',') < price_text.find('.'):
                        price_text = price_text.replace(',', '')
                    else:
                        price_text = price_text.replace('.', '').replace(',', '.')
                elif ',' in price_text:
                    price_text = price_text.replace(',', '')

                clean_price = float(price_text)
            except ValueError:
                clean_price = 0.0

        save_price(item.get('url'), clean_price, item.get('name', 'Unknown').strip())
        return item