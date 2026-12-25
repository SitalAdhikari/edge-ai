 # Notable questions that my mind asked:
 
 - torch.manual_seed(42) and random_state(42), are they same? <br>
  Ans: No, they use different Pseudo-Random Number Generator (PRNG) for it. Not only they both np.random.rand() also is different ..coz they have their own random number generator for python, numpy and pytorch. <br> <br>
  
 -  Does the true randomness can be found by the computers? <br>
 Ans: yes ,due to electrical noise <br> <br>
 
- how does computer guess the random number if we don't specify the initial seed ??
Ans: by OS randomness generator. <br> <br>

- how does OS generate random numbers? <br>
Ans: hardware random number generator exists  in cpu ... which uses random hardware electric signal flucations as source.   or, without hardware rng, OS can collect information from keyboard ad mouse event timing,. storage and devicce activity amd other system events. .. collect these data and do cryptographic mixing,, and dod cryptographic Pseudo random number generation(PRNG)
 <br> <br>
 
- How does cryptographic prng happens?
 Ans: again use mathematical algorithm for it by taking data collected from entropy of system events like keyboard, mouse.
