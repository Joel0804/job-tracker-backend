from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ApplicationViewSet, login, register, logout

router = DefaultRouter()
router.register('applications', ApplicationViewSet, basename='application')
urlpatterns = [
    path('', include(router.urls)),
    path('login/', login),
    path('register/', register), 
    path('logout/', logout), 
]