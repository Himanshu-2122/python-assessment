# Task 1 Findings

## Database Design

- Created separate models for MenuType, Category, Menu, Order, OrderItem and Payment.
- Used ForeignKey relationships to normalize the database.
- Used DecimalField for all monetary values.
- Used TextChoices for status fields.

## Observations

- One Order contains multiple Order Items.
- One Order may contain multiple Payments.
- Menu supports both regular pricing and size-based pricing.
- Order history stores transaction prices separately from menu prices.

## Optimizations

- Used prefetch_related() to reduce database queries.
- Used get_or_create() while seeding data.
- Used nested serializers for complete order response.