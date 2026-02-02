BOT_NAME = "ecomerceStart"
SPIDER_MODULES = ["ecomerceStart.spiders"]
NEWSPIDER_MODULE = "ecomerceStart.spiders"

# Crawl responsibly by identifying yourself (and your website) on the user-agent
ROBOTSTXT_OBEY = False # Amazon blocks bots via robots.txt

# Concurrency and delays to prevent IP bans
CONCURRENT_REQUESTS = 5
DOWNLOAD_DELAY = 1

# Middleware for ZenRows anti-blocking
DOWNLOADER_MIDDLEWARES = {
   'ecomerceStart.middlewares.ZenRowsMiddleware': 543,
}

# Pipeline for database storage
ITEM_PIPELINES = {
   'ecomerceStart.pipelines.EcomercestartPipeline': 300,
}

REQUEST_FINGERPRINTER_IMPLEMENTATION = "2.7"
TWISTED_REACTOR = "twisted.internet.asyncioreactor.AsyncioSelectorReactor"
FEED_EXPORT_ENCODING = "utf-8"