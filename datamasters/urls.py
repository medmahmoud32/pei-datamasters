# Dans 'myapp/urls.py'
from django.urls import path,include
from . import views
from .views import predict_view
from django.contrib import admin




urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('predict/', views.prediction, name='predict'),
    path('result',views.prediction, name='result'),
    path('get/',views.homei, name='get'),
    path('get_data/',views.homei, name='get_data'),
    path('prediction/', predict_view, name='prediction'),
]
