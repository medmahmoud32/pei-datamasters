"""
URL configuration for pei project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.urls import path, include
from django.contrib import admin
from datamasters import views
from datamasters.views import predict_view,detect_objects_real_time

urlpatterns = [
    path('admin/', admin.site.urls),
    #path('datamasters/', include('datamasters.urls')),
    path('', views.home, name='home'),
    path('predict/', views.prediction, name='predict'),
    path('show_result/<prediction>/', views.show_result, name='show_result'),
    path('about/',views.about, name='about'),
    path('prediction/', predict_view, name='prediction'),
    path('predict_image/', views.predict_image, name='predict_image'),
    #path('live_feed/', views.live_feed, name='live_feed'),
    #path('capture_video/', views.capture_video, name='capture_video'),
    #path('capture_video/', views.CaptureVideoView.as_view(), name='capture_video'),
    #path('display_prediction/', views.DisplayPredictionView.as_view(), name='display_prediction'),
    #path('detect-objects/', views.detect_objects_view, name='detect_objects'),
    #path('realtime-detection/', views.realtime_detection_view, name='realtime_detection'),
    #path('detect-objects/', detect_objects, name='detect_objects'),
    path('detect_objects_real_time/', detect_objects_real_time, name='detect_objects_real_time'),
    #path('show_prediction_results/', show_prediction_results, name='show_prediction_results'),
    #path('get_saved_predictions/', get_saved_predictions, name='get_saved_predictions'),

   
]

