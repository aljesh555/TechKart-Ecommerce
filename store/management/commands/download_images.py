from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
import urllib.request
import time
from store.models import Product

# Real product images mapped by product name
PRODUCT_IMAGES = {
    # Smartphones
    "Samsung Galaxy S24":           "https://images.unsplash.com/photo-1610945415295-d9bbf067e59c?w=600",
    "Apple iPhone 15":              "https://images.unsplash.com/photo-1695048133142-1a20484d2569?w=600",
    "OnePlus 12":                   "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=600",
    "Google Pixel 8":               "https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=600",
    # Laptops
    "Dell XPS 15":                  "https://images.unsplash.com/photo-1593642632559-0c6d3fc62b89?w=600",
    "MacBook Pro 14":               "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=600",
    "ASUS ROG Zephyrus G14":        "https://images.unsplash.com/photo-1603302576837-37561b2e2302?w=600",
    "Lenovo ThinkPad X1 Carbon":    "https://images.unsplash.com/photo-1541807084-5c52b6b3adef?w=600",
    # Headphones
    "Sony WH-1000XM5":              "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600",
    "Apple AirPods Pro 2":          "https://images.unsplash.com/photo-1600294037681-c80b4cb5b434?w=600",
    "Bose QuietComfort 45":         "https://images.unsplash.com/photo-1546435770-a3e426bf472b?w=600",
    "Sennheiser Momentum 4":        "https://images.unsplash.com/photo-1583394838336-acd977736f90?w=600",
    # Smart Watches
    "Apple Watch Series 9":         "https://images.unsplash.com/photo-1579586337278-3befd40fd17a?w=600",
    "Samsung Galaxy Watch 6":       "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600",
    "Garmin Fenix 7":               "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=600",
    "Fitbit Sense 2":               "https://images.unsplash.com/photo-1575311373937-040b8e1fd6b0?w=600",
    # Accessories
    "Anker 65W GaN Charger":        "https://images.unsplash.com/photo-1585771724684-38269d6639fd?w=600",
    "Logitech MX Master 3S":        "https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=600",
    "Samsung 45W USB-C Power Bank": "https://images.unsplash.com/photo-1609091839311-d5365f9ff1c5?w=600",
    "Keychron K2 Mechanical Keyboard": "https://images.unsplash.com/photo-1601445638532-3c6f6c3aa1d6?w=600",
}


class Command(BaseCommand):
    help = "Download product images from Unsplash"

    def handle(self, *args, **kwargs):
        success = 0
        failed = 0

        for product in Product.objects.all():
            url = PRODUCT_IMAGES.get(product.name)

            if not url:
                self.stdout.write(self.style.WARNING(f"  No URL mapped for: {product.name}"))
                failed += 1
                continue

            self.stdout.write(f"Downloading image for: {product.name}")
            try:
                req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req, timeout=10) as response:
                    image_data = response.read()

                filename = f"{product.name.replace(' ', '_').lower()}.jpg"
                product.image.save(filename, ContentFile(image_data), save=True)
                self.stdout.write(self.style.SUCCESS(f"   Saved: {filename}"))
                success += 1
                time.sleep(0.5)

            except Exception as e:
                self.stdout.write(self.style.ERROR(f"   Failed: {str(e)}"))
                failed += 1

        self.stdout.write(self.style.SUCCESS(f"\nDone! {success} images downloaded, {failed} failed."))
