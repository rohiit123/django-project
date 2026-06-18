from . import views
from django.urls import path

urlpatterns=[
    path('',views.homepage),
    path('homepage',views.homepage),
    path('aboutpage',views.aboutpage),
    path('contactpage',views.contactpage),
    path('collection',views.collection),
    path('contactprocess',views.contactprocess),
    path('SaveSession',views.SaveSessionData),
    path('getSession',views.getsession),
    path('remove',views.removeSession),
    path('login',views.loginpage),
    path('loginprocess',views.loginprocess),
    path('dashboard',views.dashboard),
    path('logout',views.logout)
]