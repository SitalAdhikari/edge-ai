
- Why weight initialization is imp? <br>
Ans:  problems: vanishing g.p. , exploding g.p. , and slow convergence <br>
Case 1: Zero Initialization:: no training happens coz: during gradient calculation  (weight2 = weight1 - lr. dLoss / dweight ) <br>
here in relu and tanh , backpropagation doesn't happen..<br>
but in sigmoid, here dL/dw11 = dL/dw12, hence whole MLP acts as a perceptron.
<br><br>
Case2: Non-zero constant value: all 1:: remain the linear model, like n neurons in a hidden layer like a single neuron <br> <br>

Case 3: Random Initialization: <br>
a. Small Random Values: gradient will be small or equal to 0 , so no update in the weight.: vanishing gradient problem
b. Large Random Values: : Saturation happen: slow training or vanishing g.d.
