from django.contrib import admin
from django.urls import path
from listings import views  

urlpatterns = [
    path('admin/', admin.site.urls),
    path('agents/', views.agent_list, name='agent-list'), 
    path('nouveau-pret/', views.pret_create, name='pret-create'), 
]