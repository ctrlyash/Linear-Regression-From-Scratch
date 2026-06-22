# 📈 Linear Regression From Scratch

A complete implementation of **Linear Regression from scratch using NumPy**, without relying on machine learning libraries for model training.

The objective of this project was to understand the mathematical foundations of Linear Regression, including **Mean Squared Error (MSE)**, **Gradient Descent**, **Weight Updates**, **Bias Updates**, and **Model Evaluation**.

---

## 🚀 Features

✅ Linear Regression implemented from scratch

✅ Multi-feature support

✅ Mean Squared Error (MSE) loss function

✅ Gradient Descent optimization

✅ Bias (intercept) term support

✅ Training loss tracking

✅ Model evaluation using R² Score

✅ Validation against Scikit-Learn's implementation

---

## 🛠️ Technologies Used

* Python
* NumPy
* Pandas
* Scikit-Learn (used only for validation)

---

## 📂 Project Structure

```text
Linear-Regression-From-Scratch/
│
├── Dataset.csv
├── Linear_Regression.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone <repository-url>
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🧠 How It Works

### 1️⃣ Initialize Parameters

The model starts with:

* Weights = 0
* Bias = 0

---

### 2️⃣ Make Predictions

Predictions are calculated using:

```python
y = np.dot(X, w) + c
```

where:

* X = Input Features
* w = Weights
* c = Bias
* y = Predicted Output

---

### 3️⃣ Calculate Loss

The model uses **Mean Squared Error (MSE)**:

```python
MSE = Mean((Actual - Predicted)^2)
```

The objective is to minimize this loss.

---

### 4️⃣ Gradient Descent Optimization

The model learns by:

* Computing gradients
* Updating weights
* Updating bias
* Repeating for multiple epochs

until the loss decreases and the model converges.

---

### 5️⃣ Training Process

```text
Initialize Parameters
        ↓
Make Predictions
        ↓
Calculate Loss
        ↓
Compute Gradients
        ↓
Update Parameters
        ↓
Repeat for N Epochs
```

---

## 📊 Validation Against Scikit-Learn

To verify correctness, the custom implementation was compared against Scikit-Learn's `LinearRegression` model on the same dataset.

### Results

| Model                          | R² Score |
| ------------------------------ | -------- |
| Custom Linear Regression       | 68.18%   |
| Scikit-Learn Linear Regression | 68.18%   |

🎯 **Result:** Both models achieved the exact same R² Score.

This confirms that the custom implementation correctly learned the relationship in the data and produces results equivalent to the industry-standard Scikit-Learn implementation.

---

## 📈 Sample Training Output

```text
Epoch 0 Loss: 534.27
Epoch 100 Loss: 128.42
Epoch 200 Loss: 95.17
Epoch 300 Loss: 81.54
...
```

Final Evaluation:

```text
R² Score: 68.18%
Scikit-Learn R² Score: 68.18%
```

---

## 🎓 Learning Outcomes

Through this project, I gained practical understanding of:

* Linear Regression
* Mean Squared Error (MSE)
* Gradient Descent
* Weight Optimization
* Bias Optimization
* Numerical Computing with NumPy
* Model Evaluation using R² Score
* Comparing custom implementations with industry-standard libraries

---

## 🔮 Future Improvements

* Stochastic Gradient Descent (SGD)
* Mini-Batch Gradient Descent
* L1/L2 Regularization
* Feature Scaling Pipeline
* Model Serialization
* Visualization of Training Loss
* Interactive Web Interface

---

## 👨‍💻 Author

**Yash Dadhich**

B.Tech Artificial Intelligence & Machine Learning

---

⭐ If you found this project useful, consider giving it a star!
