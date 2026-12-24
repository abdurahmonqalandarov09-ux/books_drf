from django.urls import path
from .views import *

urlpatterns = [
    path('register/', RegisterAPIView.as_view(), name='reg'),
    path('login/', LoginAPIView.as_view(), name='login'),
    path('logout/', LogoutAPIView.as_view(), name='logout'),
    path('create_author/', CreateAuthorAPIView.as_view(), name='create_author'),
    path('read_author/', ReadAuthorAPIView.as_view(), name='read_author'),
    path('update_delete/<int:id>/', UpdateDeleteAuthorAPIView.as_view(), name='update_delete_author'),
    path('create_book/', BookCreateAPIView.as_view(), name='create_book'),
    path('read_book/', BookReadAPIView.as_view(), name='read_book'),
    path('update_delete/<int:id>/', BookUpdateDeleteAPIView.as_view(), name='update_delete_book')
]
