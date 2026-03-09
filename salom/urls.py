from django.urls import path
from .views import home,create,update,delete
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('',home,name='home'),
    path('create/',create,name='make-list'),
    path('update/<int:id>/', update, name='update-list'),
    path('delete/<int:id>/',delete,name='delete-list')
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
