from django.db import models

class Farmer(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    village = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name


class Mentor(models.Model):
    MODE_CHOICES = (
        ('Online', 'Online'),
        ('Offline', 'Offline'),
    )

    name = models.CharField(max_length=100)
    expertise = models.CharField(max_length=200)
    mode = models.CharField(max_length=10, choices=MODE_CHOICES)
    district = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    
    def __str__(self):
        return self.name


class Schemes(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    eligibility = models.TextField()
    link = models.URLField()
    
    def __str__(self):
        return self.title


class Worker(models.Model):
    name = models.CharField(max_length=100)
    skill = models.CharField(max_length=200)
    experience = models.IntegerField() 
    district = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    
    def __str__(self):
        return self.name


class Booking(models.Model):
    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE)
    mentor = models.ForeignKey(Mentor, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=20, default='pending')
    
    def __str__(self):
        return f"{self.farmer} - {self.mentor}"
    
class Register(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField()
    password = models.CharField(max_length=100)    
    
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name    
    