from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions
from django.contrib.auth import get_user_model
from django.db.models import Sum
from django.utils import timezone
from datetime import timedelta
from payments.models import Payment, Subscription

User = get_user_model()


class DashboardStatsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        now = timezone.now()
        last_30_days = now - timedelta(days=30)
        total_users = User.objects.count()
        new_users = User.objects.filter(created_at__gte=last_30_days).count()
        active_subs = Subscription.objects.filter(status='active').count()
        total_revenue = Payment.objects.filter(status='succeeded').aggregate(t=Sum('amount'))['t'] or 0
        revenue_month = Payment.objects.filter(status='succeeded', created_at__gte=last_30_days).aggregate(t=Sum('amount'))['t'] or 0
        return Response({
            'total_users': total_users,
            'new_users_this_month': new_users,
            'active_subscriptions': active_subs,
            'total_revenue': float(total_revenue),
            'revenue_this_month': float(revenue_month),
            'generated_at': now,
        })


class RecentUsersView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        from users.serializers import UserSerializer
        users = User.objects.order_by('-created_at')[:10]
        return Response(UserSerializer(users, many=True).data)


class RevenueChartView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        now = timezone.now()
        data = []
        for i in range(6):
            month_start = (now - timedelta(days=30 * i)).replace(day=1)
            month_end = (month_start + timedelta(days=32)).replace(day=1)
            revenue = Payment.objects.filter(
                status='succeeded', created_at__gte=month_start, created_at__lt=month_end
            ).aggregate(t=Sum('amount'))['t'] or 0
            data.append({'month': month_start.strftime('%B %Y'), 'revenue': float(revenue)})
        return Response(data[::-1])