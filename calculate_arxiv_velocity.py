#!/usr/bin/env python3
import urllib.request, xml.etree.ElementTree as ET, sys
from datetime import datetime

# Config: Last 10 papers from cs.GL
URL = "http://export.arxiv.org/api/query?search_query=cat:cs.GL&max_results=10&sortBy=submittedDate&sortOrder=descending"
NS  = {'atom': 'http://www.w3.org/2005/Atom'}

try:
    # 1. Fetch (with required User-Agent)
    req = urllib.request.Request(URL, headers={'User-Agent': 'Glasshouse-Protocol'})
    with urllib.request.urlopen(req, timeout=10) as r:
        root = ET.fromstring(r.read(1_000_000)) # Limit to 1MB

    # 2. Extract & Sort Dates (Python 3.11+ handles 'Z' automatically)
    dates = sorted([datetime.fromisoformat(n.text) for n in root.findall('.//atom:published', NS)])
    
    if len(dates) < 2: 
        print("0.0000")
    else:
        # 3. Calculate Velocity: (N-1) / Hours
        hours = (dates[-1] - dates[0]).total_seconds() / 3600
        print(f"{(len(dates)-1) / hours:.4f}" if hours > 0 else "0.0000")

except Exception as e:
    print(f"Exception: {e}")
