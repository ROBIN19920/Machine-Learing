# Tensors

## Overview

Tensors are data structures for representing numerical data across one or more dimensions. They provide a common way to organize inputs, targets, batches, images, sequences, and other data used by machine learning and deep learning systems.

In NumPy, tensors are represented by `ndarray` objects. The same general idea appears in machine learning libraries such as scikit-learn and deep-learning frameworks such as TensorFlow and PyTorch, although APIs and preferred axis conventions can differ.

## Scalars, vectors, matrices, and tensors

A tensor's **rank** is the number of axes (dimensions) it has. Scalar, vector, and matrix are familiar names for tensors of rank zero, one, and two.

| Representation | Rank | Example shape | Example |
| --- | ---: | --- | --- |
| Scalar | 0 | `()` | A single numeric value |
| Vector | 1 | `(4,)` | Four feature values |
| Matrix | 2 | `(3, 4)` | Three records with four features each |
| 3D tensor | 3 | `(2, 3, 4)` | Two matrices, each with three rows and four columns |
| 4D tensor | 4 | `(10, 28, 28, 1)` | A batch of ten grayscale images |
| Higher-rank tensor | 5 | `(4, 20, 64, 64, 3)` | Four videos, each with twenty RGB frames |

A vector containing four values is still a rank-1 tensor: its shape is `(4,)`, not rank 4. The number of values is its **size**.

## Core tensor properties

NumPy arrays expose several properties that describe their structure:

| Property | Meaning | Example |
| --- | --- | --- |
| `ndim` | Number of axes, also called rank | `2` |
| `shape` | Length of the array along each axis | `(3, 4)` |
| `size` | Total number of elements | `12` |
| `dtype` | Data type used to store each element | `int64`, `float32` |

For a tensor with shape `(3, 4)`, the size is:

\[
3 \times 4 = 12
\]

For a tensor with shape `(100, 28, 28, 3)`, the size is:

\[
100 \times 28 \times 28 \times 3 = 235{,}200
\]

The shape tells us how elements are organized; the size tells us how many elements there are in total.

## Creating tensors with NumPy

NumPy's `np.array()` function creates arrays from Python values and nested sequences.

```python
import numpy as np

scalar = np.array(7)
vector = np.array([10, 20, 30, 40])
matrix = np.array([[1, 2, 3], [4, 5, 6]])
tensor_3d = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]],
])

for name, tensor in {
    "scalar": scalar,
    "vector": vector,
    "matrix": matrix,
    "3D tensor": tensor_3d,
}.items():
    print(name, tensor.shape, tensor.ndim, tensor.size, tensor.dtype)
```

Adding another axis changes the rank and shape. It does not necessarily change the values or meaning of the underlying observations; it changes how they are grouped and indexed.

## Axes and shape interpretation

Each position in a shape describes one axis. For example, a matrix with shape `(5, 3)` contains five rows and three columns. In a tabular dataset, this commonly means five records and three features.

Axis meanings are determined by the application and the chosen convention. A shape alone does not tell us whether an axis represents records, time steps, channels, or something else; that interpretation must be documented.

## Machine-learning data representations

### Tabular data

Suppose each student is described by CGPA, IQ, and an encoded location feature. One student can be represented by a feature vector with shape `(3,)`. A dataset containing 1,000 students can be represented by a feature matrix with shape `(1000, 3)`.

- One row represents one student.
- One column represents one feature.
- The complete feature matrix is rank 2.

The target labels (for example, placement outcome) are usually stored separately as a one-dimensional array with shape `(1000,)` for a single target per student.

### Text data

A numerical model cannot directly operate on raw words as ordinary numeric features. A text-processing pipeline first converts tokens into numerical representations. In a simple illustrative example, each word can be represented by a vector of four values.

- One word: shape `(4,)`.
- A sentence containing five word vectors: shape `(5, 4)`.
- A batch of eight equally sized sentences: shape `(8, 5, 4)`.

Real systems may use learned embeddings, token IDs, masks, padding, and other representations. The small vectors here are only for explaining the shape.

### Time-series data

A time-series dataset may contain observations at regular time intervals. If there are 365 days and two measured features per day, one series can have shape `(365, 2)`:

- Axis 0: time steps (days).
- Axis 1: measured features.

A batch of 32 such sequences can have shape `(32, 365, 2)`, where the first axis identifies the sequence in the batch.

### Images

An image is made up of pixels, with numerical values representing pixel intensity or colour.

- A grayscale image can be represented by `(height, width)`.
- An RGB image can be represented by `(height, width, 3)`, where the final axis contains red, green, and blue channels.
- A batch of RGB images can be represented by `(batch, height, width, 3)`.

For example, 100 RGB images of size 28 × 28 have shape `(100, 28, 28, 3)`. Frameworks may use a different channel order, such as `(batch, channels, height, width)`; always check the framework and model's expected convention.

### Videos

A video can be represented as a sequence of image frames. A batch of RGB videos can use the shape:

`(batch, frames, height, width, channels)`

For example, `(4, 20, 64, 64, 3)` represents four videos, each containing 20 RGB frames of size 64 × 64. The axes represent video batch, frame index, image height, image width, and colour channel.

## Tensor size and memory

The number of elements is the product of the dimensions in the shape:

\[
\text{size} = \prod_{i=1}^{n} d_i
\]

The approximate raw array storage is:

\[
\text{memory in bytes} = \text{size} \times \text{bytes per element}
\]

For a `float32` array with shape `(100, 28, 28, 3)`:

- Number of elements: 235,200.
- Storage per element: 4 bytes.
- Raw storage: 940,800 bytes.
- In MiB (dividing by 1,024²): approximately 0.897 MiB.

This estimates the array's element storage only. It excludes Python object overhead, temporary arrays, model parameters, gradients, and other runtime allocations. Compression and storage formats can also change the size of files on disk.

## Practical notebook

The accompanying [tensors.ipynb](tensors.ipynb) notebook creates tensors of different ranks, inspects their properties, and demonstrates tabular, text, time-series, image, and video-shaped data. It also calculates raw array memory requirements and includes practice exercises.

## Key takeaways

- A tensor is a structured collection of values that can have zero or more axes.
- Rank is the number of axes; shape records the length of each axis.
- Size is the total number of elements and is the product of the shape dimensions.
- Axis meaning depends on the application and must be interpreted in context.
- Machine-learning inputs commonly use matrices and higher-rank tensors to represent batches, sequences, images, and videos.
