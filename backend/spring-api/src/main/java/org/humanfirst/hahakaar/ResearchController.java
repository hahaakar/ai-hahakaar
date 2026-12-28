package org.humanfirst.hahakaar;

import java.util.List;
import java.util.Map;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/v1")
public class ResearchController {
    private static final List<Map<String, String>> CATEGORIES = List.of(
        Map.of("id", "logic_trap", "name", "Logic Trap"),
        Map.of("id", "truth_trap", "name", "Truth Trap"),
        Map.of("id", "confidence_trap", "name", "Confidence Trap"),
        Map.of("id", "coding_trap", "name", "Coding Trap"),
        Map.of("id", "memory_trap", "name", "Memory Trap"),
        Map.of("id", "human_trap", "name", "Human Trap")
    );

    @GetMapping("/health")
    public Map<String, Object> health() {
        return Map.of("status", "UP", "service", "ai-hahakaar-api", "version", "0.2.0");
    }

    @GetMapping("/categories")
    public List<Map<String, String>> categories() {
        return CATEGORIES;
    }

    @GetMapping("/leaderboard")
    public Map<String, Object> leaderboard() {
        return Map.of(
            "status", "no_published_results",
            "notice", "No verified experiment results are currently published. "
                + "Only independently reviewed results may appear here.",
            "results", List.of()
        );
    }
}
