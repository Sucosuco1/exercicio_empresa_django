from django.urls import path
from accounts.views.accounts import index, login_view, logout_view, gerencia_view, home_view, pagina_inicial, admin_view, perfil

urlpatterns = [
    path('', index, name='index'),
    path('home/', home_view, name='home'),
    path('gerencia/', gerencia_view, name='gerencia'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('comum/', pagina_inicial, name='comum'),
    path('admin/', admin_view, name='admin' ),
    path('profile/', perfil, name='profile')
]