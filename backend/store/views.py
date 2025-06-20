from rest_framework import viewsets, serializers
from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer
from .permissions import IsAdminOrReadOnly, IsCreatorOrAdmin, IsSellerOrReadOnly, IsCartOwner, IsOrderOwner
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Cart, CartItem, Order, OrderItem
from .serializers import (CartSerializer, CartItemSerializer, OrderSerializer, OrderItemSerializer,
                          ProductReviewSerializer)


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAdminOrReadOnly]


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAdminOrReadOnly | IsCreatorOrAdmin | IsSellerOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(creator=self.request.user)

    @action(detail=True, methods=['get'])
    def reviews(self, request, pk=None):
        product = get_object_or_404(Product, pk=pk)
        reviews = product.reviews.all()
        serializer = ProductReviewSerializer(reviews, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def add_to_cart(self, request, pk=None):
        product = get_object_or_404(Product, pk=pk)
        cart, created = Cart.objects.get_or_create(user=request.user, is_active=True)
        cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
        if not created:
            cart_item.quantity += 1
            cart_item.save()
        serializer = CartSerializer(cart)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @action(detail=True, methods=['delete'])
    def remove_from_cart(self, request, pk=None):
        product = get_object_or_404(Product, pk=pk)
        cart = get_object_or_404(Cart, user=request.user, is_active=True)
        cart_item = get_object_or_404(CartItem, cart=cart, product=product)
        cart_item.delete()
        serializer = CartSerializer(cart)
        return Response(serializer.data, status=status.HTTP_204_NO_CONTENT)


class CartViewSet(viewsets.ModelViewSet):
    queryset = Cart.objects.all()
    serializer_class = CartSerializer
    permission_classes = [IsCartOwner]

    def get_queryset(self):
        return self.queryset.filter(user=self.request.user, is_active=True)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def perform_update(self, serializer):
        cart = self.get_object()
        if cart.is_active:
            serializer.save(user=self.request.user)
        else:
            raise serializers.ValidationError("Cannot update an inactive cart.")

    def perform_destroy(self, instance):
        if instance.is_active:
            instance.is_active = False
            instance.save()
        else:
            raise serializers.ValidationError("Cannot delete an inactive cart.")

    @action(detail=False, methods=['get'])
    def active_cart(self, request):
        cart = Cart.objects.filter(user=request.user, is_active=True).first()
        if cart:
            serializer = CartSerializer(cart)
            return Response(serializer.data)
        return Response({"detail": "No active cart found."}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=False, methods=['post'])
    def add_item(self, request):
        serializer = CartItemSerializer(data=request.data)
        if serializer.is_valid():
            cart_item = serializer.save(cart=Cart.objects.get(user=request.user, is_active=True))
            return Response(CartItemSerializer(cart_item).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['delete'])
    def remove_item(self, request, pk=None):
        cart_item = get_object_or_404(CartItem, pk=pk, cart__user=request.user)
        cart_item.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsOrderOwner]

    def get_queryset(self):
        return self.queryset.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['get'])
    def user_orders(self, request):
        orders = self.get_queryset()
        serializer = self.get_serializer(orders, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def order_items(self, request, pk=None):
        order = get_object_or_404(Order, pk=pk, user=request.user)
        items = order.items.all()
        serializer = OrderItemSerializer(items, many=True)
        return Response(serializer.data)

    def perform_update(self, serializer):
        order = self.get_object()
        if order.status in ['pending', 'processing']:
            serializer.save(user=self.request.user)
        else:
            raise serializers.ValidationError("Cannot update a completed or cancelled order.")

    def perform_destroy(self, instance):
        if instance.status in ['pending', 'processing']:
            instance.status = 'cancelled'
            instance.save()
        else:
            raise serializers.ValidationError("Cannot cancel a completed or cancelled order.")

    @action(detail=False, methods=['post'])
    def place_order(self, request):
        cart = Cart.objects.filter(user=request.user, is_active=True).first()
        if not cart or not cart.items.exists():
            return Response({"detail": "No items in the cart."}, status=status.HTTP_400_BAD_REQUEST)

        order = Order.objects.create(user=request.user, total=cart.get_total_price())
        for item in cart.items.all():
            OrderItem.objects.create(order=order, product=item.product, quantity=item.quantity)
        cart.is_active = False
        cart.save()

        serializer = self.get_serializer(order)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['post'])
    def add_item(self, request, pk=None):
        order = get_object_or_404(Order, pk=pk, user=request.user)
        serializer = OrderItemSerializer(data=request.data)
        if serializer.is_valid():
            order_item = serializer.save(order=order)
            return Response(OrderItemSerializer(order_item).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['delete'])
    def remove_item(self, request, pk=None):
        order = get_object_or_404(Order, pk=pk, user=request.user)
        order_item = get_object_or_404(OrderItem, order=order)
        order_item.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class OrderItemViewSet(viewsets.ModelViewSet):
    queryset = OrderItem.objects.all()
    serializer_class = OrderItemSerializer
    permission_classes = [IsOrderOwner]

    def get_queryset(self):
        return self.queryset.filter(order__user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(order=self.get_object())

    @action(detail=True, methods=['get'])
    def product_details(self, request, pk=None):
        order_item = get_object_or_404(OrderItem, pk=pk, order__user=request.user)
        serializer = ProductSerializer(order_item.product)
        return Response(serializer.data)

    def perform_update(self, serializer):
        order_item = self.get_object()
        if order_item.order.status in ['pending', 'processing']:
            serializer.save(order=order_item.order)
        else:
            raise serializers.ValidationError("Cannot update a completed or cancelled order item.")

    def perform_destroy(self, instance):
        order_item = self.get_object()
        if order_item.order.status in ['pending', 'processing']:
            instance.delete()
        else:
            raise serializers.ValidationError("Cannot delete a completed or cancelled order item.")