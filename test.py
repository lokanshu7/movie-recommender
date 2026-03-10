import sys
import os
sys.path.append(os.path.abspath("."))

from src.recommender import search

print(search("jumanji"))
