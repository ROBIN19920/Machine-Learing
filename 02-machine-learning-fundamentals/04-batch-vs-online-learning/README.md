# Batch Learning vs Online Learning

## Batch learning
Batch learning, also called **offline learning**, fits a model using the complete training dataset available for a training run. Training commonly happens in a development or scheduled processing environment. The resulting model is evaluated, deployed, and used for predictions until a later model version replaces it.

When new observations arrive, the deployed batch model usually does not change immediately. They are collected and incorporated during a subsequent training run, which may retrain the model on the accumulated dataset or a selected historical window.

### Lifecycle

```mermaid
flowchart LR
  D[Collected training data] --> T[Train model offline]
  T --> E[Evaluate model]
  E -->|Meets requirements| P[Deploy model]
  P --> U[Serve predictions]
  U --> M[Monitor outcomes and new data]
  M --> R[Schedule periodic retraining]
  R --> D
```

### Strengths and limitations
Batch training can use a broad, stable snapshot of data and makes the training run easier to reproduce and evaluate before deployment. It also avoids modifying a live model for every incoming observation.

The full training data and computation must be available for a run. Large datasets may require substantial memory, storage, and processing time; data that cannot fit in memory may need partitioned or distributed processing. New behavior is incorporated only after the next training and deployment cycle, so a periodic schedule can lag behind a rapidly changing environment.

**Concept drift** is a change over time in the relationship between model inputs and outcomes, or in the distribution of the data itself. For example, user preferences or spam tactics can change. Periodic retraining can address drift, but a fixed schedule may leave a model stale between runs, while a full refresh can be costly.

## Online learning
Online learning updates a model incrementally as new observations arrive, either one at a time or in small batches. Instead of restarting training from scratch for every update, an estimator that supports incremental updates adjusts its current parameters using the new batch. Updates may occur in a production pipeline or a separate streaming process, provided safeguards and monitoring are in place.

### Lifecycle

```mermaid
flowchart LR
  S[Incoming observations] --> V[Validate and prepare batch]
  V --> U[Update current model]
  U --> Q[Monitor model and data]
  Q -->|Accept update| A[Serve updated model]
  A --> S
  Q -->|Quality or safety issue| B[Rollback to known-good version]
  B --> A
```

### Learning rate and operational controls
Many incremental estimators use a **learning rate** to control how strongly new observations change model parameters. If updates are too large, the model can react sharply to noise; if too small, it may adapt slowly to genuine change. The appropriate schedule depends on the estimator and data, and should be selected and monitored using held-out or otherwise reliable evaluation data.

Online learning can react quickly, process data that arrives continuously, and avoid holding the entire dataset in memory. It is useful for large streams and changing preferences. However, update order and data quality matter. Noisy, mislabeled, or malicious observations can degrade a model, and a live update can affect predictions before a complete offline review. Validate incoming batches, track metrics and data characteristics, retain model versions, and define rollback criteria.

Online learning is not simply periodic batch retraining. Periodic batch training creates a new model from a selected dataset on a schedule; online learning changes the current model incrementally as observations arrive. Some systems combine both, using incremental updates and occasional full retraining.

## Practical applications
- **Recommendation systems:** incorporate recent interactions to reflect changing interests.
- **Spam detection:** update with newly reviewed messages as spam behavior evolves.
- **Changing user preferences:** adapt predictions as recent behavior differs from historical patterns.
- **Real-time data streams:** learn from telemetry or events as they arrive.
- **Very large datasets:** process manageable batches when all training records cannot be held in memory at once.

These are possible use cases, not guarantees that online updates are always appropriate. Update safety, label availability, latency, and evaluation requirements determine the design.

## Comparison

| Aspect | Batch learning | Online learning |
| --- | --- | --- |
| Training approach | Fit using a full selected training dataset | Update incrementally from observations or small batches |
| Data processing | Collect and process a dataset for each run | Process data sequentially as it arrives |
| Model updates | New model generally produced during retraining | Current model can be adjusted repeatedly |
| Computational requirements | Larger scheduled training runs | Smaller, frequent updates; total cost depends on stream and estimator |
| Memory requirements | May need access to much or all of the training set | Often keeps only a batch and model state in memory |
| Complexity | Clear run boundaries; retraining and deployment pipeline required | Requires update orchestration, monitoring, and rollback controls |
| Adaptability | Changes only after retraining and deployment | Can react sooner to incoming data |
| Deployment considerations | Test a version before replacing the deployed one | Guard production updates against drift, noise, and harmful inputs |
| Typical applications | Stable workloads, scheduled refreshes, broad historical training | Streams, rapidly changing preferences, data too large for a single in-memory run |

## Conceptual comparison

```mermaid
flowchart TB
  subgraph B[Batch learning]
    BD[Accumulate dataset] --> BT[Train complete model]
    BT --> BP[Deploy version]
    BP --> BN[Collect later data]
    BN -. scheduled refresh .-> BD
  end
  subgraph O[Online learning]
    OD[Incoming batch] --> OU[Update current model]
    OU --> OP[Use updated model]
    OP --> OD
  end
```
