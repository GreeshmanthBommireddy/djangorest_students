from django.urls import path
from .views import studentsViewset


urlpatterns = [
    path('students/', studentsViewset.as_view(),name='all_students'),
    path('students/<int:id>', studentsViewset.as_view(),name='particular_student')
]