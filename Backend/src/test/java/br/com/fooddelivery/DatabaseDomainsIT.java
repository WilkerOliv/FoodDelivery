package br.com.fooddelivery;

import br.com.fooddelivery.delivery.DeliveryStatus;
import br.com.fooddelivery.finance.CourierPayout;
import br.com.fooddelivery.identity.AccountRole;
import br.com.fooddelivery.orders.FulfillmentType;
import br.com.fooddelivery.orders.OrderStatus;
import br.com.fooddelivery.payments.PaymentStatus;
import br.com.fooddelivery.reservations.ReservationStatus;
import br.com.fooddelivery.support.SupportTicketStatus;
import java.sql.*;
import java.util.*;
import java.util.regex.Pattern;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class DatabaseDomainsIT {
    record Domain(String table, String column, String constraint, Class<? extends Enum<?>> type) {}

    @Test void migratedConstraintsMatchJavaAndRejectInvalidWrites() throws SQLException {
        // Run after Flyway, independently of the order in which Surefire discovers IT classes.
        var url = System.getenv("QA_DATABASE_URL");
        var user = System.getenv("QA_DATABASE_USERNAME");
        var password = System.getenv("QA_DATABASE_PASSWORD");
        String schema = System.getenv().getOrDefault("DATABASE_SCHEMA", "public");
        org.flywaydb.core.Flyway.configure().dataSource(url,user,password).schemas(schema)
            .locations("classpath:db/migration-common","classpath:db/migration-postgres").load().migrate();
        try(var conn = DriverManager.getConnection(url,user,password)) {
            conn.setSchema(schema);
            for(var d : List.of(
                new Domain("accounts","role","ck_accounts_role",AccountRole.class),
                new Domain("customer_orders","status","ck_customer_orders_status",OrderStatus.class),
                new Domain("customer_orders","fulfillment_type","ck_customer_orders_fulfillment_type",FulfillmentType.class),
                new Domain("payments","status","ck_payments_status",PaymentStatus.class),
                new Domain("reservations","status","ck_reservations_status",ReservationStatus.class),
                new Domain("delivery_tasks","status","ck_delivery_tasks_status",DeliveryStatus.class),
                new Domain("support_tickets","status","ck_support_tickets_status",SupportTicketStatus.class),
                new Domain("courier_payouts","status","ck_courier_payout_status",CourierPayout.Status.class))) {
                String rule = rule(conn,d.table(),d.constraint());
                var actual = new TreeSet<String>();
                var matcher = Pattern.compile("'([^']*)'").matcher(rule);
                while(matcher.find()) actual.add(matcher.group(1));
                var expected = new TreeSet<String>();
                for(var value : d.type().getEnumConstants()) expected.add(value.name());
                assertEquals(expected,actual,d.constraint());
                try(var st=conn.createStatement()){
                    st.execute("create temporary table domain_probe ("+d.column()+" varchar(24), check ("+rule+"))");
                    for(var value : expected) st.execute("insert into domain_probe values ('"+value+"')");
                    assertEquals("23514",assertThrows(SQLException.class,()->st.execute("insert into domain_probe values ('INVALID')")).getSQLState());
                    st.execute("drop table domain_probe");
                }
            }
            try(var st=conn.createStatement()){
                st.execute("create temporary table total_probe (total_cents bigint, subtotal_cents bigint, delivery_fee_cents bigint, currency varchar(3), check ("+rule(conn,"customer_orders","ck_customer_orders_total")+"), check ("+rule(conn,"customer_orders","ck_customer_orders_currency")+"))");
                st.execute("insert into total_probe values (15,10,5,'BRL')");
                for(String row:List.of("(16,10,5,'BRL')","(15,10,5,'USD')"))
                    assertEquals("23514",assertThrows(SQLException.class,()->st.execute("insert into total_probe values "+row)).getSQLState());
            }
        }
    }

    private static String rule(Connection conn,String table,String constraint) throws SQLException {
        try(var q=conn.prepareStatement("select pg_get_expr(conbin,conrelid) from pg_constraint where conrelid=to_regclass(?) and conname=? and contype='c'")){
            q.setString(1,table); q.setString(2,constraint);
            try(var r=q.executeQuery()){ assertTrue(r.next(),constraint); return r.getString(1); }
        }
    }
}
