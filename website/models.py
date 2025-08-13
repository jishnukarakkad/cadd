from django.db import models

# 1) Define your choices here:
MODE_CHOICES = [
    ('in_centre', 'In-centre'),
    ('online', 'Online'),
    ('hybrid', 'Hybrid')
]

class Banner(models.Model):
    title = models.CharField(max_length=100, blank=True)
    image = models.ImageField(upload_to='banners/')
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title or f"Banner {self.id}"


class Course(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='courses/')
    price = models.IntegerField()
    duration = models.CharField(max_length=50)
    is_active = models.BooleanField(default=True)
    description = models.TextField(blank=True)

    # 2) Now this will use the choices defined above:
    mode = models.CharField(max_length=20, choices=MODE_CHOICES, default='in_centre')

    def __str__(self):
        return self.title
