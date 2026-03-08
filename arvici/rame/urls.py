from django.urls import path
from . import views
from rest_framework.routers import DefaultRouter


urlpatterns = [
    path('students/', views.StudentListCreateAPIView.as_view()),

    path('request/<int:pk>', views.RecommendationRequestDetailAPIView.as_view()),

]

router = DefaultRouter()
router.register('skills', views.SkillViewSet)
router.register("letters", views.RecommendationLetterViewSet)

urlpatterns += router.urls
