package br.com.fooddelivery;

import br.com.fooddelivery.delivery.*;
import br.com.fooddelivery.finance.CourierPayout;
import br.com.fooddelivery.notifications.NotificationService;
import br.com.fooddelivery.orders.*;
import br.com.fooddelivery.payments.*;
import br.com.fooddelivery.reservations.*;
import java.nio.file.*;
import java.util.*;
import java.util.function.Consumer;
import java.util.regex.Pattern;
import org.junit.jupiter.api.Test;
import org.springframework.test.util.ReflectionTestUtils;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.mockito.Mockito.*;

class EstadosDocTest {
    // Exercita cada ação pública isoladamente a partir de cada estado, sem banco ou rede.
    private <T, E extends Enum<E>> void conferir(String titulo, Class<T> tipo, E[] estados,
            List<Consumer<T>> acoes) throws Exception {
        var construtor = tipo.getDeclaredConstructor();
        construtor.setAccessible(true);
        Set<String> transicoes = new TreeSet<>();
        for (var inicio : estados) {
            for (var acao : acoes) {
                var entidade = construtor.newInstance();
                ReflectionTestUtils.setField(entidade, "status", inicio);
                try { acao.accept(entidade); }
                catch (IllegalStateException rejeitada) { /* A guarda recusou a operação. */ }
                var fim = ReflectionTestUtils.getField(entidade, "status");
                if (fim != inicio) transicoes.add(inicio+" --> "+fim);
            }
        }
        var texto = Files.readString(Path.of(System.getenv("DOCS_ESTADOS")));
        var secao = texto.split("(?m)^## "+titulo+"\\s*$",2)[1].split("(?m)^## ",2)[0];
        var arestas = Pattern.compile("(?m)^ +([A-Z_]+ --> [A-Z_]+) *$").matcher(secao);
        Set<String> diagrama = new TreeSet<>();
        Set<String> nomes = new TreeSet<>();
        while (arestas.find()) {
            diagrama.add(arestas.group(1));
            nomes.addAll(List.of(arestas.group(1).split(" --> ")));
        }
        assertEquals(new TreeSet<>(Arrays.stream(estados).map(Enum::name).toList()),nomes,titulo);
        assertEquals(transicoes,diagrama,titulo);
    }

    @Test void pedido() throws Exception {
        List<Consumer<Order>> acoes = new ArrayList<>(List.of(Order::paid,Order::cancelUnpaid));
        for (var next : OrderStatus.values()) acoes.add(o -> o.transition(next));
        conferir("Pedido",Order.class,OrderStatus.values(),acoes);
    }

    @Test void reserva() throws Exception {
        List<Consumer<Reservation>> acoes = new ArrayList<>(List.of(Reservation::confirmPayment,
            Reservation::cancelUnpaid,Reservation::expireUnpaid,Reservation::cancelForHoursChange));
        for (var next : ReservationStatus.values()) acoes.add(r -> r.change(next));
        conferir("Reserva",Reservation.class,ReservationStatus.values(),acoes);
    }

    @Test void entrega() throws Exception {
        List<Consumer<DeliveryTask>> acoes = new ArrayList<>(List.of(d -> d.assign(null),DeliveryTask::cancel));
        for (var next : DeliveryStatus.values()) acoes.add(d -> d.advance(next));
        conferir("Entrega",DeliveryTask.class,DeliveryStatus.values(),acoes);
    }

    @Test void repasse() throws Exception {
        conferir("Repasse",CourierPayout.class,CourierPayout.Status.values(),List.of(
            CourierPayout::cancel, p -> p.decide(true,null,null), p -> p.decide(false,null,"motivo"),
            p -> p.recordPaid(null,"teste-123")));
    }

    @Test void pagamento() throws Exception {
        var repo = mock(PaymentRepository.class);
        var estornos = new MercadoPagoRefundService(repo,null,mock(NotificationService.class));
        var id = UUID.randomUUID();
        conferir("Pagamento",Payment.class,PaymentStatus.values(),List.of(
            p -> p.checkoutCreated("preferencia","teste"), p -> p.confirm("123"), p -> p.fail("123"),
            Payment::cancelPendingCheckout, Payment::requestFullRefund,
            p -> {
                when(repo.findById(id)).thenReturn(Optional.of(p));
                estornos.attempt(id); // Sem referência externa, esgota a via automática e exige revisão.
            },
            p -> {
                ReflectionTestUtils.setField(p,"order",mock(Order.class,RETURNS_DEEP_STUBS));
                when(repo.findByProviderReference("123")).thenReturn(Optional.of(p));
                estornos.providerConfirmedRefund("123");
            }));
    }
}
