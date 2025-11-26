
from django.urls import path
from .import views

urlpatterns = [
   
    path('',views.all_project, name= "all_project"),
    path('<int:projects_id>/',views.project_detail, name = 'project_detail'),
    
]
