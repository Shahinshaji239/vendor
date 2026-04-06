from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator


class Product(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0.01, message="Price must be greater than 0.")]
    )
    stock = models.IntegerField(
        validators=[MinValueValidator(0, message="Stock cannot be negative.")]
    )
    description = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    vendor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='products')

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.vendor.username})"
