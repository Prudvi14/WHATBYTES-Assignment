from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsOwnerForPatient(BasePermission):
    """Allow owners to read/write their patients. Others denied."""
    def has_object_permission(self, request, view, obj):
        return obj.created_by_id == request.user.id
