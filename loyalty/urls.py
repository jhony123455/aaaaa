from django.urls import path
from . import views

urlpatterns = [
    # Recompensas
    path('rewards/', views.RewardListView.as_view(), name='reward-list'),
    path('rewards/redeem/', views.redeem_reward, name='redeem-reward'),
    
    # Perfil de usuario
    path('profile/', views.UserProfileView.as_view(), name='user-profile'),
    
    # Recompensas del usuario
    path('user-rewards/', views.UserRewardsView.as_view(), name='user-rewards'),
    path('user-rewards/<int:user_reward_id>/use/', views.use_reward, name='use-reward'),
    
    # Historial de puntos
    path('points-history/', views.PointsHistoryView.as_view(), name='points-history'),
    path('points/add/', views.add_points, name='add-points'),
    path("points/earn/", views.earn_points, name="earn-points"),

]

