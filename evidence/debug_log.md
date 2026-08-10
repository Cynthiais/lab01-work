# Traceback and Repair Log

## Observation and exception type

    TypeError: '<' not supported between instances of 'str' and 'int'

## First relevant frame in my code

    File "c:/Users/user/Desktop/pyg/lab01_student_starter/lab01-work/src/lab01.py", line 35, in format_student_record
    if score < 0 or score > 100:
       ^^^^^^^^^

## Smallest reproducible case

    format_student_record("Lin", "eighty")

## Hypothesis and evidence

    "eighty" is string not integer
    TypeError

## Minimal repair and verification command

    filtered only integer and remove the print call

