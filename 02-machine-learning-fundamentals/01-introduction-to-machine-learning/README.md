# Introduction to Machine Learning

## What is machine learning?
Machine learning (ML) is a field of computing in which a system uses data to fit a model that can make predictions or decisions on new cases. Instead of specifying every decision as a hand-written rule, a developer chooses a learning method and provides examples; the method adjusts a model to capture useful relationships in those examples.

An algorithm is the procedure used to learn. A model is the result of that procedure: a fitted representation of patterns that can be applied to new inputs. For example, a spam classifier can learn from messages paired with known spam or non-spam outcomes, then estimate a class for an unseen message.

## Traditional programming and machine learning

```mermaid
flowchart TB
  subgraph TP[Traditional programming]
    TI[Input] --> TR[Program: explicit rules]
    TR --> TO[Output]
  end
  subgraph ML[Machine learning]
    TD[Training data: examples] --> LA[Learning algorithm]
    LA --> TM[Trained model]
    NI[New input] --> TM
    TM --> P[Prediction]
  end
```

| Component | Meaning |
| --- | --- |
| Input | Information supplied to a program or model, such as message text or image pixels. |
| Explicit program | Rules written by people to map inputs to outputs. |
| Training data | Examples used to fit a model; in supervised tasks, examples include target outcomes. |
| Learning algorithm | A procedure that adjusts model parameters to capture relationships in training examples. |
| Trained model | The fitted result, used to map new inputs to predictions. |
| Prediction | The model's estimated output for a new case. |

In traditional programming, people specify rules and the program applies them to inputs. In ML, people provide data and a learning procedure; the fitted model summarizes patterns that relate inputs to outputs. The diagram's training and prediction stages are separate: the model is fitted from training data, then used on new input.

The algorithm does not necessarily discover causation or a perfect rule. It fits a representation according to its objective and the available data. Its usefulness depends on whether the examples represent the cases where it will be used.

## When machine learning is useful
ML is a strong option when explicit rules are difficult to write or maintain, but representative examples and a measurable outcome are available. It can adapt to subtle combinations of signals that would create a brittle collection of hand-built rules. Traditional programming remains suitable when requirements are explicit, stable, and naturally expressed as deterministic rules.

Examples include:

- **Email spam classification:** Learn associations between message characteristics and spam labels, then classify incoming messages.
- **Image classification:** Use labeled images to fit a model that predicts categories for new images.
- **Data mining:** Analyze large datasets to surface recurring relationships or groups that may not be obvious from individual records. Such patterns can guide investigation; they do not by themselves establish cause and effect.

## A brief history and adoption
Ideas about machine learning developed alongside early computing and artificial intelligence research in the mid-twentieth century. Early work explored whether machines could improve through experience. Over time, statistical methods and more capable computers made data-driven modeling practical across a wider range of problems. Recent adoption accelerated as digital services generated larger datasets and hardware, especially parallel processors, made it feasible to train increasingly complex models.

More data and faster computation do not guarantee better results: data quality, problem framing, and evaluation still matter. They did, however, make approaches that were once too costly or data-limited practical at scale.

