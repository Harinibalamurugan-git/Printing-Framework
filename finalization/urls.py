from django.urls import path
from .import views

urlpatterns = [

    path('finalization_home/', views.finalization_home,name="finalization_home"),


    path('finalization_register/',views.finalization_register),
    path('finalization_login/',views.finalization_login),
    path('finalization_logout/', views.finalization_logout, name="finalization_logout"),


    path('optimization_final_report/', views.optimization_final_report, name="optimization_final_report"),


    path('getkey_finalization/<str:project_id>/',views.getkey_finalization),
    path('decrypt_data_finalization/<str:project_id>/',views.decrypt_data_finalization),


    path('finalization_scan/',views.finalization_scan, name="finalization_scan"),
    path('finalization_calculation/<str:project_id>/',views.finalization_calculation, name="finalization_calculation"),
    path('finalization_file/',views.finalization_file,name="finalization_file")


]

