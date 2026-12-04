package br.com.fooddelivery.payments;

import br.com.fooddelivery.catalog.Store;
import br.com.fooddelivery.catalog.StoreOperatingHours;
import br.com.fooddelivery.identity.Account;
import br.com.fooddelivery.orders.FulfillmentType;
import br.com.fooddelivery.orders.Order;
import java.util.Optional;
import java.util.UUID;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.http.MediaType;
import org.springframework.mock.env.MockEnvironment;
import org.springframework.test.util.ReflectionTestUtils;
import org.springframework.test.web.client.MockRestServiceServer;
import org.springframework.test.web.client.ResponseActions;
import org.springframework.web.client.RestClient;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.*;
import static org.springframework.test.web.client.response.MockRestResponseCreators.*;

class MercadoPagoCheckoutPreferenceTest {
    private final UUID customerId = UUID.randomUUID();
    private final UUID paymentId = UUID.randomUUID();
    private final PaymentRepository payments = mock(PaymentRepository.class);
    private final MercadoPagoProperties properties = new MercadoPagoProperties(
        "client", "secret", "https://example.invalid/callback", "https://example.invalid",
        "test-key", null, null, true, false, "BRL");
    private MockRestServiceServer server;
    private MercadoPagoCheckoutService checkout;

    @BeforeEach
    void setUp() {
        Account customer = new Account("cliente@example.invalid", "Cliente local", "unused");
        ReflectionTestUtils.setField(customer, "id", customerId);
        Store store = mock(Store.class);
        when(store.getId()).thenReturn(UUID.randomUUID());
        when(store.isAvailable()).thenReturn(true);
        Order order = new Order(customer, store, FulfillmentType.PICKUP, null, 1000, 0, null);
        order.addLine(UUID.randomUUID(), "Produto de teste", 1, 1000);
        Payment payment = new Payment(order);
        ReflectionTestUtils.setField(payment, "id", paymentId);
        when(payments.findById(paymentId)).thenReturn(Optional.of(payment));
        MarketplaceAccountService accounts = mock(MarketplaceAccountService.class);
        when(accounts.accessTokenForStore(store.getId())).thenReturn("test-token");
        var builder = RestClient.builder();
        server = MockRestServiceServer.bindTo(builder).build();
        checkout = new MercadoPagoCheckoutService(payments, accounts, properties,
            new MockEnvironment(), mock(PaymentService.class), builder.build(), mock(StoreOperatingHours.class));
    }

    private ResponseActions preferenceRequest() {
        return server.expect(requestTo("https://api.mercadopago.com/checkout/preferences"))
            .andExpect(jsonPath("$.external_reference").value(paymentId.toString()))
            .andExpect(jsonPath("$.items[0].unit_price").value(10.0));
    }

    @Test
    void sandboxLeavesBuyerIdentityToHostedCheckout() {
        preferenceRequest().andExpect(jsonPath("$.payer").doesNotHaveJsonPath())
            .andRespond(withSuccess("""
                {"id":"pref","sandbox_init_point":"https://sandbox.example.invalid","init_point":"https://live.example.invalid"}
                """, MediaType.APPLICATION_JSON));
        assertEquals("https://sandbox.example.invalid", checkout.create(paymentId, customerId).checkoutUrl());
        server.verify();
    }

    @Test
    void sandboxRejectsProviderResponseContainingOnlyLiveCheckout() {
        preferenceRequest().andRespond(withSuccess("""
            {"id":"pref","init_point":"https://live.example.invalid"}
            """, MediaType.APPLICATION_JSON));
        assertThrows(IllegalStateException.class, () -> checkout.create(paymentId, customerId));
        verify(payments, never()).save(any());
        server.verify();
    }

    @Test
    void productionSuppliesCustomerAndSelectsLiveCheckout() {
        properties.setSandbox(false);
        preferenceRequest().andExpect(jsonPath("$.payer.email").value("cliente@example.invalid"))
            .andExpect(jsonPath("$.payer.name").value("Cliente local"))
            .andRespond(withSuccess("""
                {"id":"pref","sandbox_init_point":"https://sandbox.example.invalid","init_point":"https://live.example.invalid"}
                """, MediaType.APPLICATION_JSON));
        assertEquals("https://live.example.invalid", checkout.create(paymentId, customerId).checkoutUrl());
        server.verify();
    }
}
