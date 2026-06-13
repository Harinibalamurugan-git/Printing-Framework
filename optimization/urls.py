from django.urls import path
from .import views

urlpatterns = [

    path('optimization_home/', views.optimization_home,name="optimization_home"),


    path('optimization_register/',views.optimization_register),
    path('optimization_login/',views.optimization_login),
    path('optimization_logout/', views.optimization_logout, name="optimization_logout"),


    path('initialization_final_report/', views.initialization_final_report, name="initialization_final_report"),


    path('getkey_optimization/<str:project_id>/',views.getkey_optimization),
    path('decrypt_data_optimization/<str:project_id>/',views.decrypt_data_optimization),


    path('optimization_scan/',views.optimization_scan, name="optimization_scan"),
    path('optimization_calculation/<str:project_id>/',views.optimization_calculation, name="optimization_calculation"),
    path('optimization_file/',views.optimization_file,name="optimization_file")


]

