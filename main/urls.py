from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),             # home page
    path('about/', views.about, name='about'),     # about page
    path('schools/', views.schools, name='schools'),   # schools page
    path('library/', views.library, name='library'),   # library page
    path('pricing/', views.pricing, name='pricing'),   # pricing page
    path('login/', views.login_view, name='login'),    # login page
]
