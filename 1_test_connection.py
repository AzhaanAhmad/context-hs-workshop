import os
from dotenv import load_dotenv
from context.dev import ContextDev

load_dotenv()

# Reads CONTEXT_DEV_API_KEY automatically from your .env file
client = ContextDev()

# 1. Test pulling a website's brand info
brand = client.brand.retrieve(type="by_domain", domain="linear.app")
print("Brand Retrieved:", brand.brand.title if brand.brand else "Not found")

# 2. Test searching for live high school hackathons
results = client.web.search(query="high school AI hackathon 2026 registration open")
print("Search Results:", results)
