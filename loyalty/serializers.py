from rest_framework import serializers
from .models import UserProfile, Reward, UserReward, PointsHistory
from django.contrib.auth.models import User


class UserProfileSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = UserProfile
        fields = ['user', 'loyalty_points', 'member_since']
        read_only_fields = ['member_since']


class RewardSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reward
        fields = [
            'id', 'name', 'description', 'points_cost', 
            'image', 'is_active', 'created_at'
        ]
        read_only_fields = ['created_at']


class UserRewardSerializer(serializers.ModelSerializer):
    reward = RewardSerializer(read_only=True)
    reward_id = serializers.IntegerField(write_only=True)
    user = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = UserReward
        fields = [
            'id', 'user', 'reward', 'reward_id', 'redeemed_at', 
            'used', 'used_at'
        ]
        read_only_fields = ['redeemed_at', 'used_at']


class PointsHistorySerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = PointsHistory
        fields = [
            'id', 'user', 'points', 'description', 
            'transaction_type', 'created_at'
        ]
        read_only_fields = ['created_at']


class RedeemRewardSerializer(serializers.Serializer):
    reward_id = serializers.IntegerField()
    
    def validate_reward_id(self, value):
        try:
            reward = Reward.objects.get(id=value, is_active=True)
        except Reward.DoesNotExist:
            raise serializers.ValidationError("Recompensa no encontrada o no activa")
        return value

