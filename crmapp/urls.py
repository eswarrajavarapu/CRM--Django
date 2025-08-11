from django.urls import path
from . import views

urlpatterns = [
  path('', views.home , name='home'),
  path('logout/', views.logout_user, name='logout'),
  path('register/', views.register, name='register'),
  path('record/<int:pk>', views.record, name='record'),
  path('delete/<int:pk>', views.delete, name="delete"),
  path('add_record', views.add_record, name="add_record"),
  path('update_redcord/<int:pk>', views.update_record, name="update_record")
 ]