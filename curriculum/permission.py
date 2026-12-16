from rest_framework.permissions import SAFE_METHODS, BasePermission

def is_teacher(user):
    return bool(user and user.is_authenticated and hasattr(user, "teachers"))


def is_student(user):
    return bool(user and user.is_authenticated and hasattr(user, "students"))


class IsTeacherWriteStudentReadOnly(BasePermission):

    def has_permission(self, request, view):
        if not (request.user and request.user.is_authenticated):
            return False
        
        if is_student(request.user):
            return request.method in SAFE_METHODS
        
        if is_teacher(request.user):
            return True

        return False


    def has_object_permission(self, request, view, obj):

        if request.method in SAFE_METHODS:
            return is_student(request.user) or is_teacher(request.user)

        if is_teacher(request.user):
            owner_teacher = getattr(obj, "teacher", None) or getattr(
                getattr(obj, "subject", None), "teacher", None
            )

            return owner_teacher == request.user.teachers
        
        return False


class IsAuthenticatedParticipant(BasePermission):

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and (is_teacher(request.user) or is_student(request.user))
        )
    

    def has_object_permission(self, request, view, obj):

        if hasattr(obj, "task_user"):
            return obj.task_user == request.user
        
        return True



