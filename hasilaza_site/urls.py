"""
URL configuration for hasilaza_site project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from django.conf import settings
from django.conf.urls.static import static
from core.views import home, about, catalogue, contact  # Assure-toi que ces vues sont importées

urlpatterns = [
    path('secret-admin-panel/', admin.site.urls),  # Au lieu de 'admin/',
    path('', home, name='home'),  # Racine = Accueil (corrige le 404)
    path('about/', about, name='about'),
    path('catalogue/', catalogue, name='catalogue'),
    path('contact/', contact, name='contact'),
]

# Support media (images uploadées dans l'admin) et static en local
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)