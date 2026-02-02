import scrapy
import sqlite3
import os
from ..items import EcomercestartItem

class AmazonSpider(scrapy.Spider):
    name = "amazon"

    def start_requests(self):
        # Locate database in project root
        project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        db_path = os.path.join(project_root, "prices.db")

        urls = []
        if os.path.exists(db_path):
            try:
                with sqlite3.connect(db_path) as conn:
                    urls = [row[0] for row in conn.execute("SELECT url FROM products WHERE active = 1")]
            except Exception as e:
                self.logger.error(f"Database error: {e}")

        # Fallback for testing if DB is empty
        if not urls:
            urls = ["https://www.amazon.com/dp/B08N5WRWNW"]

        for url in urls:
            yield scrapy.Request(url=url, callback=self.parse, meta={'original_url': url})

    def parse(self, response):
        item = EcomercestartItem()
        item['url'] = response.meta.get('original_url', response.url)

        # Title extraction
        title = response.css('#productTitle::text, h1.a-size-large::text').get()
        item['name'] = title.strip() if title else "Title Not Found"

        # Price extraction with multiple fallbacks
        price = response.css('span.aok-offscreen::text, .a-price .a-offscreen::text, #priceblock_ourprice::text').get()
        item['price'] = price

        yield item