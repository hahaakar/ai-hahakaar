package org.humanfirst.hahakaar;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;

public record ExperimentRequest(@NotBlank @Size(max = 32) String provider, @NotBlank @Size(max = 160) String modelId,
		@NotBlank @Size(max = 40) String category, @NotBlank @Size(max = 80) String datasetVersion,
		@Size(max = 2000) String notes) {
}