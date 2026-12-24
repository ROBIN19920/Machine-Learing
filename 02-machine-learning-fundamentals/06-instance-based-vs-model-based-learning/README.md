# Instance-Based vs Model-Based Learning

## Instance-based learning
Instance-based learning retains training examples and predicts for a new case by comparing it with stored observations. A similarity measure, often based on distance between feature vectors, determines which examples are closest. The method does not necessarily build a compact global equation during training; much of the work happens when a prediction is requested.

**K-Nearest Neighbors (KNN)** is a common example. For classification, the method finds the (k) closest training observations and assigns a class using their labels, commonly by majority vote. For regression, it can combine the neighbors' target values. Feature scaling matters when distances are used because variables with larger numeric ranges can otherwise dominate the comparison.

Advantages include a simple learning procedure and the ability to represent local patterns. Limitations include storing many training examples, potentially expensive distance calculations at prediction time, sensitivity to the distance measure and feature scaling, and difficulty with high-dimensional data where similarity becomes less informative.

### Instance-based prediction

```mermaid
flowchart LR
  X[New input] --> D[Compare with stored training examples]
  T[Stored examples and labels] --> D
  D --> N[Select nearest neighbors]
  N --> V[Vote or aggregate targets]
  V --> P[Prediction]
```

## Model-based learning
Model-based learning fits a mathematical relationship from training data. Training estimates **model parameters** that define a **decision function** or prediction function. Once fitted, the model uses those parameters to generalize to new cases without comparing each new case against every stored training observation.

**Linear Regression** estimates coefficients for a numerical target, representing a linear relationship between features and the predicted value. **Logistic Regression** estimates class probabilities using a parameterized decision function and is commonly used for classification. These examples learn a compact set of parameters rather than relying on a neighborhood lookup for each prediction.

Model-based methods can provide compact, efficient predictions and generalize beyond exact training examples. Their limitations depend on the model assumptions: a simple form may not capture complex relationships, and performance can depend on the training data, feature representation, and fitting choices.

### Model-based prediction

```mermaid
flowchart LR
  D[Training examples] --> F[Fit parameters]
  F --> M[Trained model]
  X[New input] --> M
  M --> P[Prediction from learned function]
```

## Student placement example
Suppose each student is represented by IQ and CGPA, with a placement outcome as the target. An instance-based classifier can compare a new student's IQ and CGPA with stored students and predict from the outcomes of the nearest students. A model-based classifier instead fits a decision function from the training examples; it uses the learned parameters to estimate the placement class or probability for the new student's features.

In both cases, the training examples and target outcomes are used to learn. The difference is how the learned information is represented and applied: retained cases and neighbor comparisons versus a fitted function.

## Comparison

| Aspect | Instance-based learning | Model-based learning |
| --- | --- | --- |
| Learning mechanism | Retain examples and use similarity at prediction time | Fit parameters for a function from training data |
| Generalization | Local, based on nearby stored cases | Encoded in the fitted function and its assumptions |
| Model creation | May involve little explicit fitting beyond storing or indexing examples | Requires an optimization or parameter estimation step |
| Training-data storage | Often retains most or all examples | Usually can predict from parameters without retaining all training rows |
| Prediction process | Compare input with examples, then vote or aggregate | Apply the learned function to the input |
| Computational complexity | Prediction can be costly as stored data grows | Training may be costly; prediction is often compact and fast |
| Memory requirements | Can be high because examples are retained | Often lower after fitting, depending on model size |
| Example algorithms | K-Nearest Neighbors | Linear Regression; Logistic Regression |

## Conceptual difference

```mermaid
flowchart TB
  subgraph I[Instance-based]
    ID[Store training cases] --> IC[Compare new case with stored cases]
    IC --> IP[Combine nearest cases into prediction]
  end
  subgraph M[Model-based]
    MD[Training cases] --> MF[Fit model parameters]
    MF --> MM[Apply learned function to new case]
    MM --> MP[Prediction]
  end
```
