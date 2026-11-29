from rest_framework.permissions import BasePermission


class IsGerente(BasePermission):
    message = "Você não tem permissão para realizar esta ação."
    
    def has_permission(self, request, view):
        if request.user and request.user.is_authenticated:
            return request.user.is_gerente
        return False


class IsAtendente(BasePermission):
    message = "Você não tem permissão para realizar esta ação."
    
    def has_permission(self, request, view):
        if request.user and request.user.is_authenticated:
            return request.user.is_atendente
        return False


class IsCozinha(BasePermission):
    message = "Você não tem permissão para realizar esta ação."
    
    def has_permission(self, request, view):
        if request.user and request.user.is_authenticated:
            return request.user.is_cozinha
        return False


class IsEquipe(BasePermission):
    message = "Você não tem permissão para realizar esta ação."
    
    def has_permission(self, request, view):
        if request.user and request.user.is_authenticated:
            return request.user.is_equipe
        return False


class IsCliene(BasePermission):
    message = "Você não tem permissão para realizar esta ação."
    
    def has_permission(self, request, view):
        if request.user and request.user.is_authenticated:
            return request.user.is_cliente
        return False
