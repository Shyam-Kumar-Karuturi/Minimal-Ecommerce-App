from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.conf import settings
from decimal import Decimal
from datetime import timedelta
from django.utils import timezone
from django.utils.text import slugify

User = settings.AUTH_USER_MODEL


class Category(models.Model):
    """
    Represents a product category in the store.
    Attributes:
        name (str): The name of the category.
        description (str): A brief description of the category.
        created_at (DateTime): Timestamp when the category was created.
        updated_at (DateTime): Timestamp when the category was last updated.
        creator (User): The user who created the category.
    Methods:
        __str__: Returns the name of the category.
    Usage:
        category = Category.objects.create(
            name="Electronics",
            description="Devices and gadgets",
            creator=some_user_instance
        )
    """
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    creator = models.ForeignKey(User, on_delete=models.CASCADE)  # category owner

    def __str__(self):
        return self.name


class Product(models.Model):
    """
    Represents a product in the store.
    Attributes:
        id (int): Unique identifier for the product.
        title (str): The title of the product.
        description (str): A detailed description of the product.
        price (Decimal): The price of the product.
        category (Category): The category to which the product belongs.
        creator (User): The user who created the product.
        created_at (DateTime): Timestamp when the product was created.
        updated_at (DateTime): Timestamp when the product was last updated.
        image (ImageField): Optional image for the product.
        stock (int): Available stock for the product.
        is_active (bool): Whether the product is active or not.
        is_featured (bool): Whether the product is featured or not.
        rating (Decimal): Average rating of the product.
        rating_count (int): Number of ratings received by the product.
        discount (Decimal): Discount amount on the product.
        discount_start (DateTime): Start date for the discount.
        discount_end (DateTime): End date for the discount.
        tags (str): Comma-separated tags for the product.
        sku (str): Stock Keeping Unit, unique identifier for the product.
        weight (Decimal): Weight of the product.
        dimensions (str): Dimensions of the product (e.g., "10x5x2 inches").
        manufacturer (str): Manufacturer of the product.
        warranty_period (int): Warranty period in months.
        shipping_cost (Decimal): Cost of shipping the product.
        shipping_time (str): Estimated shipping time (e.g., "3-5 business days").
        return_policy (str): Return policy for the product.
        is_digital (bool): Whether the product is a digital product.
        digital_file (FileField): Optional file for digital products.
        is_subscription (bool): Whether the product is a subscription.
        subscription_period (str): Period for the subscription (e.g., "monthly", "yearly").
        subscription_price (Decimal): Price for the subscription.
        is_preorder (bool): Whether the product is available for pre-order.
        preorder_start (DateTime): Start date for pre-orders.
        preorder_end (DateTime): End date for pre-orders.
        is_backorder (bool): Whether the product is available for back-order.
        backorder_start (DateTime): Start date for back-orders.
        backorder_end (DateTime): End date for back-orders.
        is_gift_card (bool): Whether the product is a gift card.
        gift_card_value (Decimal): Value of the gift card.
        is_bundled (bool): Whether the product is part of a bundle.
        bundle_products (ManyToManyField): Products included in the bundle.
        is_limited_edition (bool): Whether the product is a limited edition.
        limited_edition_number (int): Unique number for the limited edition product.
        is_customizable (bool): Whether the product can be customized.
        customization_options (str): Options available for customization.
        is_subscription_cancellable (bool): Whether the subscription can be cancelled.
        subscription_cancellation_policy (str): Policy for cancelling the subscription.
        slug (str): URL-friendly version of the product title.
    Methods:
        __str__: Returns the title of the product.
        save: Automatically sets default values and handles SKU generation.
    Usage:
        product = Product.objects.create(
            title="Sample Product",
            description="This is a sample product.",
            price=Decimal("19.99"),
            category=some_category_instance,
            creator=some_user_instance,
            stock=100,
            is_active=True,
            is_featured=False,
            rating=Decimal("4.50"),
            rating_count=10,
            discount=Decimal("5.00"),
            discount_start=timezone.now(),
            discount_end=timezone.now() + timedelta(days=30),
            tags="electronics, gadgets",
            sku="SKU-12345",
            weight=Decimal("1.50"),
            dimensions="10x5x2 inches",
            manufacturer="Sample Manufacturer",
            warranty_period=12,  # in months
            shipping_cost=Decimal("2.99"),
            shipping_time="3-5 business days",
            return_policy="30 days return policy",
            is_digital=False,
            digital_file=None,
            is_subscription=False,
            subscription_period="",
            subscription_price=Decimal("0.00"),
            is_preorder=False,
            preorder_start=None,
            preorder_end=None,
            is_backorder=False,
            backorder_start=None,
            backorder_end=None,
            is_gift_card=False,
            gift_card_value=Decimal("0.00"),
            is_bundled=False,
            bundle_products=None,
            is_limited_edition=False,
            limited_edition_number=0,
            is_customizable=False,
            customization_options="",
            is_subscription_cancellable=True,
            subscription_cancellation_policy="",
            slug=slugify("Sample Product"
        )
    """
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    category = models.ForeignKey('Category', related_name="products", on_delete=models.CASCADE)
    creator = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    stock = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=Decimal("0.00"))
    rating_count = models.PositiveIntegerField(default=0)
    discount = models.DecimalField(max_digits=5, decimal_places=2, default=Decimal("0.00"))
    discount_start = models.DateTimeField(blank=True, null=True)
    discount_end = models.DateTimeField(blank=True, null=True)
    tags = models.CharField(max_length=255, blank=True, null=True)
    sku = models.CharField(max_length=100, unique=True, blank=True, null=True)
    weight = models.DecimalField(max_digits=5, decimal_places=2, default=Decimal("0.00"))
    dimensions = models.CharField(max_length=100, blank=True, null=True)
    manufacturer = models.CharField(max_length=100, blank=True, null=True)
    warranty_period = models.PositiveIntegerField(default=0)
    shipping_cost = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    shipping_time = models.CharField(max_length=100, blank=True, null=True)
    return_policy = models.TextField(blank=True, null=True)
    is_digital = models.BooleanField(default=False)
    digital_file = models.FileField(upload_to='digital_products/', blank=True, null=True)
    is_subscription = models.BooleanField(default=False)
    subscription_period = models.CharField(max_length=50, blank=True, null=True)
    subscription_price = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    is_preorder = models.BooleanField(default=False)
    preorder_start = models.DateTimeField(blank=True, null=True)
    preorder_end = models.DateTimeField(blank=True, null=True)
    is_backorder = models.BooleanField(default=False)
    backorder_start = models.DateTimeField(blank=True, null=True)
    backorder_end = models.DateTimeField(blank=True, null=True)
    is_gift_card = models.BooleanField(default=False)
    gift_card_value = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    is_bundled = models.BooleanField(default=False)
    bundle_products = models.ManyToManyField('self', blank=True, symmetrical=False, related_name='bundled_products')
    is_limited_edition = models.BooleanField(default=False)
    limited_edition_number = models.PositiveIntegerField(default=0)
    is_customizable = models.BooleanField(default=False)
    customization_options = models.TextField(blank=True, null=True)
    is_subscription_cancellable = models.BooleanField(default=True)
    subscription_cancellation_policy = models.TextField(blank=True, null=True)
    slug = models.SlugField(unique=True, blank=True, null=True)

    class Meta:
        indexes = [
            models.Index(fields=['price']),
            models.Index(fields=['sku']),
            models.Index(fields=['category']),
            models.Index(fields=['title']),
        ]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        now = timezone.now()
        # Auto-generate slug if not provided
        if not self.slug:
            self.slug = slugify(self.title)

        # Default creator (should be handled by views/forms ideally)
        if not self.creator:
            self.creator = User.objects.first()

        # Auto-set preorder/backorder dates
        if self.is_preorder and not self.preorder_start:
            self.preorder_start = now
        if self.is_preorder and not self.preorder_end:
            self.preorder_end = self.preorder_start + timedelta(days=30)

        if self.is_backorder and not self.backorder_start:
            self.backorder_start = now
        if self.is_backorder and not self.backorder_end:
            self.backorder_end = self.backorder_start + timedelta(days=30)

        # Auto-set discount dates
        if self.discount > Decimal("0.00"):
            if not self.discount_start:
                self.discount_start = now
            if not self.discount_end:
                self.discount_end = self.discount_start + timedelta(days=30)

        super().save(*args, **kwargs)

        # Auto-generate SKU after save (once ID is assigned)
        if not self.sku:
            self.sku = f"SKU-{self.id}"
            super().save(update_fields=["sku"])


class ProductReview(models.Model):
    """
    Represents a review for a product.
    Attributes:
        title (str): The title of the review.
        product (Product): The product being reviewed.
        user (User): The user who wrote the review.
        rating (int): Rating given by the user (1 to 5 stars).
        comment (str): Optional comment provided by the user.
        created_at (DateTime): Timestamp when the review was created.
        updated_at (DateTime): Timestamp when the review was last updated.
    Methods:
        __str__: Returns a string representation of the review.
    Usage:
        review = ProductReview.objects.create(
            title="Great Product",
            product=some_product_instance,
            user=some_user_instance,
            rating=5,
            comment="I really loved this product!"
        )
    """
    title = models.CharField(max_length=255)
    product = models.ForeignKey(Product, related_name='reviews', on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class Cart(models.Model):
    """
    Represents a shopping cart for a user.
    Attributes:
        id (int): Unique identifier for the cart.
        user (User): The user who owns the cart.
        created_at (DateTime): Timestamp when the cart was created.
        updated_at (DateTime): Timestamp when the cart was last updated.
    Methods:
        __str__: Returns a string representation of the cart.
    Usage:
        cart = Cart.objects.create(user=some_user_instance)
        cart_item = CartItem.objects.create(cart=cart, product=some_product_instance, quantity=2)
    """
    id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)  # owner of the cart
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)  # total price of items in cart
    is_active = models.BooleanField(default=True)  # whether the cart is active or not
    items = models.ManyToManyField(Product, through='CartItem', related_name='carts')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        self.total_price = sum(item.price * item.quantity for item in self.items.all())
        self.updated_at = timezone.now()
        if not self.is_active:
            self.is_active = True
        if not self.user:
            raise ValueError("Cart must be associated with a user.")
        super().save(*args, **kwargs)

    # Automatically calculate the total price of the cart
    @property
    def get_total_price(self):
        return sum(item.price * item.quantity for item in self.items.all())

    def __str__(self):
        return f"Cart for {self.user.username} (ID: {self.id})"


class CartItem(models.Model):
    """
    Represents an item in a user's shopping cart.
    Attributes:
        id (int): Unique identifier for the cart item.
        cart (Cart): The cart to which this item belongs.
        product (Product): The product being added to the cart.
        quantity (int): The quantity of the product in the cart.
        price (Decimal): Price of the product at the time of addition.
        is_active (bool): Whether the item is still in the cart.
        created_at (DateTime): Timestamp when the cart item was created.
        updated_at (DateTime): Timestamp when the cart item was last updated.
    Methods:
        __str__: Returns a string representation of the cart item.
    Usage:
        cart_item = CartItem.objects.create(cart=some_cart_instance, product=some_product_instance, quantity=2)
    """
    id = models.AutoField(primary_key=True)
    cart = models.ForeignKey(Cart, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)  # store price at time of addition
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Automatically calculate the total price of the cart
    @property
    def get_total_price(self):
        return self.quantity * self.price

    def save(self, *args, **kwargs):
        if not self.price:
            self.price = self.product.price
        super().save(*args, **kwargs)

        # Update cart
        cart = self.cart
        cart.total_price = sum(item.price * item.quantity for item in cart.items.all())
        cart.updated_at = timezone.now()
        if not cart.is_active:
            cart.is_active = True
        cart.save()

    def __str__(self):
        return f"{self.quantity} x {self.product.title} (Cart ID: {self.cart.id})"


class Order(models.Model):
    """
    Represents an order placed by a user.
    Attributes:
        id (int): Unique identifier for the order.
        user (User): The user who placed the order.
        created_at (DateTime): Timestamp when the order was created.
        total_price (Decimal): Total price of the order.
        status (str): Status of the order (e.g., Pending, Completed, Cancelled).
        shipping_address (str): Address where the order will be shipped.
        billing_address (str): Address for billing purposes.
        payment_status (str): Status of the payment (e.g., Pending, Paid, Failed).
        payment_method (str): Method used for payment (e.g., Credit Card, PayPal).
        tracking_number (str): Tracking number for shipped orders.
        shipping_cost (Decimal): Cost of shipping the order.
        estimated_delivery_date (DateTime): Estimated delivery date for the order.
        is_gift (bool): Whether the order is a gift.
        gift_message (str): Optional message for the gift.
        is_expedited (bool): Whether the order is expedited.
        expedited_shipping_cost (Decimal): Cost for expedited shipping.
        is_insured (bool): Whether the order is insured.
        insurance_cost (Decimal): Cost for insurance.
        is_recurring (bool): Whether the order is a recurring subscription.
        recurring_period (str): Period for the recurring order (e.g., monthly, yearly).
        recurring_next_payment_date (DateTime): Next payment date for recurring orders.
    Methods:
        __str__: Returns a string representation of the order.
    Usage:
        order = Order.objects.create(user=some_user_instance, total_price=99.99)
        order_item = OrderItem.objects.create(order=order, product=some_product_instance, quantity=2, price=49.99)
    """
    id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=50, default='Pending')  # e.g., Pending, Completed, Cancelled
    shipping_address = models.TextField(blank=True, null=True)  # address for shipping
    billing_address = models.TextField(blank=True, null=True)  # address for billing
    payment_status = models.CharField(max_length=50, default='Pending')  # e.g., Pending, Paid, Failed
    payment_method = models.CharField(max_length=50, blank=True, null=True)  # e.g., Credit Card, PayPal
    tracking_number = models.CharField(max_length=100, blank=True, null=True)  # for shipped orders
    shipping_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)  # cost of shipping
    estimated_delivery_date = models.DateTimeField(blank=True, null=True)  # estimated delivery date
    is_gift = models.BooleanField(default=False)  # whether the order is a gift
    gift_message = models.TextField(blank=True, null=True)  # optional gift message
    is_expedited = models.BooleanField(default=False)  # whether the order is expedited
    expedited_shipping_cost = models.DecimalField(max_digits=10, decimal_places=2,
                                                  default=0.0)  # cost for expedited shipping
    is_insured = models.BooleanField(default=False)  # whether the order is insured
    insurance_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)  # cost for insurance
    is_recurring = models.BooleanField(default=False)  # whether the order is a recurring subscription
    recurring_period = models.CharField(max_length=50, blank=True, null=True)  # e.g., monthly, yearly
    recurring_next_payment_date = models.DateTimeField(blank=True, null=True)  # next payment date for recurring orders

    def __str__(self):
        return f"Order {self.id} by {self.user.username} - Total: {self.total_price}"


class OrderItem(models.Model):
    """
    Represents an item in an order. Attributes: order (Order): The order to which this item belongs. product (
    Product): The product being ordered. quantity (int): The quantity of the product in the order. price (Decimal):
    Price of the product at the time of order. created_at (DateTime): Timestamp when the order item was created.
    updated_at (DateTime): Timestamp when the order item was last updated. Methods: __str__: Returns a string
    representation of the order item. Usage: order_item = OrderItem.objects.create(order=some_order_instance,
        product=some_product_instance, quantity=2, price=49.99)
    """
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)  # store at time of order
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.quantity} x {self.product.title}"
