from django.urls import path
from . import views

urlpatterns = [
    path('plans/', views.PlanListView.as_view(), name='plan_list'),
    path('my-subscription/', views.MySubscriptionView.as_view(), name='my_subscription'),
    path('my-payments/', views.MyPaymentsView.as_view(), name='my_payments'),
    path('create-checkout/', views.CreateCheckoutSessionView.as_view(), name='create_checkout'),
    path('webhook/', views.stripe_webhook, name='stripe_webhook'),
]