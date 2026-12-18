import os
from dotenv import load_dotenv
from context.dev import ContextDev

load_dotenv()
client = ContextDev()

# Pick any website whose visual style you want to copy
TARGET_DOMAIN = "linear.app"

# TODO: Call client.brand.retrieve(type="by_domain", domain=TARGET_DOMAIN)
# TODO: Inject the returned hex colors and fonts into your HTML/CSS dashboard
print(f"Ready to extract design system from {TARGET_DOMAIN}...")
