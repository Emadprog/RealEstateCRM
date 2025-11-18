from django.db import models

class Property(models.Model):
    title = models.CharField(max_length=200)
    address = models.TextField()
    property_type = models.CharField(max_length=50)  # شقة، فيلا، مكتب...
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.title} - {self.address}"
