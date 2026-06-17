from . import views
from django.urls import path

urlpatterns=[
    path('',views.homepage),
    path('homepage',views.homepage),
    path('aboutpage',views.aboutpage),
    path('contactpage',views.contactpage),
    path('collection',views.collection),
    path('contactprocess',views.contactprocess)
]