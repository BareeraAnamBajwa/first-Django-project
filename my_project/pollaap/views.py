from django.http import HttpResponse
from django.shortcuts import render
from .models import projecttype
from django.shortcuts import get_object_or_404

# Create your views here.

def all_project(request):
    project = projecttype.objects.all()
    return render(request, 'pollaap/all_project.html',{'project':project} )


def project_detail (request, projects_id):
    projects = get_object_or_404(projecttype, pk = projects_id)
    return render(request, 'pollaap/project_details.html', {'projects': projects})


