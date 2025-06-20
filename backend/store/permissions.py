from rest_framework import permissions


class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Admins can edit, others can only read.
    """

    def has_permission(self, request, view):
        return request.method in permissions.SAFE_METHODS or request.user.is_staff


class IsCreatorOrAdmin(permissions.BasePermission):
    """
    Product creator or admin can edit/delete.
    """

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.creator == request.user or request.user.is_staff


class IsSellerOrReadOnly(permissions.BasePermission):
    """
    Sellers can create/edit products, others can only read.
    """

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.is_authenticated and request.user.is_seller

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.creator == request.user or request.user.is_staff


class IsCartOwner(permissions.BasePermission):
    """
    Only the owner of the cart can edit or delete it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.user == request.user


class IsOrderOwner(permissions.BasePermission):
    """
    Only the owner of the order can view or edit it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.user == request.user


class IsReviewOwner(permissions.BasePermission):
    """
    Only the owner of the review can edit or delete it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.user == request.user


class IsCartItemOwner(permissions.BasePermission):
    """
    Only the owner of the cart item can edit or delete it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.cart.user == request.user


class IsOrderItemOwner(permissions.BasePermission):
    """
    Only the owner of the order item can view or edit it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.order.user == request.user


class IsProductCreator(permissions.BasePermission):
    """
    Only the creator of the product can edit or delete it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.creator == request.user or request.user.is_staff


class IsCategoryCreator(permissions.BasePermission):
    """
    Only the creator of the category can edit or delete it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.creator == request.user or request.user.is_staff


class IsProductReviewOwner(permissions.BasePermission):
    """
    Only the owner of the product review can edit or delete it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.user == request.user


class IsCartItemCreator(permissions.BasePermission):
    """
    Only the creator of the cart item can edit or delete it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.creator == request.user or request.user.is_staff


class IsOrderItemCreator(permissions.BasePermission):
    """
    Only the creator of the order item can view or edit it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.creator == request.user or request.user.is_staff


class IsCartCreator(permissions.BasePermission):
    """
    Only the creator of the cart can edit or delete it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.creator == request.user or request.user.is_staff


class IsOrderCreator(permissions.BasePermission):
    """
    Only the creator of the order can view or edit it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.creator == request.user or request.user.is_staff


class IsCategoryAdmin(permissions.BasePermission):
    """
    Only admins can edit or delete categories.
    """

    def has_permission(self, request, view):
        return request.user.is_staff

    def has_object_permission(self, request, view, obj):
        return request.user.is_staff


class IsProductAdmin(permissions.BasePermission):
    """
    Only admins can edit or delete products.
    """

    def has_permission(self, request, view):
        return request.user.is_staff

    def has_object_permission(self, request, view, obj):
        return request.user.is_staff


class IsCartAdmin(permissions.BasePermission):
    """
    Only admins can edit or delete carts.
    """

    def has_permission(self, request, view):
        return request.user.is_staff

    def has_object_permission(self, request, view, obj):
        return request.user.is_staff


class IsOrderAdmin(permissions.BasePermission):
    """
    Only admins can view or edit orders.
    """

    def has_permission(self, request, view):
        return request.user.is_staff

    def has_object_permission(self, request, view, obj):
        return request.user.is_staff


class IsReviewAdmin(permissions.BasePermission):
    """
    Only admins can edit or delete reviews.
    """

    def has_permission(self, request, view):
        return request.user.is_staff

    def has_object_permission(self, request, view, obj):
        return request.user.is_staff


class IsCartItemAdmin(permissions.BasePermission):
    """
    Only admins can edit or delete cart items.
    """

    def has_permission(self, request, view):
        return request.user.is_staff

    def has_object_permission(self, request, view, obj):
        return request.user.is_staff


class IsOrderItemAdmin(permissions.BasePermission):
    """
    Only admins can view or edit order items.
    """

    def has_permission(self, request, view):
        return request.user.is_staff

    def has_object_permission(self, request, view, obj):
        return request.user.is_staff


class IsProductReviewAdmin(permissions.BasePermission):
    """
    Only admins can edit or delete product reviews.
    """

    def has_permission(self, request, view):
        return request.user.is_staff

    def has_object_permission(self, request, view, obj):
        return request.user.is_staff


class IsCartItemCreatorOrAdmin(permissions.BasePermission):
    """
    Only the creator of the cart item or an admin can edit or delete it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.creator == request.user or request.user.is_staff


class IsOrderItemCreatorOrAdmin(permissions.BasePermission):
    """
    Only the creator of the order item or an admin can view or edit it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.creator == request.user or request.user.is_staff


class IsCartCreatorOrAdmin(permissions.BasePermission):
    """
    Only the creator of the cart or an admin can edit or delete it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.creator == request.user or request.user.is_staff


class IsOrderCreatorOrAdmin(permissions.BasePermission):
    """
    Only the creator of the order or an admin can view or edit it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.creator == request.user or request.user.is_staff


class IsCategoryCreatorOrAdmin(permissions.BasePermission):
    """
    Only the creator of the category or an admin can edit or delete it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.creator == request.user or request.user.is_staff


class IsProductCreatorOrAdmin(permissions.BasePermission):
    """
    Only the creator of the product or an admin can edit or delete it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.creator == request.user or request.user.is_staff


class IsProductReviewCreatorOrAdmin(permissions.BasePermission):
    """
    Only the creator of the product review or an admin can edit or delete it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.user == request.user or request.user.is_staff