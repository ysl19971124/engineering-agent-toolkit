#!/usr/bin/env python3
"""
Playwright Browser Agent & Automated Scraping Toolkit
Demonstrates headless browser agent automation, configuration schemas, and structured DOM extraction.
Generates:
1. sample_target_page.html - Realistic responsive DOM with dataset attributes
2. playwright_agent_config.json - Production browser automation settings
3. scraped_products.json - Extracted JSON dataset with timestamps and validation
"""

import json
import os
import re
from datetime import datetime

def generate_web_automation_artifacts():
    output_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 1. Create realistic sample target HTML
    sample_html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Engineering DevStore - Hardware & AI Lab</title>
  <style>
    body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: #0f172a; color: #f8fafc; padding: 2rem; }
    .card { background: #1e293b; border: 1px solid #334155; border-radius: 8px; padding: 1.5rem; margin-bottom: 1rem; }
    .title { font-size: 1.25rem; font-weight: bold; color: #38bdf8; }
    .price { font-size: 1.1rem; color: #4ade80; }
    .badge { background: #3b82f6; color: white; padding: 2px 8px; border-radius: 4px; font-size: 0.8rem; }
  </style>
</head>
<body>
  <h1>Edge AI Computing Hardware Inventory</h1>
  <div class="product-grid">
    <div class="card product-item" data-id="SKU-JETSON-01" data-category="Edge AI">
      <div class="title">NVIDIA Jetson Orin Nano Developer Kit</div>
      <div class="badge">40 TOPS</div>
      <p class="description">Compact 8GB AI edge compute module for robotics and vision AI pipelines.</p>
      <div class="price" data-usd="499.00">$499.00 USD</div>
      <div class="stock-status">In Stock (38 units)</div>
    </div>
    <div class="card product-item" data-id="SKU-CORAL-02" data-category="TPU Accelerator">
      <div class="title">Google Coral USB Accelerator</div>
      <div class="badge">Edge TPU</div>
      <p class="description">4 TOPS ML inference coprocessor via USB 3.0 Type-C interface.</p>
      <div class="price" data-usd="59.99">$59.99 USD</div>
      <div class="stock-status">In Stock (112 units)</div>
    </div>
    <div class="card product-item" data-id="SKU-KICAD-MCU" data-category="Embedded MCU">
      <div class="title">ESP32-S3 Dual-Core Xtensa AI DevBoard</div>
      <div class="badge">WiFi+BLE5</div>
      <p class="description">High-performance MCU with vector instructions for tinyML voice processing.</p>
      <div class="price" data-usd="12.50">$12.50 USD</div>
      <div class="stock-status">In Stock (500+ units)</div>
    </div>
  </div>
</body>
</html>
"""
    html_path = os.path.join(output_dir, "sample_target_page.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(sample_html)
    print(f"[1/3] Generated Target HTML: {html_path}")
    
    # 2. Browser Automation Config (Playwright standard options)
    config = {
        "agent_name": "Playwright_Headless_Ingestion_Worker",
        "browser": "chromium",
        "launch_options": {
            "headless": True,
            "args": [
                "--disable-gpu",
                "--no-sandbox",
                "--disable-dev-shm-usage",
                "--disable-blink-features=AutomationControlled"
            ]
        },
        "context_options": {
            "viewport": {"width": 1920, "height": 1080},
            "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
            "locale": "zh-TW,en-US;q=0.9",
            "timezone_id": "Asia/Taipei",
            "ignore_https_errors": True
        },
        "navigation_timeout_ms": 30000,
        "wait_until_event": "networkidle",
        "selectors": {
            "product_container": ".product-item",
            "title": ".title",
            "price": ".price",
            "badge": ".badge",
            "sku_attribute": "data-id"
        }
    }
    config_path = os.path.join(output_dir, "playwright_agent_config.json")
    with open(config_path, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, ensure_ascii=False)
    print(f"[2/3] Generated Playwright Config: {config_path}")
    
    # 3. Simulate parsing execution and generate structured JSON output
    # Regex parser for offline standalone reproduction
    cards = re.findall(r'<div class="card product-item" data-id="([^"]+)" data-category="([^"]+)">\s*<div class="title">([^<]+)</div>\s*<div class="badge">([^<]+)</div>\s*<p class="description">([^<]+)</p>\s*<div class="price"[^>]*>([^<]+)</div>\s*<div class="stock-status">([^<]+)</div>', sample_html)
    
    extracted_items = []
    for item in cards:
        sku, cat, title, badge, desc, price_str, stock = item
        price_val = float(re.search(r'[\d\.]+', price_str).group())
        extracted_items.append({
            "sku": sku,
            "title": title.strip(),
            "category": cat.strip(),
            "badge": badge.strip(),
            "description": desc.strip(),
            "price_usd": price_val,
            "stock_status": stock.strip()
        })
    
    output_payload = {
        "scraped_at": datetime.now().isoformat(),
        "total_records": len(extracted_items),
        "source_target": "sample_target_page.html",
        "schema_version": "1.0.0",
        "records": extracted_items
    }
    
    json_path = os.path.join(output_dir, "scraped_products.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(output_payload, f, indent=2, ensure_ascii=False)
    print(f"[3/3] Generated Scraped Dataset: {json_path}")

if __name__ == "__main__":
    generate_web_automation_artifacts()
