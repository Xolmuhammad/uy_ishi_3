from django.db import models

class Brand(models.Model):
    name = models.CharField(max_length=255,unique=True)

    def __str__(self):
        return self.name

class Car(models.Model):
    name = models.CharField(max_length=255)
    izoh = models.TextField(blank=True,null=True)
    narx = models.DecimalField(max_digits=20,decimal_places=2)
    rasm = models.ImageField(upload_to="images/",blank=True,null=True)
    video = models.FileField(upload_to="videos/",blank=True,null=True)
    sotib_olganlar = models.IntegerField(default=0)
    yili = models.DateTimeField(auto_now_add=True)
    published = models.BooleanField(default=True)
    category = models.ForeignKey(Brand,on_delete=models.CASCADE)

    def __str__(self):
        return self.name

# Create your models here.
