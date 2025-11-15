from django.db import models
from django.contrib.auth.models import User
from PIL import Image

# Create your models here.
class Task(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    is_completed = models.BooleanField(default= False
                                       )
    user = models.ForeignKey(User, on_delete= models.CASCADE, null= True, blank= True)


    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['is_completed']


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete= models.CASCADE)
    avatar = models.ImageField(default= "avatar.jpg", upload_to= "avatars")

    def __str__(self):
        return self.user.username
    

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        # resize the image
        img = Image.open(self.avatar.path)

        if img.width > 300 or img.height > 300:
            img.thumbnail((300,300))
            img.save(self.avatar.path)

