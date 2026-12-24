# Types of Machine Learning

Learning paradigms are commonly distinguished by the amount and kind of supervision available during training: whether examples have target labels, whether only some are labeled, or whether feedback arrives as rewards from interaction.

## Supervised learning
In supervised learning, the training data contains **input features** and a known **target** (also called the output or label). A model learns a relationship from input to target so it can predict targets for new inputs.

The target type distinguishes two major task categories:

| Category | Target | Examples |
| --- | --- | --- |
| Regression | Numerical, typically continuous | House price prediction; salary prediction |
| Classification | A category or class | Spam detection; placement prediction; rain prediction |

The distinction is about what is predicted: an estimated numeric value in regression, or a category in classification. A numeric code assigned to categories does not make the task regression if those values represent classes.

## Unsupervised learning
Unsupervised learning uses data without target labels. The goal is to identify structure or regularities in the input itself. Four common techniques are:

1. **Clustering** groups similar observations. Customer segmentation can group customers with similar purchasing behavior for further analysis.
2. **Dimensionality reduction** represents data with fewer input features while retaining useful structure. It can support visualization of high-dimensional data and may create new compact features. Principal component analysis (PCA) is one example: it constructs directions that capture variation in the data.
3. **Anomaly detection** identifies observations that differ substantially from typical patterns. Applications include flagging unusual transactions for fraud review or detecting manufacturing defects.
4. **Association rule learning** finds items or events that tend to occur together. In market basket analysis, a supermarket may discover that certain products often appear in the same basket. This can inform product placement or promotions; the association alone does not prove that one purchase causes another.

## Semi-supervised learning
Semi-supervised learning combines a relatively small set of labeled examples with a larger set of unlabeled examples. This can be useful when collecting data is easy but assigning accurate labels requires time or specialist effort. For example, people may be expensive to identify across a very large photo collection. A Google Photos people-grouping example illustrates using a small amount of user identification to help organize many photos into groups associated with the same person; the example conveys the value of combining sparse supervision with many unlabeled images.

## Reinforcement learning
Reinforcement learning (RL) studies how an **agent** learns through interaction with an **environment**. At each step, the agent observes the current situation, chooses an **action**, and receives feedback. A **policy** is the agent's strategy for choosing actions. The environment returns a **reward** for desirable outcomes or a **penalty** (often represented as a negative reward) for undesirable outcomes. The agent uses this feedback to improve its policy over time.

For a simple navigation example, an agent can try actions such as moving in different directions. Reaching a goal may earn a reward, while hitting an obstacle may incur a penalty. After repeated interactions, the agent can favor actions that lead to better outcomes. In game-playing, legal moves are actions, the game is the environment, and outcomes such as winning or losing provide feedback used to improve play.

```mermaid
flowchart LR
  A[Agent] -->|Action selected by policy| E[Environment]
  E -->|Observation and reward or penalty| A
```

The loop repeats: the environment responds to an action, and the agent uses the returned experience to guide later choices.

