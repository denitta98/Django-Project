#urls.py
from django.urls import path
from .views import json_api,FilteredJsonAPI,Register,ApproveReview,DeleteReview  # import your view
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView


urlpatterns = [
    path('add/', json_api), 
    path('token/', TokenObtainPairView.as_view(), name = 'token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(),name = 'token_refresh'),
    path('Profileregister',Register.as_view(),name = 'register'),  

    path('filter', FilteredJsonAPI.as_view(),name = 'filter'),
    path('reviews/approve/<int:review_id>/', ApproveReview.as_view()),
    path('reviews/delete/<int:review_id>/', DeleteReview.as_view()),
    
]
    

