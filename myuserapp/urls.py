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
    path('logout',views.logout),


    path('mailSendprocess',views.mailSendprocess,name='mailSendprocess'),
    path('emaildemo',views.emaildemo, name='emaildemo'),

    path('signup',views.signup),
    path('signupprocess',views.signupprocess),

    path('display-student',views.display_student ),
    path('delete-student/<int:id>/',views.delete_student)
    
]