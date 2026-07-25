from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_delete,pre_save
from django.dispatch import receiver
import os
# Create your models here.
class Post(models.Model):
    title=models.CharField(max_length=200)
    content=models.TextField()
    date=models.DateTimeField(auto_now_add=True)
    pic=models.ImageField(null=True,blank=True,upload_to='post_pics/')
    author=models.ForeignKey(User,on_delete=models.CASCADE)
    def __str__(self):
        return self.title
    
@receiver(post_delete,sender=Post)
def delete_image_on_delete(sender,instance,**kwargs):
    if instance.pic:
        if os.path.isfile(instance.pic.path):
            os.remove(instance.pic.path)
@receiver(pre_save,sender=Post)
def delete_image_on_change(sender,instance,**kwargs):
    if not instance.pk:
        return False
    try:
        old_post=sender.objects.get(pk=instance.pk)
    except sender.DoesNotExist:
        return False
    old_image=old_post.pic
    new_image=instance.pic
    if old_image != new_image:
        os.remove(old_image.path)