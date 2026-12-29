package org.humanfirst.hahakaar;

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.List;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.server.ResponseStatusException;
import jakarta.validation.Valid;

@RestController
@RequestMapping("/api/v1/experiments")
public class ExperimentController {
	private final ExperimentRepository repository;
	private final String researchToken;

	public ExperimentController(ExperimentRepository repository,
			@Value("\u0024{hahakaar.research-token:}") String researchToken) {
		this.repository = repository;
		this.researchToken = researchToken;
	}

	@GetMapping
	public List<Experiment> list() {
		return repository.findTop100ByOrderByCreatedAtDesc();
	}

	@PostMapping
	@ResponseStatus(HttpStatus.CREATED)
	public Experiment create(@Valid @RequestBody ExperimentRequest request,
			@RequestHeader(value = "X-Research-Token", required = false) String suppliedToken) {
		if (researchToken.isBlank())
			throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE,
					"Experiment creation is disabled until HAHAAKAR_RESEARCH_TOKEN is configured.");
		if (suppliedToken == null || !MessageDigest.isEqual(researchToken.getBytes(StandardCharsets.UTF_8),
				suppliedToken.getBytes(StandardCharsets.UTF_8)))
			throw new ResponseStatusException(HttpStatus.UNAUTHORIZED, "Invalid research token.");
		if (!List.of("openai", "gemini", "anthropic").contains(request.provider().toLowerCase()))
			throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "Unsupported provider.");
		if (!List.of("logic_trap", "truth_trap", "confidence_trap", "coding_trap", "memory_trap", "human_trap")
				.contains(request.category()))
			throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "Unknown challenge category.");
		return repository.save(new Experiment(request.provider().toLowerCase(), request.modelId(), request.category(),
				request.datasetVersion(), request.notes()));
	}
}