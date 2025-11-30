from django.contrib.auth.models import Permission



class isTeacher(Permission):
    def has_permission(self,user,request,view):
        user = user.username
        return user.is_authenticated and user.is_teacher
