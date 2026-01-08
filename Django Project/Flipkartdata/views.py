import json
import os
from django.shortcuts import render
from django.http import JsonResponse
from django.views import View
from rest_framework.permissions import IsAuthenticated
from .permissions import IsManager
from .permissions import IsAdmin
from .permissions import IsExpert
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework import status
from .serializer import Profileserializer
from .serializer import Userserializer
from rest_framework import generics, permissions
from Flipkartdata.models import Profile


from rest_framework.response import Response

def load_json():
    JSON_PATH = os.path.join(os.path.dirname(__file__), 'data','Scripts.json')
    with open(JSON_PATH, 'r',encoding='utf-8', errors='ignore') as f:
      return json.load(f)
    # API view to return JSON data view

def load_reviews():
    JSON_PATH = os.path.join(os.path.dirname(__file__), 'data','Scripts.json')

    if not os.path.exists(JSON_PATH):
        return []
    try:
        with open(JSON_PATH, 'r', encoding='utf-8', errors='ignore') as f:
            reviews = json.load(f)
    except (ValueError, json.JSONDecodeError):
        return []

    # Normalize ID keys so lookups work whether the file uses "Id" or "id"
    for r in reviews:
        if 'id' not in r and 'Id' in r:
            r['id'] = r['Id']
    return reviews


def save_reviews(reviews):
    JSON_PATH = os.path.join(os.path.dirname(__file__), 'data','Scripts.json')

    os.makedirs(os.path.dirname(JSON_PATH), exist_ok=True)
    with open(JSON_PATH, 'w', encoding='utf-8') as f:
        json.dump(reviews, f, ensure_ascii=False, indent=2)

# API view to return JSON data
def json_api(request):
    data = load_reviews()
    return JsonResponse(data, safe=False)

class FilteredJsonAPI(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        data = load_reviews()
    

        # same filtering logic as before
        sentiment = request.GET.get('Sentiment')
        user_q = request.GET.get('User')
        month = request.GET.get('Month')
        year = request.GET.get('Year')
        user_location = request.GET.get('User_Location')
        date_posted = request.GET.get('Date_Posted')
        product_name = request.GET.get('Product_name')
        ratings = request.GET.get('Ratings')

        filtered_data = data
        if sentiment:
            filtered_data = [i for i in filtered_data if i.get('Sentiment') == sentiment]
        if user_q:
            filtered_data = [i for i in filtered_data if i.get('User') == user_q]
        if month:
            filtered_data = [i for i in filtered_data if i.get('Month') == month]
        if year:
            filtered_data = [i for i in filtered_data if i.get('Year') == year]
        if user_location:
            filtered_data = [i for i in filtered_data if i.get('User_Location') == user_location]
        if date_posted:
            filtered_data = [i for i in filtered_data if i.get('Date_Posted') == date_posted]
        if product_name:
            filtered_data = [i for i in filtered_data if i.get('Product_name') == product_name]
        if ratings:
            filtered_data = [i for i in filtered_data if str(i.get('Ratings')) == ratings]

        return Response(filtered_data)

 #User Registration
class Register(APIView):
    permission_classes = [IsAuthenticated,IsAdmin]

    def post(self, request):
        serializer = Userserializer(data=request.data)

        if serializer.is_valid():
            user = serializer.save()  # ✅ creates both User and Profile
            return Response({
                "message": "User registered successfully",
                "username": user.username,
                "role": request.data.get("role")
            }, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)






        

class ApproveReview(APIView):
    permission_classes = [IsAuthenticated,IsManager]

    def post(self, request, review_id):
        reviews = load_reviews()
        for r in reviews:
            if str(r.get('id')) == str(review_id):
                r['approved'] = True
                save_reviews(reviews)
                return Response({"message": "Review approved by Manager"})
        return Response({"detail": "Review not found"}, status=status.HTTP_404_NOT_FOUND)

class DeleteReview(APIView):
    permission_classes = [IsAdmin]

    def delete(self, request, review_id):
        reviews = load_reviews()
        new_reviews = [r for r in reviews if str(r.get('id')) != str(review_id)]
        if len(new_reviews) == len(reviews):
            return Response({"detail": "Review not found"}, status=status.HTTP_404_NOT_FOUND)
        save_reviews(new_reviews)
        return Response({"message": "Review deleted by Admin"})
    







