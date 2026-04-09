from django.urls import path
from . import views


urlpatterns = [
    path('new/', views.ActionsView),
    path('update/', views.update),
    path('edit/<int:id>', views.edit),
    path('delete/<int:id>', views.delete),
]