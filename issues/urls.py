from django.urls import path
from . import views

urlpatterns = [
    path('reporters/',views.reporters_view, name='reporter'),
    path('issues/',views.issues_view, name='issues')
]