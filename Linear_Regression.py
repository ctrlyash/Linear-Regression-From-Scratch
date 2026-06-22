import numpy as np
def predict(x,w,c):
    return np.dot(x,w) + c
def loss(y_actual, y_predicted):
    return np.mean((y_actual - y_predicted) ** 2)

def gradient_descent(x, y, w, c, lr):
    m = len(y)
    y_pred = predict(x, w, c)
    dw = (-2/m) * np.dot(x.T, (y - y_pred))
    dc = (-2/m) * np.sum(y - y_pred)
    w = w - lr * dw
    c = c - lr * dc
    return w, c

def train(x, y, lr, epochs):
    w = np.zeros(x.shape[1])
    c = 0
    losses = []
    for i in range(epochs):
        w, c = gradient_descent(x, y, w, c, lr)
        current_loss = loss(y, predict(x, w, c))
        losses.append(current_loss)
        if i % 100 == 0:
            print(f"Epoch {i} Loss: {current_loss}")
    return w, c, losses