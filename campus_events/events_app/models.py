from django.db import models
from django.core.exceptions import ValidationError

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(null=True,blank=True)
    
    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Categories"
        
class Event(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    location = models.CharField(max_length=255)
    
    start_datetime = models.DateTimeField()
    end_datetime = models.DateTimeField()
    
    category = models.ForeignKey(Category,on_delete=models.CASCADE)
    
    contact_name = models.TextField(max_length=100)
    contact_email = models.EmailField()
    
    created_at = models.DateTimeField(auto_now_add=True)

    is_approved = models.BooleanField(default=False)
    approved_at = models.DateTimeField(null=True, blank=True)

    def clean(self):
        """
        Validation to make sure end time is after start time
        """
        if self.end_datetime <= self.start_datetime:
            raise ValidationError(
                "End datetime must be later than start datetime."
            )

    def __str__(self):
        return self.title