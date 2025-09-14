"""
URL configuration for content_management_site project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from main.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_page, name='home_page'),
    path('home_page/', home_page, name='home_page'),
    path('net_papers/', net_papers, name='net_papers'),
    path('gset_papers/',gset_papers, name='gset_papers'),
    path('competitive_papers/',competitive_papers, name='competitive_papers'),
    path('short_content/',short_content, name='short_content'),
    path('news/',news, name='news'),
    path('news/<int:item_id>/', news, name='news'), 
    path('quiz/',quiz, name='quiz'),
    path('open_access_resources/',open_access_resources, name='open_access_resources'),
    path('other_resources/',other_resources, name='other_resources'),
    path('LIS_resources/',LIS_resources, name='LIS_resources'),
    path('net-pdf-viewer/<int:paper_id>/', net_pdf_viewer, name='net_pdf_viewer'),
    path('GSET-pdf-viewer/<int:paper_id>/', GSET_pdf_viewer, name='GSET_pdf_viewer'),
    path('Competitive-pdf-viewer/<int:paper_id>/', Competitive_pdf_viewer, name='Competitive_pdf_viewer'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
