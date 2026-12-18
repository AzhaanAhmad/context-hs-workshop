import os
from dotenv import load_dotenv
from context.dev import ContextDev

load_dotenv()
client = ContextDev()

# Student profile variables (customize these in the workshop!)
GRADE = "11th grade"
LOCATION = "Remote or International"
INTEREST = "AI and computer science"

# TODO: Build a targeted search query using GRADE, LOCATION, and INTEREST
# TODO: Call client.web.search(...) and extract deadlines + eligibility links
print(f"Ready to build Opportunity Radar for {GRADE} ({INTEREST})...")

