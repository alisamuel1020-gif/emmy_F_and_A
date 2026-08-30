from django.db import models


class Product(models.Model):
    class Category(models.TextChoices):
        AGRIC = 'AGRIC', 'Agric'
        FASHION = 'FASHION', 'Fashion'

    name = models.CharField(max_length=120)
    category = models.CharField(max_length=10, choices=Category.choices)
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Price in Naira, e.g. 15000.00",
    )
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='products/')
    is_available = models.BooleanField(
        default=True,
        help_text="Uncheck to hide this product from the site without deleting it.",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def whatsapp_text(self):
        return f"Hello, I'm interested in {self.name} (\u20a6{self.price:,.0f})"
