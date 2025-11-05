from django.urls import path

from teacher.api.views import (
    TeacherListCreateView,
    TeacherRetrieveUpdateDestroyView
)

urlpatterns = [
    path(
        'teachers/',
        TeacherListCreateView.as_view(),
        name='teacher-list-create'
    ),
    path(
        'teachers/<int:id>/',
        TeacherRetrieveUpdateDestroyView.as_view(),
        name='teacher-retrieve-update-destroy'
    ),
]
