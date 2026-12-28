package org.humanfirst.hahakaar;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;

@SpringBootTest
@AutoConfigureMockMvc
class ResearchControllerTest {
    @Autowired MockMvc mvc;

    @Test void exposesSixCategories() throws Exception {
        mvc.perform(get("/api/v1/categories"))
            .andExpect(status().isOk())
            .andExpect(jsonPath("$.length()").value(6));
    }

    @Test void leaderboardDoesNotInventScores() throws Exception {
        mvc.perform(get("/api/v1/leaderboard"))
            .andExpect(status().isOk())
            .andExpect(jsonPath("$.status").value("no_published_results"))
            .andExpect(jsonPath("$.results.length()").value(0));
    }

    @Test void experimentListStartsEmpty() throws Exception {
        mvc.perform(get("/api/v1/experiments"))
            .andExpect(status().isOk())
            .andExpect(jsonPath("$.length()").value(0));
    }

    @Test void experimentCreationFailsClosedWithoutServerToken() throws Exception {
        mvc.perform(post("/api/v1/experiments").contentType(MediaType.APPLICATION_JSON)
            .content("{\"provider\":\"openai\",\"modelId\":\"test-model\",\"category\":\"logic_trap\",\"datasetVersion\":\"test-v1\"}"))
            .andExpect(status().isServiceUnavailable());
    }
}