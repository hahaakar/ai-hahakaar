package org.humanfirst.hahakaar;

import java.util.List;
import java.util.UUID;
import org.springframework.data.jpa.repository.JpaRepository;

public interface ExperimentRepository extends JpaRepository<Experiment, UUID> {
	List<Experiment> findTop100ByOrderByCreatedAtDesc();
}