# Predict-first Trace

## Original handwritten prediction
![alt text](image.png)

turn	condition	energy before	energy after	score after     printed line
1	    1	        5	            6	            0	            1 6 0
2	    0	        6	            4	            4	            2 4 4
3	    1	        4	            5	            4	            3 5 4
4	    0	        5	            3	            7	            4 3 7


## Actual output
>>> energy = 5
>>> score = 0
>>>
>>> for turn in range(1, 5):
...     if turn % 2 == 0:
...         energy -= 2
...         score += energy
...     else:
...         energy += 1
...     print(turn, energy, score)
...
1 6 0
2 4 4
3 5 4
4 3 7

## Difference and corrected mental model

There are no differences between my prediction and the actual output. Maybe the last line is the key of this program to becareful for indentation misseeing for only one output instead of the correct four outputs at the end.