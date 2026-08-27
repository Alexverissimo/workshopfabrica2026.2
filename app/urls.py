from django.urls import path
from . import views


urlpatterns = [

    path(
        '',
        views.home,
        name='home'
    ),

    path(
        'usuarios/novo/',
        views.criar_usuario,
        name='criar_usuario'
    ),

    path(
        'login/',
        views.login_usuario,
        name='login'
    ),
    path(
        'logout/',
        views.logout_usuario,
        name='logout'
    ),
    path(
    'area/',
    views.area_usuario,
    name='area_usuario'
),

]
