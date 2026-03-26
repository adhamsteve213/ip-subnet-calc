from django.urls import path
from . import views

app_name = 'ipcalc'

urlpatterns = [
    path('', views.IPCalculatorView.as_view(), name='calculator'),
    path('subnetting/', views.SubnettingView.as_view(), name='subnetting'),
    path('api/tools/', views.IPToolsAPIView.as_view(), name='api_tools'),
]

