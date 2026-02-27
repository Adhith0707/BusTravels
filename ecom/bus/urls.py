from django.urls import path
from . import views
urlpatterns=[
    path('',views.home,name="home"),
    path('login/',views.login_view,name="login"),
    path('register/',views.register_view,name="register"),
    path('admin_dashboard/', views.admin_dashboard, name="admin_dashboard"),
    path('logout/',views.logout_view,name="logout"),
    path('userdashboard/', views.user_dashboard, name="user_dashboard"),
    path('add-bus/', views.create_bus, name='create_bus'),
    path('users/', views.users_list, name='users_list'),
    path('user-dashboard/', views.user_dashboard, name='user_dashboard'),
    path('book/<int:bus_id>/', views.create_booking, name='create_booking'),
    path('view-buses/', views.view_buses, name='view_buses'), 
    path('my-bookings/', views.my_bookings, name='my_bookings'),

]
