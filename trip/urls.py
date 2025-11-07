from django.urls import path 
from . import views
from django.conf import settings
from django.conf.urls.static import static

 
urlpatterns = [
    path('dashboard/',views.dashboard_view,name = 'home'),  
    path('',views.welcome_view,name = 'welcome'),  
    path('new_trip',views.add_trip,name = 'new_trip'), 
    path('register', views.register_view, name = "register"),
    path('login', views.login_view, name = "login")
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

