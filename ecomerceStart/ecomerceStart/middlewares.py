# Define here the models for your spider middleware
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/spider-middleware.html

import os  # <--- Add this import
from urllib.parse import urlencode

# --- UPDATED: GET KEY FROM ENVIRONMENT ---
# This looks for the key provided by Docker.
# If it can't find one, it falls back to None (which will cause an error, as it should).
ZENROWS_API_KEY = os.getenv("ZENROWS_API_KEY")
class ZenRowsMiddleware:
    def process_request(self, request, spider):
        # 1. LOOP PROTECTION: If the URL is already a ZenRows URL, skip this middleware
        if "api.zenrows.com" in request.url:
            return None

        # 2. Define the ZenRows API URL
        proxy_url = "https://api.zenrows.com/v1/"

        # 3. Configure parameters
        params = {
            "apikey": ZENROWS_API_KEY,
            "url": request.url,
            "js_render": "true",
            "antibot": "true",
            "premium_proxy": "true"
        }

        # 4. Construct the new URL
        new_url = f"{proxy_url}?{urlencode(params)}"

        # 5. Return the new request
        request._original_url = request.url
        return request.replace(url=new_url)