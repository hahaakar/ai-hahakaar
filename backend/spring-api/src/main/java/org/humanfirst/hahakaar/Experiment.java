package org.humanfirst.hahakaar;

import java.time.Instant;
import java.util.UUID;
import jakarta.persistence.*;

@Entity
@Table(name = "experiments", indexes = { @Index(name = "idx_experiment_category", columnList = "category"),
		@Index(name = "idx_experiment_created", columnList = "created_at") })
public class Experiment {
	@Id
	private UUID id;
	@Column(nullable = false, length = 32)
	private String provider;
	@Column(nullable = false, length = 160)
	private String modelId;
	@Column(nullable = false, length = 40)
	private String category;
	@Column(nullable = false, length = 80)
	private String datasetVersion;
	@Column(nullable = false, length = 24)
	private String status;
	@Column(length = 2000)
	private String notes;
	@Column(name = "created_at", nullable = false)
	private Instant createdAt;

	protected Experiment() {
	}

	public Experiment(String provider, String modelId, String category, String datasetVersion, String notes) {
		this.id = UUID.randomUUID();
		this.provider = provider;
		this.modelId = modelId;
		this.category = category;
		this.datasetVersion = datasetVersion;
		this.status = "CREATED";
		this.notes = notes;
		this.createdAt = Instant.now();
	}

	public UUID getId() {
		return id;
	}

	public String getProvider() {
		return provider;
	}

	public String getModelId() {
		return modelId;
	}

	public String getCategory() {
		return category;
	}

	public String getDatasetVersion() {
		return datasetVersion;
	}

	public String getStatus() {
		return status;
	}

	public String getNotes() {
		return notes;
	}

	public Instant getCreatedAt() {
		return createdAt;
	}
}