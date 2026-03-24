from django.urls import path, include
from users.views import cadastro_form, login_form, logout_form

urlpatterns = [
    path('cadastro/', cadastro_form, name='cadastro'),
    path('login/', login_form, name='login'),
    path('logout/', logout_form, name='logout')
]