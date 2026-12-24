# Tensors

## Introduction
A **tensor** is a data structure for organizing numerical values across one or more axes. Scalars, vectors, and matrices are low-rank tensors; arrays with three or more axes are higher-dimensional tensors. A tensor's axes can represent different kinds of structure, such as rows and columns, image height and width, or observations over time.

Machine learning uses tensors to store input features, targets, model parameters, and predictions in consistent shapes. NumPy provides multidimensional arrays for numerical computation. Scikit-learn commonly accepts two-dimensional feature matrices for tabular data, while TensorFlow, PyTorch, and other deep-learning frameworks use tensors as their central data representation. Each framework has its own APIs and may use different shape conventions for the same kind of data.

## Rank, shape, and number of elements
The **rank** (also called the number of dimensions or axes) is the count of axes in a tensor. It is not the count of values. The **shape** gives the length of each axis. The **size** is the total number of elements, equal to the product of the shape dimensions.

| Structure | Example shape | Rank | Number of elements | Interpretation |
| --- | --- | ---: | ---: | --- |
| Scalar | `()` | 0 | 1 | One value |
| Vector | `(4,)` | 1 | 4 | Four values along one axis |
| Matrix | `(3, 4)` | 2 | 12 | Three rows and four columns |
| 3D tensor | `(2, 3, 4)` | 3 | 24 | Two 3-by-4 matrices |
| 4D tensor | `(5, 2, 3, 4)` | 4 | 120 | Five groups of 3D tensors |

For a shape ( (d_1, d_2, \ldots, d_k) ),

\[
\text{rank} = k, \qquad \text{number of elements} = \prod_{i=1}^{k} d_i.
\]

A four-value vector therefore has rank 1, shape `(4,)`, and size 4. A matrix with shape `(3, 4)` has rank 2 and size 12. A data record may have four features, but that does not make the record itself a rank-4 tensor: represented as one feature vector, it has rank 1 and shape `(4,)`. A collection of such records forms a rank-2 feature matrix.

### Common tensor ranks
- **Scalar (0D):** one number, such as a measured temperature or a loss value.
- **Vector (1D):** an ordered sequence, such as the features for one record.
- **Matrix (2D):** rows and columns, such as records by features.
- **3D tensor:** three axes, often used for sequences with features or a single color image.
- **4D tensor:** four axes, often used for a batch of images or a batch of time-series sequences.
- **Higher-dimensional tensors:** five or more axes can group data along additional meaningful dimensions, such as batches, time, spatial coordinates, and channels.

These labels describe the number of axes; the meaning of each axis comes from the application.

## NumPy tensor properties
NumPy arrays expose four useful properties:

| Property | Meaning | Example for shape `(3, 4)` |
| --- | --- | --- |
| `ndim` | Number of axes (rank) | `2` |
| `shape` | Length of each axis | `(3, 4)` |
| `size` | Total element count | `12` |
| `dtype` | Numeric representation of each element | For example, `int64` or `float64` |

For example, `np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])` has `ndim == 2`, `shape == (3, 4)`, and `size == 12`. Its `dtype` depends on the values and any explicit dtype provided. A floating-point array with the same shape has the same rank, shape, and size, but can use more bytes per element.

## Tensors in machine-learning data
The dimensions below are illustrative examples. Actual shapes depend on the dataset, batching strategy, and framework conventions.

### Tabular records
Suppose student records contain two features: CGPA and IQ. One student's feature vector could have shape `(2,)`, for example `[3.6, 112]`. A dataset of 100 students could be represented by a feature matrix of shape `(100, 2)`: axis 0 indexes students and axis 1 indexes features. The number of features in an individual record is 2, while the feature matrix has rank 2. A target such as placement outcome is commonly stored separately, with one label per student.

### Text representations
Text can be represented numerically by assigning each word a vector. If each word vector has 50 values, a sentence with 12 tokens can be represented as a matrix of shape `(12, 50)`: tokens by vector components. A collection of 200 equally sized sentences could have shape `(200, 12, 50)`: sentences, tokens per sentence, and vector components. In practice, variable-length sentences are often padded or otherwise handled so batches have compatible shapes.

### Time-series data
A sequence with 30 time steps and 4 measured features per step can have shape `(30, 4)`: time steps by features. A batch of 64 sequences of that length can have shape `(64, 30, 4)`: sequences, time steps, and features. When sequence lengths vary, preprocessing may pad or group sequences before forming a dense batch.

### Images
A grayscale image with height 28 and width 28 can be stored as `(28, 28)`, with axes for rows and columns of pixels. Some APIs explicitly include a single channel and represent it as `(28, 28, 1)`. An RGB image commonly has shape `(height, width, channels)`, such as `(28, 28, 3)`, where the final axis contains red, green, and blue values. A batch of 100 RGB images at that illustrative resolution has shape `(100, 28, 28, 3)`.

Image layouts vary: some frameworks conventionally put channels first, such as `(channels, height, width)` or `(batch, channels, height, width)`. Always check the API's expected convention.

### Video
A video can be represented as a sequence of image frames. An illustrative RGB video with 60 frames, each 28 by 28 pixels, has shape `(60, 28, 28, 3)`: frames, height, width, and channels. A batch of 8 such videos can have shape `(8, 60, 28, 28, 3)`, corresponding to `(batch, frames, height, width, channels)`. Video layouts also vary across frameworks, so axis order should be verified.

## Tensor size and memory
The element count is the product of all dimensions. For shape `(100, 28, 28, 3)`,

\[
100 \times 28 \times 28 \times 3 = 235{,}200 \text{ elements}.
\]

The approximate storage for the values is the element count multiplied by the number of bytes per element:

\[
\text{storage in bytes} = \text{size} \times \text{bytes per element}.
\]

If the array uses 32-bit floating-point values (`float32`, 4 bytes each), it needs (235{,}200 \times 4 = 940{,}800) bytes for element data. That is about 0.941 MB using decimal megabytes (1 MB = 1,000,000 bytes), or about 0.898 MiB using binary mebibytes (1 MiB = 1,048,576 bytes). A 64-bit type uses twice as many bytes per value. This calculation estimates array payload only; object metadata and framework overhead can add memory use.

## Summary
Tensor rank counts axes, shape describes the length of each axis, and size counts all values. Understanding these properties makes it easier to organize tabular, text, time-series, image, and video data and to match arrays to the input conventions of a numerical or ML library.
