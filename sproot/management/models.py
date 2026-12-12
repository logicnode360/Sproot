from django.db import models

# Create your models here.

class Course(models.Model):
    title = models.CharField(max_length=200)
    
    description = models.TextField()
    
    category = models.CharField(max_length=100)
    
    level = models.CharField(max_length=50)
    
    pricing_type = models.CharField(max_length=20)
    
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    thumbnail = models.ImageField(upload_to='course_thumbnails/')

    instructor = models.CharField(max_length=100)

    duration = models.PositiveIntegerField()

    status = models.CharField(max_length=20, default='draft')

    created_at = models.DateTimeField(auto_now_add=True)
    
    duration_unit = models.CharField(max_length=10, default='hours')

    outcomes = models.TextField(blank=True)
    
    def __str__(self):
        return self.title
    
class Lesson(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='lessons'
    )
    
    title = models.TextField(max_length=200)
    
    description = models.TextField(blank=True)
    
    content = models.TextField()
    
    youtube_url = models.URLField(blank=True)
    
    order = models.PositiveIntegerField(default=1)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title