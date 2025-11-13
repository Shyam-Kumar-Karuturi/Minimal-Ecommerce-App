# AGENTS.md

## Project Overview
This document tracks significant changes, features, and improvements made to the Minimal E-commerce Application by AI agents and contributors.

**Last Updated:** 2025-11-13  
**Project:** Minimal E-commerce App  
**Tech Stack:** Django REST Framework (Backend) + React.js (Frontend)

---

## Initial Project Setup (2025-06-20)

### Backend Architecture

#### Django Application Structure
- **Framework:** Django REST Framework with comprehensive REST API
- **Apps:** 
  - `store` - Core e-commerce functionality
  - `users` - Custom user management with extended profile

#### Custom User Model
Created `CustomUser` extending Django's `AbstractUser` with:
- Unique email field
- Phone number and address fields
- `is_seller` flag for role-based access
- Date of birth tracking

#### Store Models

**Category Model:**
- Product categorization system
- Creator tracking for ownership
- Timestamps for creation and updates

**Product Model:**
- Comprehensive product management with 40+ attributes
- Core features:
  - Basic info: title, description, price, SKU, stock
  - Rich media: image support, dimensions, weight
  - Pricing: discount system with start/end dates
  - Ratings: average rating and count tracking
- Advanced features:
  - Digital products with file attachments
  - Subscription products with recurring billing
  - Pre-order and back-order capabilities
  - Gift cards with configurable values
  - Product bundles (many-to-many relationships)
  - Limited edition tracking with unique numbers
  - Customizable products with options
  - Warranty periods and return policies
- Shipping: cost calculation and delivery time estimates
- Auto-generation: SKU generation, slug creation, automatic date handling
- Database optimization: Indexes on price, SKU, category, and title

**ProductReview Model:**
- User-generated reviews with 1-5 star ratings
- Title and comment fields
- Timestamps for review tracking

**Cart & CartItem Models:**
- User-specific shopping carts
- Active/inactive cart states
- Automatic total price calculation
- Price preservation at time of addition
- Many-to-many product relationship through CartItem

**Order & OrderItem Models:**
- Complete order management system
- Order status tracking (Pending, Completed, Cancelled)
- Payment status and method tracking
- Shipping features:
  - Separate shipping and billing addresses
  - Tracking numbers
  - Estimated delivery dates
  - Expedited shipping options
  - Shipping cost calculation
- Gift features: gift flag and message support
- Insurance options with cost tracking
- Recurring subscription orders with next payment date

#### REST API ViewSets

**CategoryViewSet:**
- Full CRUD operations
- Admin-only write access

**ProductViewSet:**
- Complete product management
- Custom actions:
  - `reviews` - Get all product reviews
  - `add_to_cart` - Add product to user's cart
  - `remove_from_cart` - Remove product from cart
- Permission: Admin, Creator, or Seller can modify

**CartViewSet:**
- User-specific cart management
- Custom actions:
  - `active_cart` - Retrieve user's active cart
  - `add_item` - Add item to cart
  - `remove_item` - Remove item from cart
- Automatic cart activation/deactivation
- Validation to prevent updates on inactive carts

**OrderViewSet:**
- Order lifecycle management
- Custom actions:
  - `user_orders` - Get all orders for authenticated user
  - `order_items` - Get items in specific order
  - `place_order` - Convert active cart to order
  - `add_item` / `remove_item` - Manage order items
- Status-based validation:
  - Updates only allowed for pending/processing orders
  - Cancellation prevention for completed orders
- Automatic cart deactivation after order placement

**OrderItemViewSet:**
- Order item management with product details
- Status-based modification controls
- Product detail retrieval action

#### Permission System

Implemented 30+ custom permission classes:

**Base Permissions:**
- `IsAdminOrReadOnly` - Admin write, public read
- `IsCreatorOrAdmin` - Creator or admin can modify
- `IsSellerOrReadOnly` - Sellers can create/edit products

**Ownership Permissions:**
- `IsCartOwner` - Cart owner access
- `IsOrderOwner` - Order owner access
- `IsReviewOwner` - Review author access
- `IsCartItemOwner` - Cart item owner access
- `IsOrderItemOwner` - Order item owner access

**Creator Permissions:**
- `IsProductCreator` / `IsProductCreatorOrAdmin`
- `IsCategoryCreator` / `IsCategoryCreatorOrAdmin`
- `IsCartItemCreator` / `IsCartItemCreatorOrAdmin`
- `IsOrderItemCreator` / `IsOrderItemCreatorOrAdmin`
- `IsProductReviewOwner` / `IsProductReviewCreatorOrAdmin`

**Admin Permissions:**
- Dedicated admin permission classes for all major models
- Granular control over admin actions

#### Serializers

**CategorySerializer:**
- Full category data serialization

**ProductSerializer:**
- Nested category data in read operations
- Write-only category_id for product creation
- Creator as string representation

**ProductReviewSerializer:**
- User displayed as string
- Full review data access

**CartSerializer & CartItemSerializer:**
- Nested cart items with full product details
- Product ID handling for write operations

**OrderSerializer & OrderItemSerializer:**
- Complete order data with nested items
- Product details in order items
- User as string representation

#### Signal Handlers
- Post-save signal implementation (store/signals.py)
- Automatic model relationship management

### Frontend Architecture

#### React Application
- **React Version:** 19.1.0
- **Routing:** React Router DOM v7.6.2
- **HTTP Client:** Axios v1.10.0
- **Testing:** React Testing Library with Jest DOM

#### Project Structure
- Component-based architecture
- Standard Create React App setup
- Web vitals performance monitoring

#### Development Configuration
- Modern browser support (latest Chrome, Firefox, Safari)
- Production optimization for broad browser compatibility
- ESLint configuration for code quality

---

## Architecture Highlights

### Backend Design Patterns
1. **Model-View-Serializer Pattern:** Clean separation of data, logic, and API layers
2. **Permission-Based Security:** Fine-grained access control at object level
3. **Automatic Field Management:** Smart defaults and auto-generation (SKU, slugs, dates)
4. **Relationship Management:** Complex many-to-many relationships with through models
5. **Status-Based Workflows:** Order and cart lifecycle management

### Database Optimization
- Strategic indexing on frequently queried fields
- Efficient queries using Django ORM
- Related name definitions for reverse relationships

### API Design
- RESTful endpoint structure
- Custom actions for common operations
- Nested serializers for related data
- Consistent error handling and validation

---

## Future Considerations

### Potential Enhancements
- Payment gateway integration
- Real-time inventory management
- Advanced search and filtering
- Email notifications for order status
- Product image galleries
- Wishlist functionality
- Coupon and discount codes
- Analytics dashboard
- Multi-vendor support
- Product comparison feature

### Technical Debt
- Database migrations need to be generated
- Media file storage configuration required
- Frontend implementation pending
- API documentation (Swagger/OpenAPI)
- Comprehensive test coverage
- Production deployment configuration

---

## Development Notes

### Initial Commit
- **Date:** June 20, 2025
- **Author:** Shyam Kumar Karuturi
- **Commit:** 2b9fba8 - "Project Initialized"
- **Files Added:** 47 files
- **Lines Added:** 19,334+ lines

The initial commit established the complete project foundation with both frontend and backend scaffolding, comprehensive models, viewsets, serializers, and permission classes.

---

## Agent Session Information
This document tracks changes made during collaborative development sessions with AI agents and contributors.

**Primary Contributors:**
- Shyam Kumar Karuturi (karuturishyamkumar0801@gmail.com)
- Continue AI Agent

---

*This document will be updated as new features, improvements, and changes are made to the project.*
