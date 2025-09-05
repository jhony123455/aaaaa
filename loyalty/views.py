from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.utils import timezone
from .models import UserProfile, Reward, UserReward, PointsHistory
from .serializers import (
    UserProfileSerializer, RewardSerializer, UserRewardSerializer, 
    PointsHistorySerializer, RedeemRewardSerializer
)


class RewardListView(generics.ListAPIView):
    queryset = Reward.objects.filter(is_active=True)
    serializer_class = RewardSerializer


class UserProfileView(generics.RetrieveAPIView):
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]
    
    def get_object(self):
        profile, created = UserProfile.objects.get_or_create(user=self.request.user)
        return profile


class UserRewardsView(generics.ListAPIView):
    serializer_class = UserRewardSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return UserReward.objects.filter(user=self.request.user).order_by('-redeemed_at')


class PointsHistoryView(generics.ListAPIView):
    serializer_class = PointsHistorySerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return PointsHistory.objects.filter(user=self.request.user).order_by('-created_at')


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def redeem_reward(request):
    """Canjear una recompensa por puntos"""
    serializer = RedeemRewardSerializer(data=request.data)
    if serializer.is_valid():
        reward_id = serializer.validated_data['reward_id']
        reward = get_object_or_404(Reward, id=reward_id, is_active=True)
        
        profile = request.user.profile
        
        # Verificar si tiene suficientes puntos
        if profile.loyalty_points < reward.points_cost:
            return Response(
                {'error': f'Puntos insuficientes. Necesitas {reward.points_cost} puntos.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Descontar puntos
        profile.loyalty_points -= reward.points_cost
        profile.save()
        
        # Crear recompensa del usuario
        user_reward = UserReward.objects.create(
            user=request.user,
            reward=reward
        )
        
        # Registrar en el historial
        PointsHistory.objects.create(
            user=request.user,
            points=-reward.points_cost,
            description=f'Canje: {reward.name}',
            transaction_type='redeemed'
        )
        
        return Response(
            UserRewardSerializer(user_reward).data,
            status=status.HTTP_201_CREATED
        )
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(['POST'])
@permission_classes([IsAuthenticated])
def earn_points(request):
    """Suma puntos al usuario autenticado (compra realizada)"""
    points = request.data.get("points", 0)
    description = request.data.get("description", "Compra realizada")

    if not points or int(points) <= 0:
        return Response(
            {"error": "Los puntos deben ser mayores a 0"},
            status=status.HTTP_400_BAD_REQUEST
        )

    profile, created = UserProfile.objects.get_or_create(user=request.user)
    profile.loyalty_points += int(points)
    profile.save()

    # Registrar en el historial
    PointsHistory.objects.create(
        user=request.user,
        points=points,
        description=description,
        transaction_type="earned"
    )

    return Response(
        {"message": f"{points} puntos agregados a {request.user.username}"},
        status=status.HTTP_200_OK
    )



@api_view(['POST'])
@permission_classes([IsAuthenticated])
def use_reward(request, user_reward_id):
    """Marcar una recompensa como utilizada"""
    user_reward = get_object_or_404(
        UserReward, 
        id=user_reward_id, 
        user=request.user, 
        used=False
    )
    
    user_reward.used = True
    user_reward.used_at = timezone.now()
    user_reward.save()
    
    return Response(
        UserRewardSerializer(user_reward).data,
        status=status.HTTP_200_OK
    )


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def add_points(request):
    """Agregar puntos manualmente (solo para staff)"""
    if not request.user.is_staff:
        return Response(
            {'error': 'No tienes permisos para realizar esta acción'},
            status=status.HTTP_403_FORBIDDEN
        )
    
    points = request.data.get('points', 0)
    description = request.data.get('description', 'Puntos agregados manualmente')
    user_id = request.data.get('user_id')
    
    if not user_id or not points:
        return Response(
            {'error': 'user_id y points son requeridos'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    try:
        from django.contrib.auth.models import User
        user = User.objects.get(id=user_id)
        profile = user.profile
        profile.loyalty_points += points
        profile.save()
        
        # Registrar en el historial
        PointsHistory.objects.create(
            user=user,
            points=points,
            description=description,
            transaction_type='earned'
        )
        
        return Response(
            {'message': f'{points} puntos agregados a {user.username}'},
            status=status.HTTP_200_OK
        )
    
    except User.DoesNotExist:
        return Response(
            {'error': 'Usuario no encontrado'},
            status=status.HTTP_404_NOT_FOUND
        )
