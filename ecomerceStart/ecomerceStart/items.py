# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class EcomercestartItem(scrapy.Item):
    # The URL of the product (used as unique ID)
    url = scrapy.Field()

    # The raw price string (e.g., "$29.99")
    price = scrapy.Field()

    # The product title
    name = scrapy.Field()
