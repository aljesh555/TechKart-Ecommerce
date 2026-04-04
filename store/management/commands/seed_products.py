from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from store.models import Category, Product
import base64

TINY_PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="
)

PRODUCTS = {
    "Smartphones": [
        {"name": "Samsung Galaxy S24", "price": 85000, "description": "The Samsung Galaxy S24 delivers a flagship experience with Snapdragon 8 Gen 3 processor, vibrant 6.2-inch AMOLED display, and advanced triple camera system.", "tags": "samsung, android, snapdragon, 5g, amoled, flagship, smartphone, galaxy", "specifications": {"Display": "6.2 inch FHD+ AMOLED 120Hz", "Processor": "Snapdragon 8 Gen 3", "RAM": "8GB", "Storage": "128GB", "Rear Camera": "50MP + 10MP + 12MP", "Front Camera": "12MP", "Battery": "4000 mAh", "OS": "Android 14", "5G": "Yes"}},
        {"name": "Apple iPhone 15", "price": 110000, "description": "The Apple iPhone 15 features the powerful A16 Bionic chip, a stunning 6.1-inch Super Retina XDR display, and a 48MP main camera with next-generation portrait mode.", "tags": "apple, iphone, ios, 5g, a16bionic, flagship, smartphone, camera", "specifications": {"Display": "6.1 inch Super Retina XDR OLED", "Processor": "Apple A16 Bionic", "RAM": "6GB", "Storage": "128GB", "Rear Camera": "48MP + 12MP", "Front Camera": "12MP TrueDepth", "Battery": "3877 mAh", "OS": "iOS 17", "5G": "Yes"}},
        {"name": "OnePlus 12", "price": 74000, "description": "OnePlus 12 brings flagship-level power with Snapdragon 8 Gen 3, a smooth 120Hz LTPO AMOLED display, and Hasselblad-tuned cameras with 100W fast charging.", "tags": "oneplus, android, snapdragon, 5g, amoled, fast charging, smartphone", "specifications": {"Display": "6.82 inch QHD+ LTPO AMOLED 120Hz", "Processor": "Snapdragon 8 Gen 3", "RAM": "12GB", "Storage": "256GB", "Rear Camera": "50MP + 48MP + 64MP", "Front Camera": "32MP", "Battery": "5400 mAh", "Charging": "100W SUPERVOOC", "OS": "Android 14", "5G": "Yes"}},
        {"name": "Google Pixel 8", "price": 79000, "description": "Google Pixel 8 is powered by the Google Tensor G3 chip with a 50MP camera and 7 years of OS updates.", "tags": "google, pixel, android, tensor, 5g, ai, camera, smartphone", "specifications": {"Display": "6.2 inch OLED 120Hz", "Processor": "Google Tensor G3", "RAM": "8GB", "Storage": "128GB", "Rear Camera": "50MP + 12MP", "Front Camera": "10.5MP", "Battery": "4575 mAh", "OS": "Android 14", "5G": "Yes"}},
    ],
    "Laptops": [
        {"name": "Dell XPS 15", "price": 195000, "description": "The Dell XPS 15 is a powerhouse ultrabook featuring a 15.6-inch OLED display, Intel Core i7 processor, and NVIDIA RTX 4060 GPU.", "tags": "dell, laptop, intel, rtx, oled, ultrabook, creator, windows", "specifications": {"Display": "15.6 inch 3.5K OLED Touch", "Processor": "Intel Core i7-13700H", "RAM": "16GB DDR5", "Storage": "512GB NVMe SSD", "GPU": "NVIDIA RTX 4060 8GB", "Battery": "86Wh", "OS": "Windows 11 Home", "Weight": "1.86 kg"}},
        {"name": "MacBook Pro 14", "price": 235000, "description": "The MacBook Pro 14 with Apple M3 Pro chip delivers exceptional performance with up to 22 hours battery life and Liquid Retina XDR display.", "tags": "apple, macbook, m3, macos, creator, ultrabook, laptop, pro", "specifications": {"Display": "14.2 inch Liquid Retina XDR", "Processor": "Apple M3 Pro", "RAM": "18GB Unified Memory", "Storage": "512GB SSD", "GPU": "18-core GPU", "Battery": "Up to 22 hours", "OS": "macOS Sonoma", "Weight": "1.61 kg"}},
        {"name": "ASUS ROG Zephyrus G14", "price": 155000, "description": "The ROG Zephyrus G14 is a compact gaming powerhouse with AMD Ryzen 9 and RTX 4060 in a slim 14-inch chassis with 165Hz QHD display.", "tags": "asus, rog, gaming, amd, ryzen, rtx, laptop, qhd, 165hz", "specifications": {"Display": "14 inch QHD+ 165Hz", "Processor": "AMD Ryzen 9 7940HS", "RAM": "16GB DDR5", "Storage": "1TB NVMe SSD", "GPU": "NVIDIA RTX 4060 8GB", "Battery": "73Wh", "OS": "Windows 11 Home", "Weight": "1.65 kg"}},
        {"name": "Lenovo ThinkPad X1 Carbon", "price": 175000, "description": "The ThinkPad X1 Carbon Gen 11 is the ultimate business ultrabook at just 1.12kg with Intel vPro for enterprise-grade security.", "tags": "lenovo, thinkpad, business, intel, ultrabook, laptop, vpro, lightweight", "specifications": {"Display": "14 inch 2.8K OLED 90Hz", "Processor": "Intel Core i7-1365U vPro", "RAM": "16GB LPDDR5", "Storage": "512GB NVMe SSD", "GPU": "Intel Iris Xe", "Battery": "57Wh", "OS": "Windows 11 Pro", "Weight": "1.12 kg"}},
    ],
    "Headphones": [
        {"name": "Sony WH-1000XM5", "price": 32000, "description": "Sony WH-1000XM5 offers industry-leading noise cancellation with 8 microphones, 30-hour battery and crystal-clear call quality.", "tags": "sony, headphones, noise cancelling, wireless, bluetooth, anc, premium, audio", "specifications": {"Type": "Over-Ear", "Driver": "30mm", "Noise Cancellation": "Yes (8 mics)", "Battery Life": "30 hours", "Charging": "USB-C", "Bluetooth": "5.2", "Weight": "250g"}},
        {"name": "Apple AirPods Pro 2", "price": 27000, "description": "AirPods Pro 2nd generation features H2 chip for Active Noise Cancellation, Transparency mode and personalized Spatial Audio.", "tags": "apple, airpods, earbuds, anc, wireless, bluetooth, spatial audio, ios", "specifications": {"Type": "In-Ear", "Chip": "Apple H2", "Noise Cancellation": "Active Noise Cancellation", "Battery Life": "6 hours (30 with case)", "Charging": "MagSafe / USB-C", "Bluetooth": "5.3", "Water Resistance": "IPX4"}},
        {"name": "Bose QuietComfort 45", "price": 29000, "description": "The Bose QuietComfort 45 delivers legendary noise cancellation in a lightweight design with 24-hour battery life and Aware mode.", "tags": "bose, headphones, noise cancelling, wireless, bluetooth, anc, travel, audio", "specifications": {"Type": "Over-Ear", "Noise Cancellation": "Bose Proprietary ANC", "Battery Life": "24 hours", "Charging": "USB-C", "Bluetooth": "5.1", "Foldable": "Yes", "Weight": "238g"}},
        {"name": "Sennheiser Momentum 4", "price": 34000, "description": "The Sennheiser Momentum 4 combines audiophile-grade sound with adaptive noise cancellation and a massive 60-hour battery life.", "tags": "sennheiser, headphones, audiophile, wireless, anc, bluetooth, premium, audio", "specifications": {"Type": "Over-Ear", "Driver": "42mm", "Noise Cancellation": "Adaptive ANC", "Battery Life": "60 hours", "Charging": "USB-C", "Bluetooth": "5.2", "Weight": "293g"}},
    ],
    "Smart Watches": [
        {"name": "Apple Watch Series 9", "price": 55000, "description": "Apple Watch Series 9 features the S9 chip, always-on Retina display, and advanced health sensors including ECG and blood oxygen.", "tags": "apple, smartwatch, ios, ecg, health, fitness, gps, series9", "specifications": {"Display": "45mm Always-On Retina LTPO OLED", "Chip": "Apple S9", "Health Sensors": "ECG, Blood Oxygen, Temperature", "GPS": "Yes", "Battery Life": "18 hours", "Water Resistance": "50 metres", "OS": "watchOS 10"}},
        {"name": "Samsung Galaxy Watch 6", "price": 38000, "description": "Galaxy Watch 6 features advanced BioActive sensor for body composition analysis and improved sleep tracking with Wear OS.", "tags": "samsung, smartwatch, android, wear os, health, fitness, ecg, galaxy", "specifications": {"Display": "44mm Super AMOLED", "Processor": "Exynos W930", "Health Sensors": "ECG, Blood Oxygen, Body Composition", "GPS": "Yes", "Battery Life": "40 hours", "Water Resistance": "5ATM + IP68", "OS": "Wear OS 4"}},
        {"name": "Garmin Fenix 7", "price": 72000, "description": "The Garmin Fenix 7 is the ultimate multisport GPS smartwatch for athletes with solar charging and over 60 sports modes.", "tags": "garmin, smartwatch, gps, sports, fitness, solar, outdoor, multisport", "specifications": {"Display": "1.3 inch MIP Touchscreen", "GPS": "Multi-band GPS + GLONASS", "Battery Life": "18 days (57 days solar)", "Sports Modes": "60+", "Health Sensors": "Heart Rate, SpO2, Stress", "Water Resistance": "10ATM", "Weight": "79g"}},
        {"name": "Fitbit Sense 2", "price": 24000, "description": "Fitbit Sense 2 is a health smartwatch with EDA stress tracking, ECG, skin temperature sensor and 6-day battery life.", "tags": "fitbit, smartwatch, health, stress, ecg, fitness, sleep, google", "specifications": {"Display": "AMOLED Touchscreen", "Health Sensors": "ECG, EDA Stress, Skin Temp, SpO2", "GPS": "Built-in", "Battery Life": "6 days", "Water Resistance": "50 metres", "Connectivity": "Bluetooth, Wi-Fi, NFC", "Weight": "45.9g"}},
    ],
    "Accessories": [
        {"name": "Anker 65W GaN Charger", "price": 3500, "description": "Anker 65W GaN charger powers your laptop, phone and tablet simultaneously with 3 ports and GaN technology making it 50% smaller.", "tags": "anker, charger, gan, usb-c, fast charging, accessories, laptop, phone", "specifications": {"Output Power": "65W Total", "Ports": "2x USB-C + 1x USB-A", "Technology": "GaN II", "USB-C 1": "45W max", "USB-C 2": "20W max", "USB-A": "12W max", "Compatibility": "Universal"}},
        {"name": "Logitech MX Master 3S", "price": 12500, "description": "The MX Master 3S is Logitech most advanced productivity mouse with 8000 DPI sensor and MagSpeed scroll wheel connecting up to 3 devices.", "tags": "logitech, mouse, wireless, bluetooth, productivity, accessories, office", "specifications": {"DPI": "200 - 8000 DPI", "Buttons": "7 programmable", "Connectivity": "Bluetooth + USB Receiver", "Multi-device": "Up to 3 devices", "Battery Life": "70 days", "Charging": "USB-C", "Weight": "141g"}},
        {"name": "Samsung 45W USB-C Power Bank", "price": 6500, "description": "Samsung 45W Power Bank with 20000mAh capacity charges your laptop and phone simultaneously with dual USB-C ports.", "tags": "samsung, power bank, usb-c, fast charging, portable, accessories, 20000mah", "specifications": {"Capacity": "20000 mAh", "Output": "45W USB-C (max)", "Ports": "2x USB-C + 1x USB-A", "Input": "45W USB-C", "Simultaneous Charging": "Yes", "Compatibility": "Laptop, phone, tablet", "Weight": "349g"}},
        {"name": "Keychron K2 Mechanical Keyboard", "price": 9500, "description": "The Keychron K2 is a compact 75% wireless mechanical keyboard with hot-swappable switches, RGB backlight and multi-device Bluetooth.", "tags": "keychron, keyboard, mechanical, wireless, bluetooth, rgb, accessories, mac, windows", "specifications": {"Layout": "75% Compact", "Switches": "Hot-swappable Gateron", "Connectivity": "Bluetooth 5.1 + USB-C wired", "Multi-device": "Up to 3 devices", "Backlight": "RGB", "Battery": "4000 mAh", "Compatibility": "Mac + Windows", "Weight": "870g"}},
    ],
}


class Command(BaseCommand):
    help = "Seed 20 products (4 per category) with placeholder images"

    def handle(self, *args, **kwargs):
        created_count = 0
        skipped_count = 0

        for category_name, products in PRODUCTS.items():
            try:
                category = Category.objects.get(name=category_name)
            except Category.DoesNotExist:
                self.stdout.write(self.style.WARNING(f"  WARNING: Category '{category_name}' not found - skipping."))
                continue

            self.stdout.write(f"\nCategory: {category_name}")

            for data in products:
                if Product.objects.filter(name=data["name"]).exists():
                    self.stdout.write(f"   Already exists: {data['name']}")
                    skipped_count += 1
                    continue

                product = Product(
                    name=data["name"],
                    price=data["price"],
                    category=category,
                    description=data["description"],
                    tags=data["tags"],
                    specifications=data["specifications"],
                )
                image_file = ContentFile(TINY_PNG, name="placeholder.png")
                product.image.save(image_file.name, image_file, save=False)
                product.save()
                self.stdout.write(self.style.SUCCESS(f"   Created: {data['name']}"))
                created_count += 1

        self.stdout.write(self.style.SUCCESS(f"\nDone! {created_count} products created, {skipped_count} skipped."))
