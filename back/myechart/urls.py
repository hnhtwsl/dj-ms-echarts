from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='myechart-page'),
    path('login/', views.login_view, name='myechart-login'),
    path('data/', views.chart_data, name='myechart-data'),
    path('logout/', views.logout_view, name='myechart-logout'),
]
