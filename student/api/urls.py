from django.urls import path


from student.api.views import (
    StudentListCreateView,
    StudentRetrieveUpdateDestroyView
)

urlpatterns = [
    path(
        'students/',
        StudentListCreateView.as_view(),
        name='student-list-create'
    ),
    path(
        'students/<int:id>/',
        StudentRetrieveUpdateDestroyView.as_view(),
        name='student-retrieve-update-destroy'
    ),
]
