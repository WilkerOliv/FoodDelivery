package br.com.fooddelivery;

import java.nio.file.Files;
import java.nio.file.Path;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.test.web.servlet.setup.MockMvcBuilders;
import org.springframework.web.context.WebApplicationContext;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

@SpringBootTest(properties = {
    "spring.datasource.url=jdbc:h2:mem:doc;MODE=PostgreSQL;DB_CLOSE_DELAY=-1",
    "app.security.proxy-diagnostic=true", "springdoc.paths-to-match=/api/**", "springdoc.writer-with-order-by-keys=true"
})
class OpenApiDocTest {
    @Autowired WebApplicationContext context;

    @Test void exportarContrato() throws Exception {
        var mvc = MockMvcBuilders.webAppContextSetup(context).build();
        var result = mvc.perform(get("/v3/api-docs")).andExpect(status().isOk()).andReturn();
        Files.write(Path.of(System.getenv("DOCS_OUTPUT")), result.getResponse().getContentAsByteArray());
    }
}
