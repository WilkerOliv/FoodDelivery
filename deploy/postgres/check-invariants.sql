-- Uma linha por regra violada, apenas contagens. Executar com search_path do aplicativo.
WITH violations(rule, occurrences) AS (
    SELECT 'order_total', count(*) FROM customer_orders
      WHERE total_cents::numeric <> subtotal_cents::numeric + delivery_fee_cents
    UNION ALL SELECT 'payment_target_or_amount', count(*) FROM payments p
      LEFT JOIN customer_orders o ON p.order_id = o.id
      LEFT JOIN reservations r ON p.reservation_id = r.id
      WHERE num_nonnulls(o.id, r.id) <> 1 OR p.amount_cents IS DISTINCT FROM coalesce(o.total_cents, r.amount_cents)
    UNION ALL SELECT 'stock_negative', count(*) FROM catalog_items WHERE stock < 0
    UNION ALL SELECT 'reservation_overlap', count(*) FROM reservation_slots a JOIN reservation_slots b
      ON a.store_id=b.store_id AND a.slot_key=b.slot_key AND a.reservation_id < b.reservation_id
      AND a.starts_at < b.ends_at AND b.starts_at < a.ends_at
    UNION ALL SELECT 'email_duplicate_groups', count(*) FROM (
      SELECT lower(email) FROM accounts GROUP BY lower(email) HAVING count(*) > 1
    ) duplicates
)
SELECT rule, occurrences FROM violations WHERE occurrences > 0 ORDER BY rule;
