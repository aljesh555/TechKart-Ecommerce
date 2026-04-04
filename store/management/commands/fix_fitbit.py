from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from store.models import Product
import urllib.request

class Command(BaseCommand):
    help = "Fix Fitbit Sense 2 image"

    def handle(self, *args, **kwargs):
        url = "https://images.unsplash.com/photo-1544117519-31a4b719223d?w=600"
        try:
            product = Product.objects.get(name="Fitbit Sense 2")
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=10) as response:
                image_data = response.read()
            product.image.save("fitbit_sense_2.jpg", ContentFile(image_data), save=True)
            self.stdout.write(self.style.SUCCESS("Fitbit Sense 2 image saved!"))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Failed: {str(e)}"))
