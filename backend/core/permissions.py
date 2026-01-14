from rest_framework import permissions


class IsGroupMember(permissions.BasePermission):
    """Permission to check if user is a member of a group"""
    
    def has_object_permission(self, request, view, obj):
        # Check if object has a group attribute
        if hasattr(obj, 'group') and obj.group:
            return obj.group.members.filter(user=request.user).exists()
        # If no group, check if user is owner
        if hasattr(obj, 'owner'):
            return obj.owner == request.user
        return False
