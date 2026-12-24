# AI vs ML vs Deep Learning

## Definitions and relationship
**Artificial intelligence (AI)** is the broad area of building systems that perform tasks associated with intelligent behavior, such as reasoning, perception, or decision-making. **Machine learning (ML)** is an approach within AI that fits models from data. **Deep learning (DL)** is a family of ML methods based on neural networks with multiple layers.

```mermaid
flowchart TB
  AI[Artificial Intelligence]
  ML[Machine Learning]
  DL[Deep Learning]
  AI --> ML --> DL
```

The nested relationship indicates scope: AI includes approaches that do not learn from data, ML is one part of AI, and DL is one part of ML.

## Symbolic AI and expert systems
Symbolic AI represents knowledge with symbols and explicit rules. An expert system typically combines a **knowledge base** (facts and domain rules) with an inference process that applies those rules to a case. For example, a rule-based troubleshooting system might map a known symptom to a recommended check.

These systems can be understandable and effective in bounded domains where experts can state reliable rules. As problems become more complex, the number of interacting rules can grow, exceptions become hard to anticipate, and knowledge can be expensive to encode and maintain. ML offers another approach: fit patterns from examples rather than manually enumerate every case. The approaches can also be combined.

## Machine learning and deep learning
Many traditional ML workflows rely on **feature engineering**: people transform raw data into useful input variables, such as counts, measurements, or other summaries. A learning algorithm then fits a model using those features.

Deep learning uses neural networks made of layers of mathematical units. During training, the network adjusts numerical parameters so that successive layers can form useful representations of the input. This can enable **automatic feature extraction**, reducing the need to hand-design every representation, especially when data is complex and high-dimensional, such as images, audio, or text. Deep learning often needs substantial data and computation, and its learned representations can be harder to interpret.

Neural networks are mathematically inspired in a simplified way by biological neural systems. They are computational models operating on numbers and do not function exactly like the human brain.

## Image classification example
For a small image task, a traditional ML workflow might use features designed to summarize edges, shapes, or color distributions, then train a classifier on those features and labeled images. A deep learning workflow can take pixel values and learn useful intermediate image representations as part of training, followed by a classification output. Both learn from data; the key distinction is how much of the representation is learned by the model versus prepared through feature engineering.

| Aspect | Traditional ML workflow | Deep learning workflow |
| --- | --- | --- |
| Representation | Often relies more on human-designed features | Learns layered representations from data |
| Typical input | Engineered measurements or summaries | Often raw or lightly processed complex data |
| Image example | Classify using chosen image descriptors | Learn image features and class prediction jointly |

