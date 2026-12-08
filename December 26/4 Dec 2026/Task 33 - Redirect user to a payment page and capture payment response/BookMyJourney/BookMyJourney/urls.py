"""
URL configuration for BookMyJourney project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from . import views
from accounts import views as account_views
from django.conf import settings
from django.conf.urls.static import static



urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),          # Root URL (e.g., http://127.0.0)
    path('about/', views.about, name='about'), 
    path('packages/', views.packages, name='packages'),
      path('register/', account_views.register, name='register'),
      path('login/', account_views.login, name='login'),
    path('logout/', account_views.logout, name='logout'),
    path('reset-password/', account_views.resetpwd, name='resetpwd'),

path(
    'reset-password/<uuid:token>/',
    account_views.set_new_password,
    name='set_new_password'
),
path(
    'packages/<int:package_id>/',
    views.package_detail,
    name='package_detail'
),
path(
    'packages/<int:package_id>/book/',
    views.book_tour,
    name='book_tour'
),

path(
    'payment/verify/<int:booking_id>/',
    views.verify_payment,
    name='verify_payment'
),
]

urlpatterns += static(
    settings.MEDIA_URL,
    document_root=settings.MEDIA_ROOT
)
