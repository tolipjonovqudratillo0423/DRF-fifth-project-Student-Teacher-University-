from django.urls import path

from .views import TeacherCreateGet,TeacherUpdateDeleteDetail,StudentCreateGet,StudentUpdateDelete,univer_get,univer_post,univer_put

urlpatterns = [
    path('teacher/',TeacherCreateGet.as_view()),
    path('teacher/<int:id>/',TeacherUpdateDeleteDetail.as_view()),
    path('student/',StudentCreateGet.as_view()),
    path('student/<int:id>/',StudentUpdateDelete.as_view()),
    path('univer/',univer_get),
    path('univer/',univer_post),
    path('univer/<int:id>/',univer_put),
    
    

]