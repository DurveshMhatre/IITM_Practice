# Maths Revision Practice (1)

**User:** Anonymous  
**Created:** 11/19/2026 4:16:14  
**Updated:** 11/20/2026 22:09:08  
**Exported:** 11/22/2026 15:49:39  
**Link:** [https://chatgpt.com/c/6afe2ab1-0748-83ee-aec4-9febc32bc224](https://chatgpt.com/c/6afe2ab1-0748-83ee-aec4-9febc32bc224)  

## Response:
14/11/2026, 20:36:51 · gpt-6

Good. You've completed most of the missing determinant and inverse-matrix work. Your understanding of invertibility is improving, but we need to correct one important calculation: **finding the inverse of a matrix**\.

# 1\. Section H — Determinants

| Question | Your answer | Evaluation |
|--------|--------|--------|
| H15 | If det = 0, matrix is not invertible | (Correct) |

Exactly right.

A square matrix is invertible if and only if its determinant is non-zero.

$$
\det(A)=0\Rightarrow A^{-1}\text{ does not exist}
$$

# 2\. Section I — Inverse matrices

| Question | Evaluation |
|--------|--------|
| I1 | (Correct) |
| I2 | (Incorrect) |
| I3 | (Correct) |
| I4 | (Partially correct) |
| I5 | (Correct) |
| I6 | (Correct) |
| I7 | Not attempted |

### I1 — Is the matrix invertible?

$$
A=\begin{bmatrix}1&2\\2&4\end{bmatrix}
$$

$$
\det(A)=1(4)-2(2)=4-4=0
$$

Correct: not invertible.

Your explanation about division by zero is also relevant because the inverse formula has the determinant in its denominator.

### I2 — Find the inverse

Given\:

$$
A=\begin{bmatrix}1&2\\3&4\end{bmatrix}
$$

For a 2 × 2 matrix, use\:

$$
A^{-1}=\frac{1}{ad-bc}
\begin{bmatrix}d&-b\\-c&a\end{bmatrix}
$$

**Step 1: Calculate determinant**

$$
\det(A)=1(4)-2(3)
$$

$$
=4-6=-2
$$

**Step 2: Interchange diagonal elements and change signs of off-diagonal elements.**

$$
\begin{bmatrix}4&-2\\-3&1\end{bmatrix}
$$

**Step 3: Divide by determinant.**

$$
A^{-1}=\frac{1}{-2}
\begin{bmatrix}4&-2\\-3&1\end{bmatrix}
$$

(Correct answer)

$$
\boxed{
A^{-1}=
\begin{bmatrix}
-2&1\\
3/2&-1/2
\end{bmatrix}
}
$$

Your answer had an incorrect top-left and bottom-left entry.

### I3 — Find inverse

$$
A=\begin{bmatrix}2&1\\1&1\end{bmatrix}
$$

Your answer\:

$$
\boxed{\begin{bmatrix}1&-1\\-1&2\end{bmatrix}}
$$

Correct\!

### I4 — Find k for a singular matrix

$$
A=\begin{bmatrix}k&2\\3&6\end{bmatrix}
$$

A singular matrix has determinant zero.

$$
6k-(2)(3)=0
$$

$$
6k-6=0
$$

$$
6k=6
$$

$$
\boxed{k=1}
$$

Your answer identified that the matrix is singular, but the determinant must equal zero, not one.

### I5 and I6

Both correct.

- I5: $I$ represents the identity matrix.
- I6: If $\det(A)=5$, then\:

$$
\det(A^{-1})=\frac{1}{\det(A)}=\frac15
$$

---

# 3\. Five-question concept check

**Your result**

# 4/5

(80% correct)

| Question | Result |
|--------|--------|
| 1\. Unit vector | (Correct) |
| 2\. Dot product | (Incorrect) |
| 3\. Scalar projection | (Correct) |
| 4\. Matrix addition rule | (Correct) |
| 5\. Determinant | (Correct) |

The only mistake was Question 2.

You answered $(8,15)$, but\:

$$
(2,3)\cdot(4,5)
=2(4)+3(5)
=8+15
=\boxed{23}
$$

Remember: dot product produces a single number, not a pair of numbers.

---

# 4\. Three remaining questions

Before we close Chapter 1, complete these three questions. They test whether you can apply the inverse and multiplication concepts without hints.

**Final Chapter 1 check**

[Submit answers]

**My recommendation\:** Don't restart the entire chapter. You have already demonstrated good progress. We should reinforce dot products, unit vectors, projections and inverse calculations, then do a mixed, timed exam-style test without section labels. That will test the original problem you identified: recognizing which mathematical method a question requires.

## Prompt:
19/11/2026, 04:17:03

Answers =&#x20;
I7 = No&#x20;
G8  = AB may differ from BA
**Calculate the inverse of [[2,0],[0,4]].**   - [[1/2,0],[0,1/4]]
Start Chapter 2 explain me concept with example and then give me practice Question from basic to advance - exam level.

## Response:
19/11/2026, 04:17:07 · gpt-6

> **Remembering**
>
>
> **Planning chapter lessons**
>
> I’m starting Chapter 2 from its foundation: systems of linear equations, matrix form, augmented matrices, and solution types. I’ll explain each idea with examples, then give graduated practice limited to today’s concepts.
>
> **Planned chapter lessons**
>
> 
>
> **Reviewed Chapter 2 title, syllabus, structure, and prior discussion**
>
> 
>
> Worked for 18s

Excellent\! **All 3 answers in the final Chapter 1 check are correct.**

- I7: Correct - a non-square matrix does not have an ordinary two-sided inverse.
- G8: Correct - matrix multiplication is generally not commutative, so $AB\neq BA$ in general.
- Inverse of the diagonal matrix: Correct.

(Chapter 1 completed)

We can now begin Chapter 2 of IIT Madras BS Data Science - Mathematics for Data Science II.

# Chapter 2 - Solving Systems of Linear Equations

Our objective: understand how to solve multiple linear equations systematically, identify how many solutions exist, and apply matrix methods in exam questions.

## Chapter 2 learning roadmap

We'll study these topics in order\:

1. Systems of linear equations and their solutions.
2. Matrix representation $AX=B$ and augmented matrices.
3. Elementary row operations.
4. Gaussian elimination and echelon form.
5. Rank of a matrix and pivot positions.
6. Consistency: unique, infinitely many, or no solutions.
7. Cramer's Rule and the inverse matrix method.
8. Free variables and exam-level mixed problems.

We will learn each method before practising it. No surprise questions on methods I haven't explained.

---

# Lesson 1 - Understanding systems of linear equations

## 1\. What is a system of linear equations?

A linear equation is an equation in which variables have power 1.

For example\:

$$
2x+y=5
$$

$$
x-y=1
$$

These are two linear equations containing two unknown variables: $x$ and $y$\.

When we need to solve both equations simultaneously, we call them a **system of linear equations**\.

Our objective is to find values of $x$ and $y$ that satisfy both equations.

## 2\. Solve your first system

Consider\:

$$
\begin{aligned}
2x+y&=5 \qquad (1)\\
x-y&=1 \qquad (2)
\end{aligned}
$$

**Step 1: Add both equations.**

$$
2x+y+x-y=5+1
$$

Notice that $+y$ and $-y$ cancel.

$$
3x=6
$$

$$
\boxed{x=2}
$$

**Step 2: Substitute x = 2 into equation (2).**

$$
x-y=1
$$

$$
2-y=1
$$

$$
\boxed{y=1}
$$

**Final solution**

# x = 2

# y = 1

Verify both equations\:

- $2(2)+1=5$ ✓
- $2-1=1$ ✓

Both equations are satisfied, so this is the solution.

## 3\. Three possible types of solutions

This is one of the most important concepts in Chapter 2.

[![8-02 Two-Variable Linear Systems](https://images.openai.com/static-rsc-4/pM5b9ZIxcoZ0sLeo31wLLUAOA_liQz5dCYwyvoZhWcBaQRAt8kYaLc2nZbLSZlnhPid-3ReA1II7DsqlcLzxRxiP30q4GotWpt9W9Je6VcB283Q5AvmHeGANHG1Up6fz1-G0Nd2N4QJEz4UfjsU4A_ne3gVvxCqwO5X4n0aokaRC2T8Fj_5VvMBK-FCEGUTM?purpose=fullsize)](https://www.andrews.edu/~rwright/Precalculus-RLW/Text/08-02.html)

**Case 1 - Unique solution**

Two lines intersect at exactly one point.

Example\:

$$
x+y=5,\quad x-y=1
$$

There is exactly one pair of values satisfying both equations.

---

[![Coincident Lines - Definition, Equation, Examples](https://images.openai.com/static-rsc-4/zJDxjIJZhX13Q9uFU88fPO6ICCHXZOqU76eOeqVwfWMqn5nN5eeYv6qwXj5k3H0RrfzNjBJnhZuqC_6tH5u1UNiCfp7kPAf0Ri7iznMaEtOEXRrBdhZsYryik_G3a3_NSj6OEsVjlthlX_5iIF0FQIWO8l50gOCM2OpwiqqKrOs0kx_yPudfnWMmR1DgKd-t?purpose=fullsize)](https://www.cuemath.com/geometry/coincident-lines/)

**Case 2 - Infinitely many solutions**

Both equations represent the same line.

Example\:

$$
x+y=5
$$

$$
2x+2y=10
$$

Every point on that line satisfies both equations.

---

[![Systems of Non-Linear Equations](https://images.openai.com/static-rsc-4/B4-D-t1F6Ba2RXE7qP02OLxRR-cG_oRDt5k2TMqhGvZ0Nl3T9vEebs7Jm7jkRds_0ffrQgiwMHy56-dz0DlPH_aL2kvXpR3Xq9bPTJoWMFDdWqnfJgLX2N7z5XA6b4wX7rwlYzlkB8RN2eiHkEr8V7ousEKzb3Egcz28kgj5ZjgRVCRAvNedVaBZdnF4DVmE?purpose=fullsize)](https://content.nroc.org/Algebra.HTML5/U10L2T2/TopicText/en/textbook.html)

**Case 3 - No solution**

Two lines are parallel and never intersect.

Example\:

$$
x+y=5
$$

$$
x+y=8
$$

The same expression cannot equal both 5 and 8.

**Exam recognition shortcut\:**

| Situation | Number of solutions |
|--------|--------|
| Lines intersect | One |
| Same line | Infinitely many |
| Parallel distinct lines | Zero |

## 4\. Representing equations using matrices

Now let's connect Chapter 1 matrices with Chapter 2.

Consider\:

$$
\begin{aligned}
2x+y&=5\\
x-y&=1
\end{aligned}
$$

We can separate the coefficients, variables and constants.

**Coefficient matrix**

$$
A=\begin{bmatrix}2&1\\1&-1\end{bmatrix}
$$

**Variable matrix**

$$
X=\begin{bmatrix}x\\y\end{bmatrix}
$$

**Constant matrix**

$$
B=\begin{bmatrix}5\\1\end{bmatrix}
$$

---

**Combined matrix equation**

$$
\boxed{AX=B}
$$

$$
\begin{bmatrix}2&1\\1&-1\end{bmatrix}
\begin{bmatrix}x\\y\end{bmatrix}
=
\begin{bmatrix}5\\1\end{bmatrix}
$$

This is called the **matrix representation of a system of linear equations**\.

Remember\:

- A = coefficient matrix
- X = unknown variable matrix
- B = constant matrix

The number of columns in A must equal the number of rows in X for multiplication to work.

## 5\. What is an augmented matrix?

An augmented matrix combines the coefficient matrix and the constants into one matrix.

From our example\:

$$
2x+y=5
$$

$$
x-y=1
$$

The augmented matrix is\:

$$
\boxed{
\left[
\begin{array}{cc|c}
2&1&5\\
1&-1&1
\end{array}
\right]
}
$$

The vertical line separates\:

- Left side: coefficients of variables.
- Right side: constant values.

Notice that the variables themselves are not written inside the augmented matrix.

### Another example

$$
\begin{aligned}
3x+2y&=7\\
4x-y&=6
\end{aligned}
$$

Coefficient matrix\:

$$
A=\begin{bmatrix}3&2\\4&-1\end{bmatrix}
$$

Augmented matrix\:

$$
\boxed{
\left[
\begin{array}{cc|c}
3&2&7\\
4&-1&6
\end{array}
\right]
}
$$

## 6\. A first exam-style example

Consider\:

$$
\begin{aligned}
x+y&=4\\
2x+2y&=8
\end{aligned}
$$

Look at the second equation. It is exactly twice the first equation.

Therefore, both equations represent the same line.

There are infinitely many solutions.

For example\:

- $x=1,y=3$
- $x=2,y=2$
- $x=3,y=1$

All satisfy both equations.

This type of question tests whether you can recognise dependent equations without doing lengthy calculations.

---

# 7\. Practice questions - Lesson 1

Now let's test your understanding. These questions progress from basic to exam level.

I am deliberately not giving you the formulas beside each question. You should practise recognising what the question requires.

## Level 1 - Basic understanding

**Q1.** What is a system of linear equations?

**Q2.** How many unknown variables are present?

$$
3x+2y=10
$$

$$
x-y=2
$$

**Q3.** Identify the coefficient matrix, variable matrix and constant matrix\:

$$
\begin{aligned}
2x+3y&=8\\
4x-y&=5
\end{aligned}
$$

**Q4.** Write the augmented matrix\:

$$
\begin{aligned}
x+2y&=6\\
3x+4y&=10
\end{aligned}
$$

## Level 2 - Formula application and calculations

**Q5.** Solve using the elimination method\:

$$
\begin{aligned}
x+y&=7\\
x-y&=3
\end{aligned}
$$

Find x and y.

**Q6.** Solve\:

$$
\begin{aligned}
2x+y&=8\\
x+y&=5
\end{aligned}
$$

**Q7.** Determine whether this system has a unique solution, infinitely many solutions, or no solution\:

$$
\begin{aligned}
x+y&=6\\
2x+2y&=12
\end{aligned}
$$

Explain why.

## Level 3 - Exam-level recognition

**Q8.** Determine the type of solution\:

$$
\begin{aligned}
2x+y&=5\\
2x+y&=8
\end{aligned}
$$

**Q9.** Express this system in matrix form $AX=B$, and write its augmented matrix\:

$$
\begin{aligned}
2x+3y+z&=10\\
x-y+2z&=5\\
3x+2y-z&=7
\end{aligned}
$$

**Q10.** A student says that the following system has infinitely many solutions because there are two equations and two unknowns\:

$$
\begin{aligned}
x+y&=4\\
x-y&=2
\end{aligned}
$$

Is the student correct? Solve the system and explain.

---

## How I want you to answer

- Show calculations for Q5, Q6 and Q10.
- For Q3, clearly separate A, X and B.
- For Q7 and Q8, explain your reasoning.
- For Q9, show both matrix representations.

**Important\:** Do not use Google or AI to solve these. I want to identify what you understand independently, so we can address mistakes properly.

Once you submit Q1-Q10, I'll evaluate your concept recognition separately from your calculation accuracy. Then we'll move to elementary row operations and Gaussian elimination.

## Prompt:
20/11/2026, 16:14:38

Q.1 Linear Equations are Equation have power 1 thats called system of linear equation. 
Q.2 2 variables are present x and y 
Q.3 coefficient matrix = [[2,3][4,-1]] variable matrix = [[x][y]] and constant matrix = [[8][5]]
Q.4 [[1,2][3,4]|[6][10]]
Q.5 x=2,y=1
Q.6 x=1, y=4
Q.7 Infinitely many solutions - both equation are same equations means same line means infinite solution. 
Q.8 Parallel lines No solutions. 
Q.9 [[2,3,1][1-1,2][3,2,-1]|[10,5,7]]
Q.10 No Equation is unique because Lines are interesting each other with distinct values when i solve it I get x=3 and y = -1

## Response:
20/11/2026, 16:14:45 · gpt-6

Good attempt. Your answers show that you understand the basic structure of systems of linear equations, matrix representation, and the three possible solution types.

However, there is one important gap: **you understand what a system represents, but need more practice solving the equations accurately.**

Let's evaluate all 10 questions.

# 1\. Your Chapter 2 - Lesson 1 results

# 6

Correct

# 1

Partial

# 3

Incorrect

---

Learning assessment: 10 questions attempted. Partial credit is awarded for a substantially correct answer.

| Question | Evaluation | Feedback |
|--------|--------|--------|
| Q1 | (Partial) | Definition needs refinement |
| Q2 | (Correct) | Two variables |
| Q3 | (Correct) | All three matrices correct |
| Q4 | (Correct) | Augmented matrix correct |
| Q5 | (Incorrect) | Calculation error |
| Q6 | (Incorrect) | Calculation error |
| Q7 | (Correct) | Infinitely many solutions |
| Q8 | (Correct) | No solution |
| Q9 | (Correct) | Matrix representation correct |
| Q10 | (Incorrect) | Correct method idea, arithmetic error |

## 2\. Corrections and explanations

### Q1 - Definition

Your answer: Linear equations have power 1.

That is correct for defining a linear equation, but a system means a collection of two or more equations considered together.

For example\:

$$
\begin{cases}
2x+y=5\\
x-y=1
\end{cases}
$$

Both equations must be satisfied simultaneously.

### Q5 - Solve using elimination

Given\:

$$
\begin{aligned}
x+y&=7 \quad (1)\\
x-y&=3 \quad (2)
\end{aligned}
$$

Add both equations\:

$$
2x=10
$$

$$
x=5
$$

Substitute into equation (1)\:

$$
5+y=7
$$

$$
y=2
$$

(Correct answer)

$$
\boxed{x=5,\quad y=2}
$$

### Q6 - Solve

$$
\begin{aligned}
2x+y&=8 \quad (1)\\
x+y&=5 \quad (2)
\end{aligned}
$$

Subtract equation (2) from equation (1)\:

$$
2x+y-(x+y)=8-5
$$

$$
x=3
$$

Substitute into equation (2)\:

$$
3+y=5
$$

$$
y=2
$$

$$
\boxed{x=3,\quad y=2}
$$

### Q7 - Infinitely many solutions

Correct\!

The second equation is twice the first\:

$$
2(x+y)=2(6)
$$

Both equations represent the same line.

### Q8 - No solution

Correct\!

$$
\begin{aligned}
2x+y&=5\\
2x+y&=8
\end{aligned}
$$

The left-hand sides are identical but the right-hand sides differ. No values of x and y can satisfy both.

### Q9 - Matrix representation

Your answer is correct. Written clearly\:

$$
A=\begin{bmatrix}
2&3&1\\
1&-1&2\\
3&2&-1
\end{bmatrix}
$$

$$
X=\begin{bmatrix}x\\y\\z\end{bmatrix},
\quad
B=\begin{bmatrix}10\\5\\7\end{bmatrix}
$$

$$
AX=B
$$

Augmented matrix\:

$$
\left[
\begin{array}{ccc|c}
2&3&1&10\\
1&-1&2&5\\
3&2&-1&7
\end{array}
\right]
$$

### Q10 - Unique solution

You correctly recognised that the lines intersect at one point. Your value of y was incorrect.

Given\:

$$
\begin{aligned}
x+y&=4\\
x-y&=2
\end{aligned}
$$

Add\:

$$
2x=6
$$

$$
x=3
$$

Substitute\:

$$
3+y=4
$$

$$
\boxed{y=1}
$$

The student is incorrect. Having two equations and two unknowns does not automatically guarantee infinitely many solutions. The actual relationship between the equations determines the number of solutions.

---

# 3\. Lesson 2 - Elementary Row Operations

Now we move to a central technique in Chapter 2.

Why do we need row operations?

Suppose we have\:

$$
\begin{aligned}
2x+y&=5\\
x-y&=1
\end{aligned}
$$

We can solve this using elimination. But what happens when there are three variables and three equations, or five variables and five equations?

Repeated manual elimination becomes difficult.

**Elementary row operations give us a systematic method to simplify matrices while preserving the solution set.**

## The three elementary row operations

### Operation 1 - Interchanging two rows

Notation\:

$$
R_1\leftrightarrow R_2
$$

This means exchange Row 1 and Row 2.

Example\:

$$
\begin{bmatrix}
2&3\\
1&4
\end{bmatrix}
$$

After interchanging\:

$$
\boxed{
\begin{bmatrix}
1&4\\
2&3
\end{bmatrix}
}
$$

The rows have swapped positions.

### Operation 2 - Multiplying a row by a non-zero number

Notation\:

$$
R_1\rightarrow 2R_1
$$

This means multiply every element of Row 1 by 2.

Example\:

$$
\begin{bmatrix}
1&2&3\\
4&5&6
\end{bmatrix}
$$

Multiply Row 1 by 2\:

$$
\boxed{
\begin{bmatrix}
2&4&6\\
4&5&6
\end{bmatrix}
}
$$

Important: multiplying a row by zero is not an elementary row operation.

### Operation 3 - Adding a multiple of one row to another

Notation\:

$$
R_2\rightarrow R_2-2R_1
$$

This means\:

1. Multiply Row 1 by 2.
2. Subtract that result from Row 2.
3. Replace Row 2 with the new result.

Example\:

$$
\begin{bmatrix}
1&2&3\\
2&5&8
\end{bmatrix}
$$

First\:

$$
2R_1=[2,4,6]
$$

Then\:

$$
R_2-2R_1=[2,5,8]-[2,4,6]
$$

$$
=[0,1,2]
$$

Result\:

$$
\boxed{
\begin{bmatrix}
1&2&3\\
0&1&2
\end{bmatrix}
}
$$

**Remember these three operations**

| Operation | Notation |
|--------|--------|
| Swap rows | $R_1\leftrightarrow R_2$ |
| Multiply row | $R_1\rightarrow kR_1$, $k\neq0$ |
| Add row multiple | $R_2\rightarrow R_2+kR_1$ |

## 4\. Why row operations are useful: a complete example

Solve this system\:

$$
\begin{aligned}
x+y&=5\\
2x+3y&=12
\end{aligned}
$$

First, construct its augmented matrix\:

$$
\left[
\begin{array}{cc|c}
1&1&5\\
2&3&12
\end{array}
\right]
$$

We want to eliminate the 2 below the first pivot.

Apply\:

$$
R_2\rightarrow R_2-2R_1
$$

Calculation\:

$$
[2,3,12]-2[1,1,5]
$$

$$
=[2,3,12]-[2,2,10]
$$

$$
=[0,1,2]
$$

New matrix\:

$$
\left[
\begin{array}{cc|c}
1&1&5\\
0&1&2
\end{array}
\right]
$$

This represents\:

$$
\begin{aligned}
x+y&=5\\
y&=2
\end{aligned}
$$

Therefore\:

$$
x+2=5
$$

$$
\boxed{x=3,\quad y=2}
$$

This process is the foundation of Gaussian elimination, which we will study next.

---

# 5\. Practice - Elementary row operations

Complete these questions before we move to Gaussian elimination.

## Level 1 - Basic

**Q1.** What are the three elementary row operations?

**Q2.** Apply $R_1\leftrightarrow R_2$\:

$$
\begin{bmatrix}
2&3\\
4&5
\end{bmatrix}
$$

**Q3.** Apply $R_1\rightarrow 3R_1$\:

$$
\begin{bmatrix}
1&2&3\\
4&5&6
\end{bmatrix}
$$

## Level 2 - Calculation

**Q4.** Apply $R_2\rightarrow R_2-2R_1$\:

$$
\begin{bmatrix}
1&2&3\\
2&5&8
\end{bmatrix}
$$

**Q5.** Apply $R_2\rightarrow R_2+3R_1$\:

$$
\begin{bmatrix}
2&1&4\\
1&3&5
\end{bmatrix}
$$

## Level 3 - Exam application

**Q6.** Solve using elementary row operations\:

$$
\begin{aligned}
x+y&=6\\
2x+y&=9
\end{aligned}
$$

Show the augmented matrix and each row operation.

**Q7.** Solve\:

$$
\begin{aligned}
x+2y&=8\\
2x+3y&=13
\end{aligned}
$$

Use row operations, not ordinary elimination alone.

**Q8.** Is the following operation valid?

$$
R_1\rightarrow 0R_1
$$

Explain why or why not.

**Q9.** Apply $R_3\rightarrow R_3-2R_1$\:

$$
\begin{bmatrix}
1&2&1\\
3&4&5\\
2&6&7
\end{bmatrix}
$$

**Q10.** A student performs\:

$$
R_2\rightarrow R_2-3R_1
$$

on\:

$$
\begin{bmatrix}
1&2&3\\
3&8&10
\end{bmatrix}
$$

Find the resulting matrix.

---

**Your next milestone\:** Master these 10 questions. Then we'll learn Gaussian elimination, echelon form, pivots and rank - the concepts that will help you solve larger IIT Madras examination problems systematically.

## Prompt:
20/11/2026, 17:24:06

Q.1 Interchanging rows, Scaler multiplication to one row, Multiple operations like addition/subtraction with multiplication
Q.2 [[4,5][2,3]]
Q.3 [[3,6,9][4,5,6]]
Q.4 [[1,2,3][0,1,2]]
Q.5 [[2,1,4][7,6,17]]
Q.6 [[1,1][0,1]|[12,3] ,y=3 then x+y=6 = x+3=6 hence x=3
Q.7 [[1,2][0,1]|[8,3]] we get y=3 so x+6=8 so hence x = 2
Q.8 R1->0R1 is valid but it will make row one to 1 value in row 1 
Q.9 [[1,2,1][3,4,5][0,2,5]]
Q.10 [[1,2,3][0,2,1]]

## Response:
20/11/2026, 17:24:17 · gpt-6

> **Grading matrix work**
>
> I’m scoring Q6 as correct with a notation typo: the first right-hand value should be 6, not 12. Q8 is incorrect because a row cannot be multiplied by zero. I’ll reteach that rule and check understanding before continuing.
>
> Worked for 8s

# Chapter 2 — Lesson 2: Elementary Row Operations

Good work. Your calculations in Q2–Q5 and Q9–Q10 are all correct. You are applying row operations accurately. There are two areas to correct: **the terminology in Q1** and **the rule behind Q8**\.

Let's grade each answer carefully.

## Answer-by-answer evaluation

| Question | Result | Feedback |
|--------|--------|--------|
| Q1 | (Partial) | You identified the three operations, but need more precise terminology. |
| Q2 | (Correct) | Row interchange is correct. |
| Q3 | (Correct) | Every element in R1 was multiplied by 3. |
| Q4 | (Correct) | Correct subtraction and resulting row. |
| Q5 | (Correct) | Correct addition and arithmetic. |
| Q6 | (Correct) | Correct solution: x = 3, y = 3. One notation correction below. |
| Q7 | (Correct) | Correct solution: x = 2, y = 3. |
| Q8 | (Incorrect) | Multiplying a row by zero is not a valid elementary row operation. |
| Q9 | (Correct) | Correct third-row calculation. |
| Q10 | (Correct) | Correct resulting matrix. |

**Score: 8/10** — one partial answer and one conceptual error.

## Two important corrections

### 1\. Q1 — Learn the exact three operations

1. **Row interchange\:** $R_1 \leftrightarrow R_2$
2. **Scalar multiplication\:** $R_1 \rightarrow kR_1$, where $k\neq 0$\.
3. **Row replacement\:** $R_2 \rightarrow R_2+kR_1$\.

Your third answer was close. The formal name is row replacement: adding a multiple of one row to another.

### 2\. Q6 — Small matrix notation correction

Your final solution was correct, but the augmented matrix should be\:

$$
\left[\begin{array}{cc|c}
1&1&6\\
0&1&3
\end{array}\right]
$$

The first right-hand-side value is **6, not 12**\. Your subsequent calculation correctly used 6.

### 3\. Q8 — Important concept

The elementary row operation\:

$$
R_1\rightarrow 0R_1
$$

is **invalid**\.

Why? Because multiplying a row by zero destroys its original information. Elementary row multiplication must use a non-zero scalar.

For example\:

- $R_1\rightarrow 5R_1$\: Valid.
- $R_1\rightarrow -2R_1$\: Valid.
- $R_1\rightarrow \frac12R_1$\: Valid.
- $R_1\rightarrow 0R_1$\: Invalid.

---

## Quick concept check before Gaussian elimination

Answer these two questions in your own words.

**Q1.** Is $R_2\rightarrow -3R_2$ a valid elementary row operation? Why?

**Q2.** Is $R_1\rightarrow 0R_1$ valid? What happens to the original row?

Once these are clear, we'll move to **Lesson 3: Gaussian Elimination and Row Echelon Form**, where you'll learn how to solve larger systems systematically.

## Prompt:
20/11/2026, 17:29:30

Q.1 yes its valid elementary row operations because -3 is valid scaler constant value.&#x20;

Q.2 Invalid Its not valid row elementry operation because 0 is invalid scaler constant value.&#x20;

Continue all at once explain me and then ask me basic - hard to exam level questions.

4. Gaussian elimination and echelon form.
5. Rank of a matrix and pivot positions.
6. Consistency: unique, infinitely many, or no solutions.
7. Cramer's Rule and the inverse matrix method.
8. Free variables and exam-level mixed problems.

## Response:
20/11/2026, 17:30:19 · gpt-6

Both answers are correct. **2/2.** You understand the non-zero scalar rule now.

We'll cover all five remaining topics together, as requested. I'll explain the concepts, show worked examples, connect them to one another, and then give you a progressive practice set from basic to IIT Madras BS exam level.

# Chapter 2 — Systems of Linear Equations

## Complete lesson: Topics 4–8

The topics are connected. The main workflow is\:

**Start with an augmented matrix**

**Gaussian elimination**

Convert the matrix into row echelon form

**Identify pivots and calculate rank**

**Check consistency**

Unique / infinitely many / no solutions

**Find the solution**

Back substitution, free variables, Cramer's Rule or inverse

---

# 4\. Gaussian Elimination and Row Echelon Form

## A. What is Gaussian elimination?

Gaussian elimination is a systematic method for solving simultaneous linear equations using elementary row operations.

Our goal is to transform a matrix into **Row Echelon Form (REF)**\.

Three things to remember\:

1. All zero rows, if any, must be at the bottom.
2. Each leading non-zero entry (pivot) in a lower row must be to the right of the pivot above it.
3. All entries below each pivot must be zero.

## B. What is a pivot?

A pivot is the first non-zero entry in a non-zero row of a matrix in echelon form.

Example\:

$$
\begin{bmatrix}
\boxed{2}&3&4\\
0&\boxed{5}&6\\
0&0&\boxed{7}
\end{bmatrix}
$$

The pivot positions are\:

- Row 1, Column 1
- Row 2, Column 2
- Row 3, Column 3

There are 3 pivots.

## C. Complete worked example — 2 variables

Solve\:

$$
x+y=5
$$

$$
2x+3y=12
$$

**Step 1: Convert into augmented matrix.**

$$
\left[\begin{array}{cc|c}
1&1&5\\
2&3&12
\end{array}\right]
$$

**Step 2: Make the number below the first pivot zero.**

Operation\:

$$
R_2\rightarrow R_2-2R_1
$$

Calculation\:

$$
[2,3,12]-2[1,1,5]
$$

$$
=[2,3,12]-[2,2,10]
$$

$$
=[0,1,2]
$$

New matrix\:

$$
\left[\begin{array}{cc|c}
1&1&5\\
0&1&2
\end{array}\right]
$$

This is row echelon form.

**Step 3: Back substitution.**

Second row\:

$$
y=2
$$

First row\:

$$
x+y=5
$$

$$
x+2=5
$$

$$
x=3
$$

(Final answer)

$$
\boxed{x=3,\quad y=2}
$$

## D. Three-variable example

Solve\:

$$
\begin{aligned}
x+y+z&=6\\
2x+y+z&=8\\
x+2y+3z&=14
\end{aligned}
$$

Augmented matrix\:

$$
\left[\begin{array}{ccc|c}
1&1&1&6\\
2&1&1&8\\
1&2&3&14
\end{array}\right]
$$

First operation\:

$$
R_2\rightarrow R_2-2R_1
$$

Second operation\:

$$
R_3\rightarrow R_3-R_1
$$

Result\:

$$
\left[\begin{array}{ccc|c}
1&1&1&6\\
0&-1&-1&-4\\
0&1&2&8
\end{array}\right]
$$

Next\:

$$
R_3\rightarrow R_3+R_2
$$

$$
\left[\begin{array}{ccc|c}
1&1&1&6\\
0&-1&-1&-4\\
0&0&1&4
\end{array}\right]
$$

Back substitution\:

$$
z=4
$$

$$
-y-z=-4
$$

$$
-y-4=-4\Rightarrow y=0
$$

$$
x+y+z=6
$$

$$
x+0+4=6\Rightarrow x=2
$$

(Final answer)

$$
\boxed{x=2,\quad y=0,\quad z=4}
$$

**Remember\:** Gaussian elimination takes you to REF. You then solve using back substitution.

---

# 5\. Rank of a Matrix and Pivot Positions

## A. What is rank?

The rank of a matrix is the number of pivot positions in its row echelon form.

In simple terms\:

**Rank = Number of non-zero rows in REF = Number of pivots.**

Example\:

$$
A=
\begin{bmatrix}
1&2&3\\
0&1&4\\
0&0&0
\end{bmatrix}
$$

There are two non-zero rows and two pivots.

Therefore\:

$$
\boxed{\operatorname{rank}(A)=2}
$$

## B. How to calculate rank?

Follow these steps\:

1. Take the given matrix.
2. Apply elementary row operations.
3. Convert it into REF.
4. Count the non-zero rows.

Worked example\:

$$
A=
\begin{bmatrix}
1&2&3\\
2&4&6\\
1&1&2
\end{bmatrix}
$$

Apply\:

$$
R_2\rightarrow R_2-2R_1
$$

$$
R_3\rightarrow R_3-R_1
$$

Result\:

$$
\begin{bmatrix}
1&2&3\\
0&0&0\\
0&-1&-1
\end{bmatrix}
$$

Swap rows 2 and 3\:

$$
\begin{bmatrix}
1&2&3\\
0&-1&-1\\
0&0&0
\end{bmatrix}
$$

Two non-zero rows.

$$
\boxed{\operatorname{rank}(A)=2}
$$

## C. Rank and nullity relationship

You studied this in Chapter 1. Let's connect it again.

$$
\boxed{\operatorname{Rank}(A)+\operatorname{Nullity}(A)=n}
$$

Here, $n$ is the number of columns of the coefficient matrix.

For example, if a matrix has 4 columns and rank 3\:

$$
3+\text{Nullity}=4
$$

$$
\boxed{\text{Nullity}=1}
$$

---

# 6\. Consistency: Unique, Infinite or No Solutions

This is one of the most important exam topics.

A system of equations can have three possible outcomes.

## A. Unique solution

Example\:

$$
x+y=5
$$

$$
x-y=1
$$

The lines intersect at one point.

$$
x=3,\quad y=2
$$

Condition\:

$$
\boxed{\operatorname{rank}(A)=\operatorname{rank}([A|B])=n}
$$

Here, $n$ is the number of variables.

## B. Infinitely many solutions

Example\:

$$
x+y=4
$$

$$
2x+2y=8
$$

Both equations represent the same line.

The augmented matrix becomes\:

$$
\left[\begin{array}{cc|c}
1&1&4\\
0&0&0
\end{array}\right]
$$

There is one pivot and two variables.

Therefore, one variable is free.

Let\:

$$
y=t
$$

Then\:

$$
x=4-t
$$

There are infinitely many solutions.

Condition\:

$$
\boxed{\operatorname{rank}(A)=\operatorname{rank}([A|B])<n}
$$

## C. No solution

Example\:

$$
x+y=4
$$

$$
x+y=7
$$

Subtract the first equation from the second\:

$$
0=3
$$

This is impossible.

Augmented matrix\:

$$
\left[\begin{array}{cc|c}
1&1&4\\
0&0&3
\end{array}\right]
$$

The last row represents\:

$$
0x+0y=3
$$

Impossible, so there is no solution.

Condition\:

$$
\boxed{\operatorname{rank}(A)\neq\operatorname{rank}([A|B])}
$$

## D. The most important comparison

| Condition | Result |
|--------|--------|
| rank(A) = rank($$A&#124;B$$) = n | Unique solution |
| rank(A) = rank($$A&#124;B$$) less than n | Infinitely many solutions |
| rank(A) differs from rank($$A&#124;B$$) | No solution |

Memorize this table. It is an important way to identify the answer even when a question does not explicitly ask you to solve the equations.

---

# 7\. Cramer's Rule and Inverse Matrix Method

These are two alternative methods for solving systems of linear equations.

## A. Cramer's Rule

Cramer's Rule uses determinants.

For two equations\:

$$
a_1x+b_1y=c_1
$$

$$
a_2x+b_2y=c_2
$$

First calculate\:

$$
D=
\begin{vmatrix}
a_1&b_1\\
a_2&b_2
\end{vmatrix}
$$

Then calculate\:

$$
D_x=
\begin{vmatrix}
c_1&b_1\\
c_2&b_2
\end{vmatrix}
$$

$$
D_y=
\begin{vmatrix}
a_1&c_1\\
a_2&c_2
\end{vmatrix}
$$

Finally\:

$$
\boxed{x=\frac{D_x}{D},\qquad y=\frac{D_y}{D}}
$$

This requires $D\neq0$\.

### Worked example

Solve\:

$$
2x+y=5
$$

$$
x-y=1
$$

**Step 1: Calculate D.**

$$
D=
\begin{vmatrix}
2&1\\
1&-1
\end{vmatrix}
$$

$$
D=(2)(-1)-(1)(1)=-3
$$

**Step 2: Calculate Dx.**

Replace the x-column with constants\:

$$
D_x=
\begin{vmatrix}
5&1\\
1&-1
\end{vmatrix}
$$

$$
D_x=-5-1=-6
$$

**Step 3: Calculate Dy.**

Replace the y-column with constants\:

$$
D_y=
\begin{vmatrix}
2&5\\
1&1
\end{vmatrix}
$$

$$
D_y=2-5=-3
$$

**Step 4: Calculate x and y.**

$$
x=\frac{-6}{-3}=2
$$

$$
y=\frac{-3}{-3}=1
$$

(Final answer)

$$
\boxed{x=2,\quad y=1}
$$

## B. Inverse Matrix Method

Remember the matrix equation\:

$$
AX=B
$$

If $A$ is invertible, multiply both sides by $A^{-1}$\:

$$
A^{-1}AX=A^{-1}B
$$

Since\:

$$
A^{-1}A=I
$$

We get\:

$$
\boxed{X=A^{-1}B}
$$

This requires\:

- A must be a square matrix.
- $\det(A)\neq0$\.

### Worked example

Solve\:

$$
2x+y=5
$$

$$
x-y=1
$$

Write\:

$$
A=
\begin{bmatrix}
2&1\\
1&-1
\end{bmatrix}
$$

$$
X=
\begin{bmatrix}
x\\y
\end{bmatrix},
\qquad
B=
\begin{bmatrix}
5\\1
\end{bmatrix}
$$

Calculate determinant\:

$$
\det(A)=-3
$$

Inverse formula\:

$$
A^{-1}=
\frac{1}{ad-bc}
\begin{bmatrix}
d&-b\\
-c&a
\end{bmatrix}
$$

Therefore\:

$$
A^{-1}=
\frac{-1}{3}
\begin{bmatrix}
-1&-1\\
-1&2
\end{bmatrix}
=
\begin{bmatrix}
1/3&1/3\\
1/3&-2/3
\end{bmatrix}
$$

Now\:

$$
X=A^{-1}B
$$

$$
=
\begin{bmatrix}
1/3&1/3\\
1/3&-2/3
\end{bmatrix}
\begin{bmatrix}
5\\1
\end{bmatrix}
$$

$$
=
\begin{bmatrix}
2\\1
\end{bmatrix}
$$

So\:

$$
\boxed{x=2,\quad y=1}
$$

Both methods give the same answer. Cramer's Rule is often convenient for small systems; Gaussian elimination is more flexible for larger systems.

---

# 8\. Free Variables and Exam-Level Problems

## A. What is a free variable?

A free variable is a variable that does not have a pivot position in the coefficient matrix.

Consider\:

$$
x+y+z=6
$$

$$
2x+2y+2z=12
$$

After row reduction\:

$$
\left[\begin{array}{ccc|c}
1&1&1&6\\
0&0&0&0
\end{array}\right]
$$

There are 3 variables but only 1 pivot.

- x has a pivot.
- y has no pivot.
- z has no pivot.

Therefore, y and z are free variables.

Let\:

$$
y=s,\qquad z=t
$$

From the first equation\:

$$
x+s+t=6
$$

$$
\boxed{x=6-s-t}
$$

The general solution is\:

$$
\boxed{(x,y,z)=(6-s-t,s,t)}
$$

where $s,t$ can be any real numbers.

## B. Free variables and nullity

The relationship is\:

$$
\text{Number of free variables}
=
n-\operatorname{rank}(A)
$$

This is also the nullity.

For 3 variables and rank 1\:

$$
\text{Nullity}=3-1=2
$$

So there are two free variables.

---

## C. How to recognize what an exam question wants

| Question wording | What you should identify |
|--------|--------|
| Reduce the matrix to echelon form | Gaussian elimination |
| Find the number of pivots | Pivot positions |
| Determine the rank | Count pivots |
| Test whether the system is consistent | Compare coefficient and augmented ranks |
| Find the number of solutions | Check consistency and free variables |
| Solve using determinants | Cramer's Rule |
| Solve using $A^{-1}$ | Inverse matrix method |
| Express the general solution | Introduce free variables |
| Find nullity | Number of columns minus rank |

This recognition step matters: don't start calculating until you know what the question is asking for.

# Practice workbook — Basic to IITM exam level

Now you will apply all five topics. The questions are arranged in increasing difficulty.

**Instructions\:**

- Show calculations for matrix questions.
- Write every row operation you perform.
- For rank and consistency questions, explain the reasoning.
- Do not use a calculator unless a question explicitly allows it.
- Try to identify the method before starting each question.

I am deliberately not including the answer key yet. I want to evaluate your actual understanding.

## Level 1 — Basic understanding

**Q1.** What is Gaussian elimination? What is its main objective?

**Q2.** Convert this matrix into row echelon form\:

$$
A=\begin{bmatrix}
1&2\\
2&5
\end{bmatrix}
$$

Show the row operation.

**Q3.** Find the number of pivots and rank\:

$$
A=\begin{bmatrix}
1&2&3\\
0&4&5\\
0&0&6
\end{bmatrix}
$$

**Q4.** Find the rank\:

$$
A=\begin{bmatrix}
1&2&3\\
2&4&6\\
3&6&9
\end{bmatrix}
$$

**Q5.** A coefficient matrix has 4 columns and rank 3. Find its nullity.

**Q6.** Identify the type of solution\:

$$
x+y=5
$$

$$
x-y=1
$$

Choose: unique, infinitely many, or no solution.

## Level 2 — Method application

**Q7.** Solve using Gaussian elimination\:

$$
\begin{aligned}
x+y&=7\\
2x+3y&=17
\end{aligned}
$$

Show the augmented matrix, row operation and final answer.

**Q8.** Convert into row echelon form and find the rank\:

$$
A=
\begin{bmatrix}
1&2&1\\
2&4&3\\
1&1&2
\end{bmatrix}
$$

**Q9.** Determine whether this system is consistent\:

$$
\begin{aligned}
x+y&=4\\
2x+2y&=10
\end{aligned}
$$

Explain using row operations.

**Q10.** Determine whether this system has a unique or infinitely many solutions\:

$$
\begin{aligned}
x+y+z&=6\\
2x+2y+2z&=12
\end{aligned}
$$

Find its general solution if possible.

**Q11.** Solve using Cramer's Rule\:

$$
\begin{aligned}
2x+y&=7\\
x-y&=2
\end{aligned}
$$

Calculate $D,D_x,D_y$ separately.

**Q12.** Solve using the inverse matrix method\:

$$
\begin{aligned}
x+y&=5\\
2x-y&=1
\end{aligned}
$$

Show $A$, $B$, $\det(A)$, $A^{-1}$, and $X$\.

## Level 3 — Intermediate to advanced

**Q13.** Find the rank and nullity\:

$$
A=
\begin{bmatrix}
1&2&3&4\\
2&4&6&8\\
1&1&1&1
\end{bmatrix}
$$

**Q14.** Examine the consistency of this system\:

$$
\begin{aligned}
x+y+z&=6\\
2x+2y+2z&=12\\
x-y+z&=2
\end{aligned}
$$

Find the number of free variables and express the general solution.

**Q15.** Find the value of $k$ for which the following system has infinitely many solutions\:

$$
\begin{aligned}
x+y&=4\\
2x+ky&=8
\end{aligned}
$$

Explain why.

**Q16.** For what value of $k$ does the following system have no solution?

$$
\begin{aligned}
x+2y&=5\\
2x+4y&=k
\end{aligned}
$$

## Level 4 — IITM-style exam challenge

**Q17.** Consider\:

$$
A=
\begin{bmatrix}
1&2&1\\
2&4&2\\
1&1&0
\end{bmatrix}
$$

Answer all\:

a. Find the rank of A.

b. Find the number of pivot positions.

c. Find the nullity.

d. Is A invertible? Explain.

**Q18.** Consider the augmented matrix\:

$$
\left[\begin{array}{ccc|c}
1&2&1&5\\
2&4&2&10\\
1&1&1&3
\end{array}\right]
$$

a. Reduce it to row echelon form.

b. Find the rank of the coefficient matrix.

c. Find the rank of the augmented matrix.

d. Determine whether the system is consistent.

e. Find the general solution, if possible.

**Q19.** A system has 4 variables. Its coefficient matrix has rank 2, and its augmented matrix also has rank 2.

Answer\:

a. Is the system consistent?

b. Does it have a unique or infinitely many solutions?

c. How many free variables are there?

d. What is its nullity?

**Q20.** A square coefficient matrix A has determinant zero.

Which statements are necessarily true?

1. A has no inverse.
2. The system $AX=B$ has no solution for every B.
3. The system may have infinitely many solutions for some B.
4. A must have rank smaller than its number of columns.

Select all correct statements and explain.

---

## Your progress tracker

**Chapter 2 mastery checklist**

# /

Mark a topic complete after you have demonstrated that you can solve its questions correctly.

## How we'll work through this

I recommend submitting **Q1–Q6 first**\. I'll check your understanding and calculations, explain every mistake, and then we'll move through the remaining levels.

One important point: don't worry about getting every question right immediately. Our goal is to make you recognize the method from the wording of an unfamiliar exam question, not just memorize solved examples.

## Prompt:
20/11/2026, 22:08:20

Q.1 Gaussian elimination method is using to Reduce the Matrix and Finding and values using elementary row operations.&#x20;

Q.2 REF [[1,2][0,1]] and RREF [[1,0][0,1] RREF is always Identity Matrix I know this question is aksing only for REF but i am telling you i know how to find RREF as well.&#x20;

Q.3 Pivot = 3 & rank = 3&#x20;

Q.4 Rank = 1&#x20;

Q.5 nullity =1&#x20;

Q.6 Unique Equation

Q.7 [[1,1][0,1]|[7,3]] R2-> R2-2R1 and x=4 and y =3

Q.8 Rank = 3

Q.9 Line are same but values are different thats why it is No solution

Q.10 Infinitely many solutions, both lines are exact same&#x20;

Q.11 x=3,y=1

Q12 A=[[1,1][2,-1]] B =[5,1] Det(A) = -3, A-1 = 1/-3[[-1,-1][-2,1]] and  x=2,y=3

Q.13 Rank = 2 and Nullity =2

Q.14 free variable = 1 and expression is (4-t,2,t)&#x20;

Q.15 k = 2 since it is single line expression so if we multiply eq1 by 2 we get same answer so k=2

Q.16 k=10 and its not n o solution eq its infinite solution exp&#x20;

Q.17 Rank = 2 Pivot = 2 nullity = 1, matrix is not invertible because det is 0,&#x20;

Q.18 [[1,2,1][0,-1,0][0,0,0]|[5,-2,0]], Rank is = 2 [[1,2,1][0,-1,0][0,0,0]], This system is consistent and has infinitely many solutions because Rank(A) = Rank[A|B] are same. general sol = (1-t,2,t)

Q.19 yes system is consistent because matrix rank == aug matrix, It has infinite solution, free variables are 2 and nullity is also 2 nullity == free variables.

**Q20.** A square coefficient matrix A has determinant zero.

Which statements are necessarily true?

1. A has no inverse. - right because det=0 cant be inverse.&#x20;
2. The system \$AX=B\$ has no solution for every B. - Wrong
3. The system may have infinitely many solutions for some B - right if det is 0 then system may have infinite solution&#x20;
4. A must have rank smaller than its number of columns. right. I need more complex and exam level Question.

## Response:
20/11/2026, 22:08:28 · gpt-6

> **Grading linear algebra**
>
> I’m checking each response against the underlying calculations. Most answers are correct, but the claim that every invertible matrix row-reduces to the identity needs the important condition that the matrix is square and full rank.
>
> **Assessing overall performance**
>
> I’m finding 17 responses essentially correct, with three needing revision: the RREF condition, the explanation for parallel equations, and the parameter question, where every value except 10 produces no solution.
>
> **Designing harder practice**
>
> I’m preparing an exam-level set covering rank, nullity, parameterized systems, Gaussian elimination, Cramer’s rule, augmented matrices, inverses, and determinant-based classification, with a mix of computation and reasoning.
>
> **Graded linear algebra, assessed performance, and designed harder practice**
>
> 
>
> ****
>
> 
>
> Worked for 31s

# Chapter 2 — Assessment and Advanced Practice

Your performance is strong. You've moved beyond simply applying row operations: you're now using rank, nullity, consistency and free variables to reason about systems.

**Assessment result: 17 fully correct, 3 requiring correction or clarification.**

You have understood most of this chapter. There are a few important distinctions to fix before moving to harder questions.

## 1\. Evaluation of your answers

| Question | Assessment | Feedback |
|--------|--------|--------|
| Q1 | (Correct) | Gaussian elimination uses elementary row operations to simplify a system and solve it. |
| Q2 | (Partial) | Your REF is correct. Your statement about RREF needs correction. |
| Q3 | (Correct) | 3 pivots, rank 3. |
| Q4 | (Correct) | Rank 1. |
| Q5 | (Correct) | Nullity = 4 − 3 = 1. |
| Q6 | (Correct) | Unique solution. |
| Q7 | (Correct) | x = 4, y = 3. |
| Q8 | (Correct) | Rank 3. |
| Q9 | (Partial) | No solution is correct, but the lines are not the same. |
| Q10 | (Correct) | Infinitely many solutions. |
| Q11 | (Correct) | x = 3, y = 1. |
| Q12 | (Correct) | Inverse matrix and solution are correct. |
| Q13 | (Correct) | Rank 2, nullity 2. |
| Q14 | (Correct) | General solution is correct. |
| Q15 | (Correct) | k = 2. |
| Q16 | (Partial) | You found the value for infinitely many solutions, not the values for no solution. |
| Q17 | (Correct) | All four conclusions are correct. |
| Q18 | (Correct) | REF, ranks, consistency and general solution are correct. |
| Q19 | (Correct) | All four answers are correct. |
| Q20 | (Correct) | Statements 1, 3 and 4 are correct. |

## 2\. Three corrections you must understand

### Correction A — RREF is not always the identity matrix

You wrote\:

> RREF is always Identity Matrix.

That is incorrect.

Consider\:

$$
A=
\begin{bmatrix}
1&2&3\\
0&1&4\\
0&0&0
\end{bmatrix}
$$

Its RREF is\:

$$
\begin{bmatrix}
1&0&-5\\
0&1&4\\
0&0&0
\end{bmatrix}
$$

This is RREF, but it is not an identity matrix.

**Remember\:**

- REF: zeros below pivots.
- RREF: pivots equal 1, and each pivot is the only non-zero entry in its column.
- Identity matrix: occurs as RREF for a square full-rank matrix.

### Correction B — Q9: No solution

You had\:

$$
x+y=4
$$

$$
2x+2y=10
$$

Divide the second equation by 2\:

$$
x+y=5
$$

Now compare\:

$$
x+y=4
$$

$$
x+y=5
$$

These are parallel, distinct lines, not the same line.

Subtracting gives\:

$$
0=1
$$

Therefore, no solution.

### Correction C — Q16: Read the question carefully

You had\:

$$
x+2y=5
$$

$$
2x+4y=k
$$

Multiply the first equation by 2\:

$$
2x+4y=10
$$

Therefore\:

- If $k=10$, infinitely many solutions.
- If $k\neq10$, no solution.

The question asked for the value of $k$ giving no solution. So the answer is\:

$$
\boxed{k\neq10}
$$

This is a question-reading issue, not a calculation issue.

---

## 3\. What your results tell us

You are now comfortable with\:

- Gaussian elimination and REF.
- Pivot positions and rank.
- Rank-nullity calculations.
- Consistency conditions.
- Cramer's Rule.
- Inverse matrix method.
- Free variables and general solutions.
- Determining whether a matrix is invertible.

The next challenge is combining these methods in unfamiliar questions, especially parameter-based systems and larger matrices.

# 4\. Advanced practice — IITM-style challenge set

These questions are deliberately more complex than the previous set. They combine multiple concepts, so you must decide which method to use.

**Difficulty progression\:** Intermediate → Advanced → Exam challenge.

## Level 1 — Matrix reduction and rank

**Q1. Find REF, rank, pivot positions and nullity.**

$$
A=
\begin{bmatrix}
1&2&-1&3\\
2&4&-2&6\\
1&1&1&0
\end{bmatrix}
$$

Answer\:

a. Convert A into REF.

b. Find the pivot positions.

c. Calculate rank(A).

d. Calculate nullity(A).

e. Identify the free variables.

**Q2. Find the RREF.**

$$
A=
\begin{bmatrix}
1&2&3\\
2&4&7\\
1&1&2
\end{bmatrix}
$$

Also determine whether A is invertible.

**Q3. Determine the rank of this matrix using row operations.**

$$
A=
\begin{bmatrix}
1&2&3&4\\
2&4&6&8\\
1&3&4&5\\
3&7&10&13
\end{bmatrix}
$$

Do not use determinants. Show your row operations.

## Level 2 — Free variables and consistency

**Q4. Solve the following system and express the general solution.**

$$
\begin{aligned}
x+y+z&=4\\
2x+3y+z&=7\\
x+2z&=k
\end{aligned}
$$

Find\:

a. The value of k for which the system is consistent.

b. Its rank.

c. The number of free variables.

d. Its general solution.

**Q5. A system has 5 variables.**

The coefficient matrix has rank 3, and the augmented matrix also has rank 3.

Determine\:

a. Is the system consistent?

b. Does it have a unique or infinitely many solutions?

c. How many free variables are present?

d. What is the nullity?

e. Can the system have no solution? Explain.

**Q6. Consider this augmented matrix.**

$$
\left[\begin{array}{ccc|c}
1&2&1&5\\
2&4&2&10\\
1&1&0&k
\end{array}\right]
$$

Find the value of k for which\:

a. The system has a unique solution.

b. The system has infinitely many solutions.

c. The system has no solution.

## Level 3 — Cramer's Rule and inverse matrix

**Q7. Solve using Cramer's Rule.**

$$
\begin{aligned}
2x+y-z&=1\\
x-y+2z&=5\\
3x+2y+z&=10
\end{aligned}
$$

Calculate\:

- D
- $D_x$
- $D_y$
- $D_z$

Then calculate x, y and z.

**Q8. Solve using the inverse matrix method.**

$$
\begin{aligned}
2x+y&=8\\
x+2y&=7
\end{aligned}
$$

Show\:

a. A and B.

b. Determinant of A.

c. Inverse of A.

d. $X=A^{-1}B$\.

## Level 4 — Advanced exam reasoning

**Q9. Parameter-based matrix problem**

Consider\:

$$
A(k)=
\begin{bmatrix}
1&1&1\\
1&k&1\\
1&1&k
\end{bmatrix}
$$

a. Find $\det(A)$\.

b. Find the value of k for which A is singular.

c. Find the rank when $k=1$\.

d. Find the nullity when $k=1$\.

e. When $k\neq1$, is A invertible?

**Q10. Multiple-concept examination problem**

Consider the system\:

$$
\begin{aligned}
x+y+z&=a\\
2x+2y+2z&=b\\
3x+3y+3z&=c
\end{aligned}
$$

Determine the conditions on a, b and c for\:

1. No solution.
2. Infinitely many solutions.
3. A unique solution.

Explain using the ranks of the coefficient and augmented matrices.

*Important\:* Do not assume that a system with three equations and three variables must have a unique solution.

---

## Recommended submission order

**Select your current practice batch**

[Start selected batch]

My recommendation: start with Q1–Q3 and show every row operation. I will grade your mathematical reasoning separately from arithmetic accuracy. We will aim for consistent accuracy before treating Chapter 2 as complete.



---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)