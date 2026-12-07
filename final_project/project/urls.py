from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [

    path('', auth_views.LoginView.as_view(template_name='login.html', redirect_authenticated_user=True), name='login'),


    path('logout/', auth_views.LogoutView.as_view(), name='logout'),


    path('register/', views.register_view, name='register'),


    path('dashboard/', views.dashboard_view, name='dashboard'),
    path("entries/", views.entries_list_view, name="entries_list"),
    path("delete_entry/<int:entry_id>/", views.delete_entry_view, name="delete_entry"),
    path("informations/", views.update_informations_view, name='informations'),

]
