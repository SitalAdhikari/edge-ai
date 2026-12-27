- NN : faast and more stable <br>
- we get better result in low epoch. <br>
 
 -Normalization: mean = 0, std =1 <br>
- it helps to reach to the minima more faster: contoor plot (non uniform : )
<br>

<br>
- covariate shift: the distribution of the input changes, but the realtionship with the output not changed. <br>
- internal covariate shift: everytime changing of the prior weights, make the training of the around final layer weight unstable.. to stop this Batch Normalization required.
<br> <br>

calculate Z -> Normalize -> activation(z)  <br>
during normalization mean  and std is calculated in mini batch format. <br>
- but in testing, there is only one data .. mini batch.. <br>
- for this, we will maintain exponentially weighted moving average(EWMA).
- in EWMA, we  take the mean and std of all the mean and std calculated during training.
 
