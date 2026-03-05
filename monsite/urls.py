from django.contrib import admin
from django.urls import path
from listings import views
from django.contrib.auth import views as auth_views 


urlpatterns = [
    path('admin/', admin.site.urls),
    path('agents/', views.agent_list, name='agent-list'), 
    path('nouveau-pret/', views.pret_create, name='pret-create'), 
    path('login/', auth_views.LoginView.as_view(template_name='listings/login.html'), name='login'),
]                