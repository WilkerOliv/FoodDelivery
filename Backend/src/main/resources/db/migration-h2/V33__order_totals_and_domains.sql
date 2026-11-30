ALTER TABLE accounts ADD CONSTRAINT ck_accounts_role
    CHECK (role IN ('CUSTOMER', 'MERCHANT', 'COURIER', 'ADMIN'));

ALTER TABLE customer_orders ADD CONSTRAINT ck_customer_orders_status
    CHECK (status IN ('AWAITING_PAYMENT', 'AWAITING_ACCEPTANCE', 'ACCEPTED', 'PREPARING', 'READY', 'COMPLETED', 'REJECTED', 'CANCELLED'));

ALTER TABLE customer_orders ADD CONSTRAINT ck_customer_orders_fulfillment_type
    CHECK (fulfillment_type IN ('PICKUP', 'DELIVERY'));

ALTER TABLE payments ADD CONSTRAINT ck_payments_status
    CHECK (status IN ('PENDING', 'PAID', 'FAILED', 'REFUND_PENDING', 'REFUNDED', 'REFUND_REVIEW'));

ALTER TABLE reservations ADD CONSTRAINT ck_reservations_status
    CHECK (status IN ('PENDING_PAYMENT', 'CONFIRMED', 'IN_SERVICE', 'COMPLETED', 'CANCELLED', 'NO_SHOW'));

ALTER TABLE delivery_tasks ADD CONSTRAINT ck_delivery_tasks_status
    CHECK (status IN ('OFFERED', 'ASSIGNED', 'PICKED_UP', 'IN_TRANSIT', 'DELIVERED', 'CANCELLED'));

ALTER TABLE support_tickets ADD CONSTRAINT ck_support_tickets_status
    CHECK (status IN ('OPEN', 'IN_PROGRESS', 'CLOSED'));

ALTER TABLE customer_orders ADD CONSTRAINT ck_customer_orders_currency
    CHECK (currency = 'BRL');

ALTER TABLE customer_orders ADD CONSTRAINT ck_customer_orders_total
    CHECK (CAST(total_cents AS NUMERIC(20)) = CAST(subtotal_cents AS NUMERIC(20)) + delivery_fee_cents);
