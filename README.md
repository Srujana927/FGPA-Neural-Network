# FPGA Neural Network for Iris Classification

A hardware implementation of a feed-forward neural network for Iris flower classification using **Verilog HDL**. The neural network is trained in **Python** using **TensorFlow**, and the learned parameters are converted into **16-bit fixed-point (Q8)** format before being exported as memory files for FPGA implementation.

This project demonstrates the complete workflow of deploying a machine learning model on FPGA, from software training to hardware realization.

---

## Project Overview

The objective of this project is to implement a simple neural network accelerator on an FPGA.

The workflow consists of:

- Training a neural network using TensorFlow
- Extracting trained weights and biases
- Converting floating-point values into fixed-point (Q8) representation
- Exporting weights as `.mem` files
- Designing the neural network hardware using Verilog HDL
- Verifying functionality through simulation
- Deploying the design using Xilinx Vivado

---

## Neural Network Architecture

```
             Input Layer
          (4 Iris Features)
                 │
                 ▼
        Hidden Layer (8 Neurons)
         ReLU Activation Function
                 │
                 ▼
        Output Layer (3 Neurons)
          Iris Class Prediction
```

Dataset:
- Iris Dataset

Input Features:
- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

Output Classes:
- Setosa
- Versicolor
- Virginica

---

## Project Workflow

```
          Iris Dataset
                │
                ▼
     TensorFlow Model Training
                │
                ▼
      Extract Learned Weights
                │
                ▼
     Fixed-Point Conversion (Q8)
                │
                ▼
       Generate .mem Files
                │
                ▼
     Verilog HDL Implementation
                │
                ▼
          Functional Simulation
                │
                ▼
         FPGA Synthesis (Vivado)
                │
                ▼
         Hardware Deployment
```

---

## Repository Structure

```
FPGA-Neural-Network/

├── python/
│   └── train_and_export.py
│
├── src/
│   ├── neuron.v
│   ├── layer.v
│   └── nn_top.v
│
├── sim/
│   ├── tb_neuron.v
│   ├── tb_layer.v
│   └── tb_nn_top.v
│
├── weights/
│   ├── input_hidden_weights.mem
│   ├── hidden_bias.mem
│   ├── hidden_output_weights.mem
│   ├── output_bias.mem
│   ├── test_data.mem
│   └── test_labels.mem
│
├── vivado/
│
├── docs/
│
└── README.md
```

---

## Technologies Used

- Python
- TensorFlow
- NumPy
- Scikit-learn
- Verilog HDL
- Xilinx Vivado
- Git
- GitHub

---

## Python Pipeline

The Python script performs the following tasks:

- Load the Iris dataset
- Split training and testing data
- Build a feed-forward neural network
- Train the model
- Evaluate classification accuracy
- Extract learned weights and biases
- Convert floating-point parameters into Q8 fixed-point format
- Export memory initialization files for FPGA implementation

---

## Generated Memory Files

The training script generates the following files:

- `input_hidden_weights.mem`
- `hidden_bias.mem`
- `hidden_output_weights.mem`
- `output_bias.mem`
- `test_data.mem`
- `test_labels.mem`

These files are used during hardware implementation and simulation.

---

## Hardware Modules

### neuron.v

Implements a single artificial neuron performing:

- Multiply-Accumulate (MAC)
- Bias Addition
- ReLU Activation

---

### layer.v

Implements a neural network layer by connecting multiple neuron modules.

---

### nn_top.v

Top-level module responsible for integrating all layers of the neural network.

---

### Testbenches

The `sim/` directory contains simulation testbenches for validating individual hardware modules.

---

## Running the Python Script

```bash
cd python
python train_and_export.py
```

The script automatically:

- trains the neural network
- evaluates performance
- generates fixed-point memory files

---


## Learning Outcomes

This project demonstrates practical experience with:

- Machine Learning Deployment
- Neural Networks
- Digital Hardware Design
- FPGA Development
- Fixed-Point Arithmetic
- Verilog HDL
- Hardware-Software Co-design

---

## Author

**Srujana**

B.Tech, Electrical Engineering

Indian Institute of Technology Kanpur