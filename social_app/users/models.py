from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission

# Custom User model (extends Django's default user)
class CustomUser(AbstractUser):
    bio = models.TextField(blank=True)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)

    groups = models.ManyToManyField(
        Group,
        related_name='customuser_set',  # Avoids clash with default auth.User.groups
        blank=True,
        help_text='The groups this user belongs to.',
        verbose_name='groups'
    )

    user_permissions = models.ManyToManyField(
        Permission,
        related_name='customuser_set',  # Avoids clash with default auth.User.user_permissions
        blank=True,
        help_text='Specific permissions for this user.',
        verbose_name='user permissions'
    )

    def __str__(self):
        return self.username

# Follower model (who follows whom)
class Follower(models.Model):
    follower = models.ForeignKey('CustomUser', related_name='following', on_delete=models.CASCADE)
    following = models.ForeignKey('CustomUser', related_name='followers', on_delete=models.CASCADE)

    class Meta:
        unique_together = ('follower', 'following')

    def __str__(self):
        return f"{self.follower.username} follows {self.following.username}"
