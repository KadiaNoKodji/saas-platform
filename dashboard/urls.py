from django.urls import path
from . import views

urlpatterns = [
    path('stats/', views.DashboardStatsView.as_view(), name='dashboard_stats'),
    path('recent-users/', views.RecentUsersView.as_view(), name='recent_users'),
    path('revenue-chart/', views.RevenueChartView.as_view(), name='revenue_chart'),
]