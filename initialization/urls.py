from django.urls import path
from .import views

urlpatterns = [

    path('initialization_home/', views.initialization_home,name="initialization_home"),


    path('initialization_register/',views.initialization_register),
    path('initialization_login/',views.initialization_login),
    path('initialization_logout/', views.initialization_logout, name="initialization_logout"),


    path('ad_min_final_report/', views.ad_min_final_report, name="ad_min_final_report"),


    path('getkey_initialization/<str:project_id>/',views.getkey_initialization),
    path('decrypt_data_initialization/<str:project_id>/',views.decrypt_data_initialization),


    path('initialization_scan/',views.initialization_scan, name="initialization_scan"),
    path('initialization_calculation/<str:project_id>/',views.initialization_calculation, name="initialization_calculation"),
    path('initialization_file/',views.initialization_file,name="initialization_file")


]

