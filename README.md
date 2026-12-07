# Linked Lists Exercises

Academic project developed for a university course. It contains two Python exercises that use linked lists.

## Contents

### Question 1: Hospital Triage Queue
A call queue for a hospital triage system, implemented with a linked list. Patients receive a numbered ticket marked as priority (P) or non-priority (NP). Priority patients are called before non-priority patients, and within each group the lowest number is called first. Non-priority numbers start at 1 and priority numbers start at 201.

### Question 2: Hash Table with Chaining
A hash table with 10 positions, where each position is the head of a singly linked list. It stores the 26 Brazilian states and the Federal District. The hash function uses the ASCII values of the two letters of the state abbreviation, and always returns 7 for DF.

## Structure

```
question1_triage/
question2_hash_table/
```

## How to run

```
python question1_triage/main.py
python question2_hash_table/main.py
```

## Requirements
- Python 3
