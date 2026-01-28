from django.db import models
from django.contrib.auth.models import AbstractUser



class User(AbstractUser):
    email = models.EmailField(unique=True)
    ism = models.CharField(max_length=100)
    royxatdan_otgan_sana = models.DateTimeField(auto_now_add=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.ism



class Project(models.Model):
    nomi = models.CharField(max_length=200)
    tavsifi = models.TextField()
    egasi = models.ForeignKey(User, on_delete=models.CASCADE, related_name='projects')
    yaratilgan_sana = models.DateTimeField(auto_now_add=True)






class Task(models.Model):

    STATUS_CHOICES = [
        ('new', 'Yangi'),
        ('progress', 'Jarayonda'),
        ('done', 'Bajarilgan'),
    ]

    PRIORITY_CHOICES = [
        ('low', 'Past'),
        ('medium', 'O‘rtacha'),
        ('high', 'Yuqori'),
    ]

    nomi = models.CharField(max_length=200)
    tavsifi = models.TextField()
    holati = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    ustuvorligi = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='medium')

    loyiha = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='tasks')
    ijrochi = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='tasks')

    muddat = models.DateTimeField()

    def __str__(self):
        return self.nomi    