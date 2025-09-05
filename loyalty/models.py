from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    loyalty_points = models.IntegerField(default=0)
    member_since = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f'{self.user.username} - {self.loyalty_points} puntos'


class Reward(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    points_cost = models.IntegerField()
    image = models.URLField(max_length=500)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f'{self.name} ({self.points_cost} puntos)'


class UserReward(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_rewards')
    reward = models.ForeignKey(Reward, on_delete=models.CASCADE)
    redeemed_at = models.DateTimeField(auto_now_add=True)
    used = models.BooleanField(default=False)
    used_at = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return f'{self.user.username} - {self.reward.name}'


class PointsHistory(models.Model):
    TRANSACTION_TYPES = [
        ('earned', 'Ganados'),
        ('redeemed', 'Canjeados'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='points_history')
    points = models.IntegerField()  # Positivo para ganados, negativo para canjeados
    description = models.CharField(max_length=200)
    transaction_type = models.CharField(max_length=20, choices=TRANSACTION_TYPES)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f'{self.user.username} - {self.points} puntos ({self.transaction_type})'
    
    class Meta:
        ordering = ['-created_at']
