from rest_framework.permissions import BasePermission

""""class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        if not (request.user or not request.user.is_authenticated):
            return False
        try:
            return (request.user.is_authenticated and \
               hasattr(request.user, 'profile') and \
               request.user.Profile.role == 'admin')
        except Profile.DoesNotExist:
            return False

class IsManager(BasePermission):
    def has_permission(self, request, view):
        return( request.user.is_authenticated and \
               hasattr(request.user, 'profile') and \
               request.user.Profile.role == 'manager')

class IsExpert(BasePermission):
    def has_permission(self, request, view):
        return (request.user.is_authenticated and \
               hasattr(request.user,'profile') and \
               request.user.Profile.role == 'expert')"""
class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        if getattr(user, 'is_superuser', False):
            return True
        profile = getattr(user, 'profile', None)
        return bool(profile and profile.role == 'admin')

class IsManager(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        if getattr(user, 'is_superuser', False):
            return True
        profile = getattr(user, 'profile', None)
        return bool(profile and profile.role == 'manager')

class IsExpert(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        if getattr(user, 'is_superuser', False):
            return True
        profile = getattr(user, 'profile', None)
        return bool(profile and profile.role == 'expert')
