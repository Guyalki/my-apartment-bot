#!/usr/bin/env python3
"""
Yad2 Apartment Finder Bot
Scrapes apartment listings from Yad2 and sends new listings to Telegram
"""

import os
import json
import asyncio
import logging
from datetime import datetime
from typing import List, Dict, Optional
from pathlib import Path

from playwright.async_api import async_playwright, Browser, Page, BrowserContext
from playwright_stealth import stealth_async

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class Yad2Scraper:
    """Scraper for Yad2.co.il apartment listings with anti-detection measures"""
    
    def __init__(self, search_url: str):
        self.search_url = search_url
        self.seen_file = Path("seen.json")
        self.seen_ids = self._load_seen_ids()
        
    def _load_seen_ids(self) -> set:
        """Load previously seen apartment IDs from file"""
        if self.seen_file.exists():
            try:
                with open(self.seen_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    return set(data.get('seen_ids', []))
            except Exception as e:
                logger.error(f"Error loading seen IDs: {e}")
                return set()
        return set()
    
    def _save_seen_ids(self):
        """Save seen apartment IDs to file"""
        try:
            with open(self.seen_file, 'w', encoding='utf-8') as f:
                json.dump({
                    'seen_ids': list(self.seen_ids),
                    'last_updated': datetime.now().isoformat()
                }, f, ensure_ascii=False, indent=2)
        except Exception as e:
            logger.error(f"Error saving seen IDs: {e}")
    
    async def create_stealth_context(self, browser: Browser) -> BrowserContext:
        """Create a browser context that mimics a real user"""
        context = await browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            locale='he-IL',
            timezone_id='Asia/Jerusalem',
            geolocation={'longitude': 34.7818, 'latitude': 32.0853},
            permissions=['geolocation'],
            color_scheme='light',
            extra_http_headers={
                'Accept-Language': 'he-IL,he;q=0.9,en-US;q=0.8,en;q=0.7',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
                'Accept-Encoding': 'gzip, deflate, br',
                'DNT': '1',
                'Connection': 'keep-alive',
                'Upgrade-Insecure-Requests': '1'
            }
        )
        return context
    
    async def scrape_page(self, page: Page) -> List[Dict[str, str]]:
        """Scrape apartment listings from a Yad2 page"""
        apartments = []
        
        try:
            # Wait for listings to load
            await page.wait_for_selector('.feeditem', timeout=15000)
            await asyncio.sleep(2)  # Additional wait for dynamic content
            
            # Get all listing items
            listings = await page.query_selector_all('.feeditem')
            logger.info(f"Found {len(listings)} listings on page")
            
            for listing in listings:
                try:
                    # Extract apartment ID from data attribute or link
                    ad_id = None
                    link_element = await listing.query_selector('a[href*="/item/"]')
                    
                    if link_element:
                        href = await link_element.get_attribute('href')
                        if href:
                            # Extract ID from URL
                            parts = href.split('/')
                            for part in parts:
                                if part.isdigit():
                                    ad_id = part
                                    break
                            
                            # Full link
                            full_link = href if href.startswith('http') else f"https://www.yad2.co.il{href}"
                    
                    if not ad_id:
                        continue
                    
                    # Extract price
                    price = "לא צוין"
                    price_element = await listing.query_selector('.price')
                    if price_element:
                        price_text = await price_element.inner_text()
                        price = price_text.strip()
                    
                    # Extract address
                    address = "לא צוינה כתובת"
                    address_element = await listing.query_selector('.address, .subtitle, [class*="address"]')
                    if address_element:
                        address_text = await address_element.inner_text()
                        address = address_text.strip()
                    
                    apartment = {
                        'id': ad_id,
                        'price': price,
                        'address': address,
                        'link': full_link
                    }
                    
                    apartments.append(apartment)
                    logger.debug(f"Scraped apartment: {ad_id} - {address}")
                    
                except Exception as e:
                    logger.warning(f"Error parsing listing: {e}")
                    continue
            
        except Exception as e:
            logger.error(f"Error scraping page: {e}")
        
        return apartments
    
    async def scrape(self) -> List[Dict[str, str]]:
        """Main scraping method with anti-detection measures"""
        new_apartments = []
        
        async with async_playwright() as p:
            try:
                # Launch browser with specific flags to avoid detection
                browser = await p.chromium.launch(
                    headless=True,
                    args=[
                        '--no-sandbox',
                        '--disable-setuid-sandbox',
                        '--disable-dev-shm-usage',
                        '--disable-blink-features=AutomationControlled',
                        '--disable-web-security',
                        '--disable-features=IsolateOrigins,site-per-process'
                    ]
                )
                
                # Create stealth context
                context = await self.create_stealth_context(browser)
                page = await context.new_page()
                
                # Apply playwright-stealth
                await stealth_async(page)
                
                # Navigate with realistic behavior
                logger.info(f"Navigating to: {self.search_url}")
                await page.goto(self.search_url, wait_until='networkidle', timeout=30000)
                
                # Random delay to mimic human behavior
                await asyncio.sleep(2)
                
                # Scrape apartments
                apartments = await self.scrape_page(page)
                
                # Filter new apartments
                for apt in apartments:
                    if apt['id'] not in self.seen_ids:
                        new_apartments.append(apt)
                        self.seen_ids.add(apt['id'])
                        logger.info(f"New apartment found: {apt['id']}")
                
                # Save updated seen IDs
                if new_apartments:
                    self._save_seen_ids()
                    logger.info(f"Found {len(new_apartments)} new apartments")
                else:
                    logger.info("No new apartments found")
                
                await browser.close()
                
            except Exception as e:
                logger.error(f"Scraping error: {e}", exc_info=True)
        
        return new_apartments


class TelegramNotifier:
    """Send notifications to Telegram"""
    
    def __init__(self, bot_token: str, chat_id: str):
        self.bot_token = bot_token
        self.chat_id = chat_id
        self.api_url = f"https://api.telegram.org/bot{bot_token}"
    
    async def send_message(self, text: str):
        """Send a message to Telegram"""
        import aiohttp
        
        try:
            async with aiohttp.ClientSession() as session:
                url = f"{self.api_url}/sendMessage"
                payload = {
                    'chat_id': self.chat_id,
                    'text': text,
                    'parse_mode': 'HTML',
                    'disable_web_page_preview': False
                }
                
                async with session.post(url, json=payload) as response:
                    if response.status == 200:
                        logger.info("Telegram message sent successfully")
                    else:
                        logger.error(f"Telegram API error: {response.status}")
                        
        except Exception as e:
            logger.error(f"Error sending Telegram message: {e}")
    
    async def notify_apartments(self, apartments: List[Dict[str, str]]):
        """Send apartment notifications to Telegram"""
        if not apartments:
            return
        
        for apt in apartments:
            message = (
                f"🏠 <b>דירה חדשה!</b>\n\n"
                f"💰 <b>מחיר:</b> {apt['price']}\n"
                f"📍 <b>כתובת:</b> {apt['address']}\n"
                f"🔗 <b>לינק:</b> <a href='{apt['link']}'>לצפייה במודעה</a>\n"
                f"🆔 <b>מזהה:</b> {apt['id']}"
            )
            
            await self.send_message(message)
            await asyncio.sleep(1)  # Rate limiting between messages


async def main():
    """Main execution function"""
    logger.info("Starting Yad2 Apartment Finder Bot")
    
    # Get environment variables
    search_url = os.getenv('YAD2_SEARCH_URL')
    telegram_token = os.getenv('TELEGRAM_BOT_TOKEN')
    telegram_chat_id = os.getenv('TELEGRAM_CHAT_ID')
    
    # Validate environment variables
    if not search_url:
        logger.error("YAD2_SEARCH_URL environment variable not set")
        return
    
    if not telegram_token or not telegram_chat_id:
        logger.error("Telegram credentials not set")
        return
    
    # Initialize scraper and notifier
    scraper = Yad2Scraper(search_url)
    notifier = TelegramNotifier(telegram_token, telegram_chat_id)
    
    # Scrape apartments
    new_apartments = await scraper.scrape()
    
    # Send notifications
    if new_apartments:
        await notifier.notify_apartments(new_apartments)
        logger.info(f"Sent {len(new_apartments)} notifications")
    else:
        logger.info("No new apartments to notify")
    
    logger.info("Bot execution completed")


if __name__ == "__main__":
    asyncio.run(main())
