from rest_framework import permissions


class IsDoctor(permissions.BasePermission):
    """
    Custom permission to only allow users
    with a doctor role to access certain views.
    """

    def has_permission(self, request, view):
        return request.user.groups.filter(name="Doctors").exists()