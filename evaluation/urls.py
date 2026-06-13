from django.urls import path
from .import views

urlpatterns = [

    path('evaluation_home/', views.evaluation_home,name="evaluation_home"),


    path('evaluation_register/',views.evaluation_register),
    path('evaluation_login/',views.evaluation_login),
    path('evaluation_logout/', views.evaluation_logout, name="evaluation_logout"),


    path('finalization_final_report/', views.finalization_final_report, name="finalization_final_report"),


    path('getkey_evaluation/<str:project_id>/',views.getkey_evaluation),
    path('decrypt_data_evaluation/<str:project_id>/',views.decrypt_data_evaluation),


    path('evaluation_scan/',views.evaluation_scan, name="evaluation_scan"),
    path('evaluation_calculation/<str:project_id>/',views.evaluation_calculation, name="evaluation_calculation"),
    path('evaluation_file/',views.evaluation_file,name="evaluation_file")


]

