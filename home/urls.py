from django.contrib import admin
from django.urls import  path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("",views.index, name="index"),
    path('contact/', views.contact, name='contact'),
    path('about/', views.about, name='about'),
    path('realisations/', views.realisations, name='realisations'),
    path('projets/', views.projets, name='projets'),
    path('gallery/', views.gallery, name='gallery'),
    path('produits/', views.produits, name='produits'),
    path('<str:slug>', views.blog_detail, name= 'blog_detail'),
    path('<slug:slug>/add_comment/', views.add_comment, name='add_comment'),
    path('category/<str:slug>', views.category, name='category'),

]
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
