from django.db import models
from PIL import Image, ImageEnhance
from django.db import models

# Create your models here.
class photos(models.Model):
    image=models.ImageField(upload_to="")
    caption = models.CharField(max_length=255)
    uploaded_at = models.DateTimeField(auto_now_add=True)


class Photo(models.Model):
    image = models.ImageField(upload_to='photos/')

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        img_path = self.image.path
        img = Image.open(img_path)

        enhancer = ImageEnhance.Contrast(img)
        img = enhancer.enhance(1.3)

        enhancer = ImageEnhance.Sharpness(img)
        img = enhancer.enhance(1.5)

        img.save(img_path)