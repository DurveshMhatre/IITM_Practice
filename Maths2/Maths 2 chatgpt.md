# Maths Revision Practice

**User:** Anonymous  
**Created:** 9/9/2026 19:29:38  
**Updated:** 11/14/2026 20:59:39  
**Exported:** 11/22/2026 15:49:14  
**Link:** [https://chatgpt.com/c/6aa1664a-0a6c-83e8-ac1e-7eb483d61b4a](https://chatgpt.com/c/6aa1664a-0a6c-83e8-ac1e-7eb483d61b4a)  

## Prompt:
09/09/2026, 19:30:26

This is my syllabus I doing revision for maths 2 subject for end term exam. i have Attached End term previous year question paper i want to do a lot of question practice to atleast pass in exam and when i see any question i can easily solve by just reading the question mean this question will uses this concept and then i will apply formulas and methods to solve it properly and solve it and find correct answer only. 
Lets start with Chapter 1 Vector and Matrices
start with explaining concept associated with practice question from easy to hard question for particular concept

[Attachment: Pasted text.txt]

[Attachment: MATH2 SEPT 25 AN.pdf]

[Attachment: MATH2 SEPT 25 FN.pdf]

[Attachment: Maths2 Jan 26 AN.pdf]

[Attachment: Maths2 Jan 26 FN.pdf]

## Response:
09/09/2026, 19:30:30 · gpt-5-6

> **Found and validated Chapter One file search parameters**
>
> 
>
> Worked for 9s

Yes. We’ll do this as **exam-oriented revision**, not just theory.

I checked your syllabus and the previous-year papers you attached. Chapter 1 is explicitly **Vector and Matrices**, covering vectors, matrices, systems of linear equations, and determinants. `Pasted text.txt` The syllabus also specifically includes matrix multiplication/properties and determinant operations/minors. `Pasted text.txt` `Pasted text.txt`

The PYQs also show that questions can test things like **orthogonality, rotations, determinant changes under row operations, and vector calculations**, so we should train you to recognize the concept immediately. `Maths2 Jan 26 FN.pdf` `Maths2 Jan 26 FN.pdf`

# Chapter 1 - Vector and Matrices

We will follow this pattern for **every concept**:

> **Concept → How to recognize it → Formula → Easy question → Medium → Hard → PYQ-style → You solve → I check → Trick/mistake analysis**

Our goal is:

**See question → identify concept within 5-10 seconds → recall formula → execute → correct answer.**

---

# PART A - VECTORS

## 1. What is a vector?

A vector has:

- **Magnitude** - how large it is
- **Direction** - where it points

For example,

$$
\vec v=(3,4)
$$

is a 2-dimensional vector.

And

$$
\vec v=(2,-3,5)
$$

is a 3-dimensional vector.

Think of:

$$
\boxed{\vec v=(v_1,v_2,v_3)}
$$

as an arrow in 3D space.

---

# 2. Magnitude / Length of a vector

This is one of the **first formulas you should memorize**.

For

$$
\vec v=(a,b)
$$

magnitude is

$$
\boxed{|\vec v|=\sqrt{a^2+b^2}}
$$

For

$$
\vec v=(a,b,c)
$$

$$
\boxed{|\vec v|=\sqrt{a^2+b^2+c^2}}
$$

### Recognition trigger

If the question says:

- length of vector
- magnitude of vector
- norm of vector
- distance represented by vector

immediately think:

$$
\boxed{\sqrt{\sum v_i^2}}
$$

---

## Easy Question 1

Find the magnitude of

$$
\vec v=(3,4)
$$

### Your turn

Don't look for a complicated method.

Just apply the formula and give me the answer.

---

# 3. Vector addition

Suppose

$$
\vec a=(a_1,a_2)
$$

and

$$
\vec b=(b_1,b_2)
$$

Then:

$$
\boxed{\vec a+\vec b=(a_1+b_1,\ a_2+b_2)}
$$

Similarly,

$$
(a,b,c)+(x,y,z)
=
(a+x,b+y,c+z)
$$

### Recognition trigger

If you see:

> Find $u+v$

just add **corresponding components**.

---

## Easy Question 2

Given

$$
\vec a=(2,3,4)
$$

and

$$
\vec b=(1,-2,5)
$$

find

$$
\vec a+\vec b
$$

---

# 4. Scalar multiplication

If

$$
\vec v=(a,b,c)
$$

then

$$
k\vec v=(ka,kb,kc)
$$

Example:

$$
3(2,-1,4)
=
(6,-3,12)
$$

### Recognition trigger

Whenever a number is **outside** a vector:

$$
k(a,b,c)
$$

multiply every component by $k$.

---

## Easy Question 3

Find

$$
-2(3,-4,5)
$$

---

# 5. Subtraction of vectors

Nothing new.

$$
\vec a-\vec b
=
\vec a+(-\vec b)
$$

Therefore:

$$
(a,b,c)-(x,y,z)
=
(a-x,b-y,c-z)
$$

### Easy Question 4

$$
\vec a=(5,2,-1)
$$

$$
\vec b=(2,-3,4)
$$

Find:

$$
\vec a-\vec b
$$

---

# 6. Dot Product - VERY IMPORTANT

This is where you need strong question recognition.

For

$$
\vec a=(a_1,a_2,a_3)
$$

and

$$
\vec b=(b_1,b_2,b_3)
$$

the dot product is:

$$
\boxed{
\vec a\cdot\vec b
=
a_1b_1+a_2b_2+a_3b_3
}
$$

Notice:

### Vector × Vector → Number

Example:

$$
(1,2,3)\cdot(4,5,6)
$$

$$
=1(4)+2(5)+3(6)
$$

$$
=4+10+18
$$

$$
=32
$$

---

# 7. The BIG recognition rule: perpendicular vectors

If the question says:

- perpendicular
- orthogonal
- at right angles

your brain should immediately say:

$$
\boxed{\vec a\cdot\vec b=0}
$$

This is **extremely important** because your January 2026 paper contains a question explicitly asking about two vectors being perpendicular. `Maths2 Jan 26 FN.pdf`

### Example

Suppose

$$
\vec a=(x,2,3)
$$

and

$$
\vec b=(1,4,-2)
$$

are perpendicular.

Then:

$$
\vec a\cdot\vec b=0
$$

Therefore:

$$
x(1)+2(4)+3(-2)=0
$$

$$
x+8-6=0
$$

$$
\boxed{x=-2}
$$

### Recognition shortcut

Whenever you see:

> "Given that vectors are perpendicular, find $x$"

write immediately:

$$
\boxed{a_1b_1+a_2b_2+a_3b_3=0}
$$

Then solve for $x$.

---

# Medium Question 5

Find $x$ if

$$
\vec a=(x,3,-2)
$$

and

$$
\vec b=(2,-4,5)
$$

are perpendicular.

### Stop here.

**You solve this one.**

---

# 8. Dot product and angle between vectors

Another very important formula:

$$
\boxed{
\vec a\cdot\vec b
=
|\vec a||\vec b|\cos\theta
}
$$

Therefore:

$$
\boxed{
\cos\theta=
\frac{\vec a\cdot\vec b}
{|\vec a||\vec b|}
}
$$

### Recognition trigger

If the question says:

- angle between two vectors
- angle made by vectors
- find $\theta$
- acute angle between vectors

think:

$$
\boxed{\cos\theta=\frac{a\cdot b}{|a||b|}}
$$

---

## Example

$$
\vec a=(1,0)
$$

$$
\vec b=(0,1)
$$

Dot product:

$$
\vec a\cdot\vec b=0
$$

Therefore:

$$
\cos\theta=0
$$

so

$$
\boxed{\theta=90^\circ}
$$

This is just another way of recognizing perpendicularity.

---

# 9. Unit Vector

A **unit vector** has magnitude 1.

Given vector:

$$
\vec v
$$

the unit vector in its direction is:

$$
\boxed{
\hat v=\frac{\vec v}{|\vec v|}
}
$$

### Recognition trigger

If you see:

> unit vector in the direction of...

immediately:

$$
\boxed{\frac{\vec v}{|\vec v|}}
$$

---

## Example

$$
\vec v=(3,4)
$$

Magnitude:

$$
|\vec v|=5
$$

Therefore unit vector:

$$
\boxed{
\hat v=\left(\frac35,\frac45\right)
}
$$

---

# 10. Direction vector

Suppose a line goes from

$$
A=(1,2,3)
$$

to

$$
B=(4,6,8)
$$

Then the direction vector is:

$$
\overrightarrow{AB}=B-A
$$

$$
=(4-1,6-2,8-3)
$$

$$
\boxed{(3,4,5)}
$$

### Recognition trigger

"Direction from $A$ to $B$" →

$$
\boxed{B-A}
$$

Not $A-B$.

---

# 11. Rotation - important PYQ pattern

Your January 2026 paper contains a vector rotation question asking for the length after an anticlockwise rotation. `Maths2 Jan 26 FN.pdf`

The key idea:

> **Rotation does NOT change vector length.**

If

$$
\vec v\rightarrow \vec v'
$$

after rotation, then:

$$
\boxed{|\vec v'|=|\vec v|}
$$

So if a question says:

> A vector is rotated by $30^\circ$, find the length of the resulting vector.

**Do NOT perform the rotation unless specifically asked for its components.**

Just preserve the magnitude.

### Recognition trigger

**Rotation + asks length/magnitude → magnitude unchanged.**

This can save a lot of time.

---

# Your first practice set

Don't solve everything at once. We'll build your pattern recognition gradually.

### Level 1 - Formula recognition

**Q1.**

$$
\vec v=(6,8)
$$

Find $|\vec v|$.

---

**Q2.**

$$
\vec a=(2,-3,4),\quad
\vec b=(5,1,-2)
$$

Find:

$$
\vec a+\vec b
$$

---

**Q3.**

Find:

$$
3(2,-4,1)
$$

---

### Level 2 - Concept recognition

**Q4.**

$$
\vec a=(x,2,1)
$$

$$
\vec b=(3,-2,4)
$$

If $\vec a$ and $\vec b$ are perpendicular, find $x$.

**First identify the concept:** ________

**Formula:** ________

**Answer:** ________

---

### Q5 - Unit vector

Find the unit vector in the direction of

$$
\vec v=(3,4)
$$

---

### Q6 - Angle

Find the angle between

$$
\vec a=(1,0)
$$

and

$$
\vec b=(0,1)
$$

---

### Q7 - Direction vector

Find the vector pointing from

$$
A=(2,3,1)
$$

to

$$
B=(5,7,4)
$$

---

### Q8 - PYQ-style recognition

A vector has magnitude $7$. It is rotated anticlockwise by $45^\circ$.

What is the magnitude of the resulting vector?

---

## How I want you to answer

Don't just give me the final answers. For the important questions, train your brain to **identify the method**.

Use:

```text
Q1 = 
Q2 = 
Q3 = 

Q4:
Concept =
Formula =
Answer =

Q5 =
Q6 =
Q7 =
Q8 =
```

I'll check **each one**, point out exactly where your thinking is correct/wrong, and then we'll move to the next vector concept.

After vectors, we'll attack **Matrices → Matrix multiplication → Linear equations → Determinants → Row/column operations**, with increasing difficulty and PYQ-style questions. Your syllabus explicitly separates these topics, so we'll keep the same structure rather than mixing concepts prematurely. `Pasted text.txt`

## Prompt:
09/09/2026, 23:38:52

Easy Question 1  = 5
Easy Question 2  = (3,1,9)
Easy Question 3  = (-6,8,-10)
Easy Question 4  = (3,5,-5)
Medium Question 5  = 2/2 = 1 and 2-2 = 0 if the are perpendicular then what will be answer?
Level 1 — Formula recognition  
Q.1 = 10
Q.2 = (7,-2,2)
Q.3 = (6,-12,3)
Level 2 — Concept recognition  
Q.4 Perpendicular Vectors -> a.b=0 -> x=-3
Q.5 = (0.6,0.8)
Q.6 = Root2 if wrong Explain about it
Q.7 = (3,4,3)
Q.8 = 7

## Response:
09/09/2026, 23:38:57 · gpt-5-6

Good work. You got **most of them correct**. Let's check them carefully and fix the concepts where needed.

### ✅ Easy Questions

| Q | Your answer | Correct? | Check |
|---|---:|:---:|---|
| 1 | 5 | ✅ | $\sqrt{3^2+4^2}=5$ |
| 2 | $(3,1,9)$ | ✅ | $(2+1,-3+4,4+5)=(3,1,9)$ |
| 3 | $(-6,8,-10)$ | ✅ | $3(2,-4,1)=(6,-12,3)$ - **Wait: your answer here is incorrect.** |
| 4 | $(3,5,-5)$ | ❌ | This one is a **scalar value $x$** question, not a vector answer. |

Let's correct Q3 and Q4 properly.

### Q3 - Scalar multiplication

Given:

$$
3(2,-4,1)
$$

Multiply **3 with every component**:

$$
(3\times2,\;3\times(-4),\;3\times1)
$$

$$
\boxed{(6,-12,3)}
$$

So your later answer **$(6,-12,3)$** is correct.

**Recognition trigger:**  
> "3 times vector", "scalar multiplication", "multiply vector by k"

→ Multiply **every component**.

---

### Q4 - Perpendicular vectors

Given:

$$
a=(x,2,1),\qquad b=(3,-2,4)
$$

Perpendicular means:

$$
a\cdot b=0
$$

Therefore:

$$
3x+(2)(-2)+(1)(4)=0
$$

$$
3x-4+4=0
$$

$$
3x=0
$$

$$
\boxed{x=0}
$$

So your **$x=-3$** is incorrect.

### 🔥 Important recognition rule

Whenever you see:

- perpendicular vectors
- orthogonal vectors
- angle $90^\circ$

Immediately think:

$$
\boxed{a\cdot b=0}
$$

Then calculate.

---

## Your Q5 - Unit vector

You wrote:

> $2/2=1$ and $2-2=0$ if they are perpendicular then what will be answer?

For:

$$
v=(3,4)
$$

First calculate magnitude:

$$
|v|=\sqrt{3^2+4^2}=5
$$

Then unit vector:

$$
\hat v=\frac{v}{|v|}
$$

So:

$$
\hat v=\frac{(3,4)}5
$$

$$
\boxed{(0.6,0.8)}
$$

Your final answer is **correct**.

The $2/2$ and $2-2$ calculation isn't relevant here. **Unit vector is not about perpendicularity.**

### Recognition trigger

If question says:

> "Find unit vector in the direction of..."

Immediately:

$$
\boxed{\hat v=\frac{v}{|v|}}
$$

---

# Q6 - Angle between vectors

You asked whether the answer is $\sqrt2$.

Given:

$$
a=(1,0),\qquad b=(0,1)
$$

These are perpendicular.

Therefore:

$$
\theta=90^\circ
$$

or in radians:

$$
\boxed{\theta=\frac{\pi}{2}}
$$

So **$\sqrt2$ is not correct**.

Let's understand *why*.

The formula is:

$$
\cos\theta=\frac{a\cdot b}{|a||b|}
$$

Calculate dot product:

$$
a\cdot b=(1)(0)+(0)(1)=0
$$

Therefore:

$$
\cos\theta=0
$$

We know:

$$
\cos90^\circ=0
$$

Hence:

$$
\boxed{\theta=90^\circ}
$$

### Why might $\sqrt2$ come to mind?

You may be thinking about the magnitude of a vector such as:

$$
(1,1)
$$

because:

$$
|(1,1)|=\sqrt{1^2+1^2}=\sqrt2
$$

That's **magnitude**, not angle.

### Very important distinction

| Question wording | Think |
|---|---|
| "length/magnitude/norm" | $\sqrt{x^2+y^2}$ |
| "unit vector" | $v/|v|$ |
| "perpendicular/orthogonal" | $a\cdot b=0$ |
| "angle between vectors" | $\cos\theta=\frac{a\cdot b}{|a||b|}$ |

This distinction is exactly what you want to develop for fast exam solving.

---

# Q7 - Direction vector

Given:

$$
A=(2,3,1),\quad B=(5,7,4)
$$

Direction from **A to B**:

$$
\overrightarrow{AB}=B-A
$$

$$
=(5-2,7-3,4-1)
$$

$$
\boxed{(3,4,3)}
$$

✅ **Correct.**

---

# Q8 - Rotation

Given vector magnitude = 7.

It is rotated by $45^\circ$.

Rotation changes the **direction**, but not the **length**.

Therefore:

$$
\boxed{|v'|=7}
$$

✅ Correct.

This pattern actually appeared in your January 2026 paper: a vector is rotated anticlockwise and the question asks for the resulting vector's length; the answer is 5. `Maths2 Jan 26 FN.pdf`

---

# 📊 Your score

From the intended Level 1/2 set:

- Q1 ✅
- Q2 ✅
- Q3 ❌ initially, but you later gave the correct answer
- Q4 ❌
- Q5 ✅
- Q6 ❌
- Q7 ✅
- Q8 ✅

So the important issue isn't calculation ability. **Your main weakness right now is distinguishing which concept the question is asking for.**

That's actually good news, because that's exactly what we're training.

## 🧠 Your current "question → concept" cheat sheet

Memorize this:

$$
\boxed{
\begin{array}{ll}
\text{Magnitude/length} &\rightarrow \sqrt{\sum x_i^2}\\
\text{Addition} &\rightarrow \text{component-wise addition}\\
\text{Scalar multiplication} &\rightarrow \text{multiply every component}\\
\text{Perpendicular} &\rightarrow a\cdot b=0\\
\text{Angle} &\rightarrow \cos\theta=\frac{a\cdot b}{|a||b|}\\
\text{Unit vector} &\rightarrow \frac{v}{|v|}\\
\text{A to B} &\rightarrow B-A\\
\text{Rotation} &\rightarrow \text{magnitude unchanged}
\end{array}}
$$

### One more important correction

You originally wrote for Q4:

> "Perpendicular Vectors → a.b=0 → x=-3"

You **identified the concept correctly** but made the arithmetic/algebra mistake.

That means your recognition is improving. Now we need to make the **execution** equally reliable.

Next, we'll move to **Vector Level 2: projection, component of one vector along another, cross product, area, and more difficult PYQ-style questions**-but still using the same **"see wording → instantly identify method"** approach.

## Prompt:
09/09/2026, 23:43:00

okay move to level 2

## Response:
09/09/2026, 23:43:02 · gpt-5-6

Absolutely. **Level 2 = deeper vector concepts**, but we'll keep the same exam strategy:

> **See the wording → identify the concept → choose formula → solve.**

The Level 2 topics I want you to master are:

1. **Projection of one vector on another**
2. **Scalar component**
3. **Vector projection**
4. **Cross product**
5. **Area using cross product**
6. **Parallel vectors**
7. **Angle using dot product**
8. Mixed/concept-recognition questions

---

# 🟦 LEVEL 2 — VECTOR

## 1. Projection — the most important new concept

Suppose:

$$
\vec a=(a_1,a_2)
$$

and

$$
\vec b=(b_1,b_2)
$$

If the question asks:

> "Find the component of **a along b**"

or

> "Find the projection of a on b"

you need to be careful because there are **two related answers**.

### A. Scalar projection

This gives a **number**:

$$
\boxed{\operatorname{comp}_{b}(a)=\frac{a\cdot b}{|b|}}
$$

Think:

> **"How much of a lies in the direction of b?"**

---

### B. Vector projection

This gives a **vector**:

$$
\boxed{\operatorname{proj}_{b}(a)=
\frac{a\cdot b}{|b|^2}b}
$$

### 🚨 Recognition trick

| Wording | Formula | Answer |
|---|---|---|
| Component of $a$ along $b$ | $\frac{a\cdot b}{|b|}$ | Number |
| Scalar projection | $\frac{a\cdot b}{|b|}$ | Number |
| Vector projection | $\frac{a\cdot b}{|b|^2}b$ | Vector |
| Projection of $a$ onto $b$ | Usually vector projection | Vector |

---

# Example

Let

$$
a=(3,4),\qquad b=(1,0)
$$

First:

$$
a\cdot b=(3)(1)+(4)(0)=3
$$

and

$$
|b|=1
$$

### Scalar component:

$$
\frac{3}{1}=\boxed{3}
$$

### Vector projection:

$$
\frac{3}{1^2}(1,0)
$$

$$
=\boxed{(3,0)}
$$

Notice the difference:

**Scalar projection → 3**

**Vector projection → (3,0)**

---

# 2. Cross Product

Now we introduce another major concept.

For two 3D vectors:

$$
a=(a_1,a_2,a_3)
$$

$$
b=(b_1,b_2,b_3)
$$

their cross product is:

$$
\boxed{a\times b}
$$

and the result is a **vector**.

### Recognition trigger

If you see:

- cross product
- vector product
- $a\times b$
- area of parallelogram
- area of triangle
- vector perpendicular to two vectors

→ Think **CROSS PRODUCT**.

---

## Formula

$$
a\times b=
\begin{vmatrix}
i&j&k\\
a_1&a_2&a_3\\
b_1&b_2&b_3
\end{vmatrix}
$$

For now, use:

$$
\boxed{
a\times b=
(a_2b_3-a_3b_2,\;
a_3b_1-a_1b_3,\;
a_1b_2-a_2b_1)
}
$$

---

# 3. Very important relationship

### Dot product

$$
a\cdot b
$$

gives:

$$
\boxed{\text{SCALAR}}
$$

### Cross product

$$
a\times b
$$

gives:

$$
\boxed{\text{VECTOR}}
$$

Remember:

> **DOT → number**  
> **CROSS → vector**

---

# 4. Cross product and perpendicularity

There is a beautiful property:

$$
a\times b
$$

is perpendicular to **both** $a$ and $b$.

So if a question says:

> "Find a vector perpendicular to both $a$ and $b$"

immediately think:

$$
\boxed{a\times b}
$$

---

# 5. Area using cross product

If two vectors form a parallelogram:

$$
\boxed{\text{Area}=|a\times b|}
$$

If they form a triangle:

$$
\boxed{\text{Area}=\frac12|a\times b|}
$$

### Recognition

> "Area of parallelogram formed by vectors"

→ $ |a\times b| $

> "Area of triangle formed by vectors"

→ $ \frac12|a\times b| $

---

# 6. Parallel vectors

Suppose:

$$
a=(2,4)
$$

and

$$
b=(3,6)
$$

Notice:

$$
b=\frac32a
$$

Therefore they point in the same direction.

They are **parallel**.

For 3D vectors, another test is:

$$
\boxed{a\times b=0}
$$

So:

### Recognition trigger

> parallel vectors / collinear vectors

Think:

$$
\boxed{a\times b=0}
$$

---

# 🧠 Level 2 Formula Map

Memorize this before solving:

$$
\boxed{
\begin{array}{ll}
\text{Dot product} & a\cdot b\\[2mm]
\text{Perpendicular} & a\cdot b=0\\[2mm]
\text{Angle} & \cos\theta=\frac{a\cdot b}{|a||b|}\\[2mm]
\text{Scalar projection} & \frac{a\cdot b}{|b|}\\[2mm]
\text{Vector projection} & \frac{a\cdot b}{|b|^2}b\\[2mm]
\text{Cross product} & a\times b\\[2mm]
\text{Perpendicular vector} & a\times b\\[2mm]
\text{Parallelogram area} & |a\times b|\\[2mm]
\text{Triangle area} & \frac12|a\times b|\\[2mm]
\text{Parallel vectors} & a\times b=0
\end{array}}
$$

---

# 📝 LEVEL 2 PRACTICE

**Don't look for answers online.** Try to identify the concept first.

For each question, write:

**Concept → Formula → Answer**

---

### Q1 — Projection

Given:

$$
a=(3,4),\qquad b=(1,0)
$$

Find the **scalar component of $a$ along $b$**.

---

### Q2 — Projection

Given:

$$
a=(3,4),\qquad b=(1,0)
$$

Find the **vector projection of $a$ onto $b$**.

---

### Q3 — Cross product

Find:

$$
(1,2,3)\times(4,5,6)
$$

---

### Q4 — Perpendicular vector

Given:

$$
a=(1,2,0)
$$

$$
b=(2,1,3)
$$

Find **a vector perpendicular to both $a$ and $b$**.

Don't calculate random equations. Ask yourself first:

> "Which operation produces a vector perpendicular to both?"

---

### Q5 — Area

Given:

$$
a=(1,0,0)
$$

$$
b=(0,3,0)
$$

Find the **area of the parallelogram** formed by $a$ and $b$.

---

### Q6 — Area

Using the same vectors:

$$
a=(1,0,0),\qquad b=(0,3,0)
$$

Find the **area of the triangle** formed by them.

---

### Q7 — Parallel or not?

Determine whether

$$
a=(2,4,6)
$$

and

$$
b=(1,2,3)
$$

are parallel.

**Don't just say yes/no. Give the concept/test you used.**

---

### Q8 — Mixed recognition 🔥

Given:

$$
a=(1,2,2)
$$

$$
b=(2,1,-2)
$$

Find the angle between them.

**First tell me what concept you recognize from the wording.**

---

### Q9 — Harder

Find $x$ such that

$$
a=(x,2,1)
$$

and

$$
b=(2,-1,3)
$$

are **perpendicular**.

---

### Q10 — Exam-style 🔥

Given:

$$
a=(1,2,3)
$$

$$
b=(2,1,0)
$$

Find the **area of the triangle** formed by these two vectors.

---

## 🎯 One rule for this round

Before doing **any calculation**, write something like:

> Q10 → Triangle area → Cross product → $\frac12|a\times b|$

That is the exact skill we're building: **recognize first, calculate second.**

Send me your **Q1–Q10 answers**, even if you're unsure. I'll mark each one and specifically identify whether the mistake was **concept selection, formula selection, calculation, or arithmetic**.

## Prompt:
10/09/2026, 00:15:02

Q.1 = 3 a.b/|b|
Q.2 = (3,0) a.b/|b|^2 b
Q.3 = (-3,-6,-3)
Q.4 = (6,-,3,3)
Q.5 = 0
Q.6 = 3
Q.7 = 1.5
Q.10 = 3.67 
Move to next Level

## Response:
10/09/2026, 00:15:05 · gpt-5-6

Good. Since you want to **move to the next level**, I’ll keep the corrections brief and focus on the new concepts.

One important note: **Q3, Q4, Q5, Q7, and Q10 need correction**, so before moving on, remember these traps:

- **Q3:** $(1,2,3)\times(4,5,6)=(-3,6,-3)$, not $(-3,-6,-3)$.
- **Q4:** $a\times b=(6,-3,-3)$.
- **Q5:** $|a\times b|=3$, not 0.
- **Q7:** $a=2b$, so the vectors are parallel. $1.5$ is not the required conclusion.
- **Q10:** Triangle area is $\frac12|(1,2,3)\times(2,1,0)|=\frac{\sqrt{30}}2\approx2.74$, not 3.67.

The bigger issue is **cross-product arithmetic/signs**, so we'll revisit that later.

---

# 🟪 LEVEL 3 - SYSTEM OF LINEAR EQUATIONS + MATRICES

Now we're entering the **high-value part of Chapter 1**.

Your syllabus moves from matrices → systems of linear equations → determinants. `Pasted text.txt`

The goal here is again:

> **Read the question → recognize the structure → immediately know the method.**

---

# 1. What is a Matrix?

A matrix is simply an arrangement of numbers:

$$
A=
\begin{bmatrix}
1&2\\
3&4
\end{bmatrix}
$$

This is a **$2\times2$ matrix**.

### Recognition

If the question says:

- order of matrix
- dimension of matrix
- $m\times n$
- rows and columns

→ You're dealing with the **structure of a matrix**.

For example:

$$
A=
\begin{bmatrix}
1&2&3\\
4&5&6
\end{bmatrix}
$$

has:

$$
\boxed{2\text{ rows},3\text{ columns}}
$$

Therefore:

$$
\boxed{2\times3}
$$

---

# 2. Matrix Addition

Given:

$$
A=
\begin{bmatrix}
1&2\\
3&4
\end{bmatrix}
$$

and

$$
B=
\begin{bmatrix}
5&6\\
7&8
\end{bmatrix}
$$

Then:

$$
A+B=
\begin{bmatrix}
1+5&2+6\\
3+7&4+8
\end{bmatrix}
$$

$$
=
\boxed{
\begin{bmatrix}
6&8\\
10&12
\end{bmatrix}}
$$

### 🚨 Recognition

> "Add/subtract two matrices"

→ **Corresponding elements.**

But there's a condition:

$$
\boxed{\text{Matrices must have the same dimensions}}
$$

---

# 3. Scalar Multiplication

If:

$$
A=
\begin{bmatrix}
1&2\\
3&4
\end{bmatrix}
$$

then:

$$
3A=
\begin{bmatrix}
3&6\\
9&12
\end{bmatrix}
$$

Exactly like vector scalar multiplication.

### Recognition:

> "Find $kA$"

→ Multiply **every element by $k$**.

---

# 4. Matrix Multiplication 🔥

This is where students commonly make mistakes.

Suppose:

$$
A=
\begin{bmatrix}
1&2\\
3&4
\end{bmatrix}
$$

and

$$
B=
\begin{bmatrix}
5&6\\
7&8
\end{bmatrix}
$$

To calculate:

$$
AB
$$

you take:

> **row × column**

First element:

$$
(1)(5)+(2)(7)
$$

$$
=5+14=19
$$

Second:

$$
(1)(6)+(2)(8)=22
$$

Third:

$$
(3)(5)+(4)(7)=43
$$

Fourth:

$$
(3)(6)+(4)(8)=50
$$

Therefore:

$$
AB=
\boxed{
\begin{bmatrix}
19&22\\
43&50
\end{bmatrix}}
$$

---

# 🚨 Matrix multiplication recognition

Before multiplying, check:

$$
A_{m\times n}B_{p\times q}
$$

Multiplication is possible only when:

$$
\boxed{n=p}
$$

The **inside dimensions must match**.

Example:

$$
(2\times3)(3\times4)
$$

is possible.

Answer dimensions:

$$
\boxed{2\times4}
$$

Think:

> **Inside same → outside survives**

$$
(2\times\boxed3)(\boxed3\times4)
\rightarrow 2\times4
$$

---

# 5. Matrix Multiplication Is NOT Commutative

This is extremely important.

For normal numbers:

$$
2\times3=3\times2
$$

But matrices generally have:

$$
\boxed{AB\neq BA}
$$

You may even have:

$$
AB\text{ exists}
$$

while:

$$
BA\text{ doesn't exist}.
$$

### Recognition

If a question asks:

> "Is matrix multiplication commutative?"

→ **Generally NO.**

---

# 6. Identity Matrix

The identity matrix is:

$$
I=
\begin{bmatrix}
1&0\\
0&1
\end{bmatrix}
$$

It behaves like number 1:

$$
\boxed{AI=IA=A}
$$

### Recognition

If you see:

- identity matrix
- $I$
- $AI$
- $IA$

→ Think:

$$
\boxed{AI=A}
$$

---

# 7. Matrix Representation of Linear Equations

This is one of the most useful connections.

Consider:

$$
2x+y=5
$$

$$
x+3y=6
$$

We can write:

$$
\begin{bmatrix}
2&1\\
1&3
\end{bmatrix}
\begin{bmatrix}
x\\
y
\end{bmatrix}
=
\begin{bmatrix}
5\\
6
\end{bmatrix}
$$

or simply:

$$
\boxed{AX=B}
$$

where:

$$
A=
\begin{bmatrix}
2&1\\
1&3
\end{bmatrix}
$$

$$
X=
\begin{bmatrix}
x\\y
\end{bmatrix}
$$

$$
B=
\begin{bmatrix}
5\\6
\end{bmatrix}
$$

---

# 8. Augmented Matrix

The same system:

$$
2x+y=5
$$

$$
x+3y=6
$$

can be represented as:

$$
\boxed{
\left[
\begin{array}{cc|c}
2&1&5\\
1&3&6
\end{array}
\right]}
$$

The vertical line separates:

**coefficients | constants**

This becomes extremely important when we start **row reduction**.

---

# 9. Elementary Row Operations 🔥

There are three legal elementary row operations:

### Type 1 - Swap rows

$$
R_1\leftrightarrow R_2
$$

### Type 2 - Multiply a row by non-zero constant

$$
R_1\rightarrow 3R_1
$$

### Type 3 - Add a multiple of one row to another

$$
R_2\rightarrow R_2-2R_1
$$

These operations are used to simplify systems.

---

# 10. Gaussian Elimination

Suppose:

$$
x+y=5
$$

$$
2x+y=7
$$

Augmented matrix:

$$
\left[
\begin{array}{cc|c}
1&1&5\\
2&1&7
\end{array}
\right]
$$

Perform:

$$
R_2\rightarrow R_2-2R_1
$$

Then:

$$
\left[
\begin{array}{cc|c}
1&1&5\\
0&-1&-3
\end{array}
\right]
$$

So:

$$
-y=-3
$$

$$
y=3
$$

Then:

$$
x+3=5
$$

$$
x=2
$$

Therefore:

$$
\boxed{x=2,\ y=3}
$$

---

# 🧠 LEVEL 3 Recognition Map

This is what I want you to memorize:

| Question wording | Immediate thought |
|---|---|
| Order/dimension | Rows × columns |
| Add matrices | Same dimensions + corresponding elements |
| Scalar multiplication | Multiply every element |
| $AB$ | Row × column |
| Can $AB$ be calculated? | Inside dimensions must match |
| Dimension of $AB$ | Outside dimensions |
| Is $AB=BA$? | Generally NO |
| Identity matrix | $AI=IA=A$ |
| Linear equations → matrix | $AX=B$ |
| Solve system | Gaussian elimination / row reduction |
| Simplify equations | Elementary row operations |
| Augmented matrix | Coefficients $|$ constants |

---

# 📝 LEVEL 3 PRACTICE

Now don't rush. For every question, identify the concept first.

### Q1 - Matrix order

$$
A=
\begin{bmatrix}
1&2&3\\
4&5&6\\
7&8&9
\end{bmatrix}
$$

What is the order of $A$?

---

### Q2 - Addition

$$
A=
\begin{bmatrix}
1&2\\
3&4
\end{bmatrix},
\quad
B=
\begin{bmatrix}
5&6\\
7&8
\end{bmatrix}
$$

Find $A+B$.

---

### Q3 - Scalar multiplication

Find:

$$
-2
\begin{bmatrix}
1&-3\\
2&4
\end{bmatrix}
$$

---

### Q4 - Multiplication

Calculate:

$$
\begin{bmatrix}
1&2\\
3&4
\end{bmatrix}
\begin{bmatrix}
2&0\\
1&3
\end{bmatrix}
$$

---

### Q5 - Dimension recognition 🔥

Can this multiplication be performed?

$$
(2\times3)(4\times2)
$$

Answer **YES/NO + reason**.

---

### Q6 - Result dimension

If:

$$
A=(3\times2)
$$

and

$$
B=(2\times5)
$$

what will be the dimension of $AB$?

---

### Q7 - Conceptual

True or False:

$$
AB=BA
$$

for every pair of matrices $A,B$.

---

### Q8 - Matrix representation

Convert these equations into matrix form:

$$
2x+3y=7
$$

$$
4x-y=5
$$

Write it as:

$$
AX=B
$$

---

### Q9 - Row operation

Given:

$$
\begin{bmatrix}
1&2\\
3&7
\end{bmatrix}
$$

Perform:

$$
R_2\rightarrow R_2-3R_1
$$

What matrix do you get?

---

### Q10 - 🔥 Exam-style

Solve:

$$
x+y=7
$$

$$
2x-y=2
$$

Use **elimination**, not substitution.

And write your working using the augmented matrix.

---

**For Q1-Q10, use this format:**

> Q1 → Concept → Answer  
> Q2 → Concept → Answer  
> ...

Don't worry about being slow. At Level 3 we're training the ability to **recognize matrix questions before calculating them**.

## Prompt:
10/09/2026, 00:30:51

LEVEL 3 PRACTICE   
Q.1 = 3X3
Q.2 = 
[6 8 
10 12]
Q.3 
[-2 6
-4 -8]
Q.4 
[4 6
10 12]
Explain me about dimension 
Q.7 AB =! BA Because BA does not exsit
Q.8 
[2 3 
4 -1] | 7 5 
Q.9 REF = [1 2 \n 1 1] How R2​→R2​−3R1​  and R1/3
Q.10 [1 1 \n 2 -1] [7 2]

## Response:
10/09/2026, 00:30:52 · gpt-5-6

Good. Your matrix calculations are mostly on the right track. The main thing you asked for—**matrix dimensions**—is extremely important because it tells you whether multiplication is even possible and what size the answer will be.

## First: Check your answers

- **Q1:** $3\times3$ ✅
- **Q2:** $\begin{bmatrix}6&8\\10&12\end{bmatrix}$ ✅
- **Q3:** $\begin{bmatrix}-2&6\\-4&-8\end{bmatrix}$ ✅
- **Q4:** $\begin{bmatrix}4&6\\10&12\end{bmatrix}$ ✅
- **Q7:** Your idea is correct, but the reason needs a small correction. $AB$ and $BA$ are **not generally equal**. In that particular question, both products actually exist because both matrices are $2\times2$; we simply have $AB\neq BA$.
- **Q8:** Your matrix form is correct:
  $$
  \begin{bmatrix}2&3\\4&-1\end{bmatrix}
  \begin{bmatrix}x\\y\end{bmatrix}
  =
  \begin{bmatrix}7\\5\end{bmatrix}
  $$
- **Q9:** ❌ Your row operation result is incorrect.
- **Q10:** You wrote the augmented matrix, but you haven't performed the elimination yet.

---

# 🔥 Matrix Dimensions — Understand This Properly

Suppose:

$$
A=
\begin{bmatrix}
1&2&3\\
4&5&6
\end{bmatrix}
$$

Count:

- Rows = **2**
- Columns = **3**

Therefore:

$$
\boxed{A\text{ is }2\times3}
$$

Always remember:

> **ROWS × COLUMNS**

Not columns × rows.

### Example

$$
\begin{bmatrix}
1&2&3&4\\
5&6&7&8\\
9&10&11&12
\end{bmatrix}
$$

There are 3 rows and 4 columns:

$$
\boxed{3\times4}
$$

---

# 🔥 Why dimensions matter for multiplication

Suppose:

$$
A=(2\times3)
$$

and

$$
B=(3\times4)
$$

Write them like this:

$$
\boxed{(2\times\color{red}{3})(\color{red}{3}\times4)}
$$

The **inside numbers must match**:

$$
3=3
$$

Therefore multiplication is possible.

The outside numbers give the answer:

$$
\boxed{AB=(2\times4)}
$$

### The golden rule

> **Inside numbers must be equal. Outside numbers become the answer.**

---

## Example 1

$$
(2\times3)(3\times5)
$$

Inside:

$$
3=3
$$

✅ Possible.

Answer:

$$
\boxed{2\times5}
$$

---

## Example 2

$$
(3\times4)(4\times2)
$$

Inside:

$$
4=4
$$

✅ Possible.

Answer:

$$
\boxed{3\times2}
$$

---

## Example 3

$$
(2\times3)(4\times2)
$$

Inside:

$$
3\neq4
$$

❌ **Cannot multiply.**

This was **Q5**.

---

# 🧠 Think of dimensions like a connection

Imagine:

$$
A_{2\times3}B_{3\times4}
$$

The first matrix has **3 columns**.

The second matrix has **3 rows**.

Those two numbers need to "connect":

$$
(2\times\boxed3)(\boxed3\times4)
$$

Then:

$$
\boxed{2\times4}
$$

---

# Why does this happen?

Take:

$$
A=
\begin{bmatrix}
1&2&3\\
4&5&6
\end{bmatrix}
$$

This is $2\times3$.

And:

$$
B=
\begin{bmatrix}
1&2\\
3&4\\
5&6
\end{bmatrix}
$$

This is $3\times2$.

When multiplying $AB$, each **row of A** multiplies each **column of B**.

For example:

$$
[1,2,3]
\begin{bmatrix}
1\\3\\5
\end{bmatrix}
$$

has matching lengths:

$$
3\text{ elements}\times3\text{ elements}
$$

So it works.

The resulting matrix has:

- A's number of rows = 2
- B's number of columns = 2

Therefore:

$$
AB=(2\times2)
$$

---

# 🚨 Very important: AB vs BA

Suppose:

$$
A=(2\times3)
$$

$$
B=(3\times4)
$$

Then:

### $AB$

$$
(2\times3)(3\times4)
$$

✅ possible

$$
AB=(2\times4)
$$

### $BA$

$$
(3\times4)(2\times3)
$$

Inside:

$$
4\neq2
$$

❌ impossible.

So here:

$$
\boxed{AB\text{ exists but }BA\text{ does not}}
$$

But if both matrices are $2\times2$, **both AB and BA exist**, and they are generally different.

---

# Q9 — Let's Fix Your Row Operation

You had:

$$
\begin{bmatrix}
1&2\\
3&7
\end{bmatrix}
$$

Operation:

$$
R_2\rightarrow R_2-3R_1
$$

First calculate:

$$
3R_1=3[1,2]=[3,6]
$$

Then:

$$
R_2=[3,7]-[3,6]
$$

$$
R_2=[0,1]
$$

Therefore:

$$
\boxed{
\begin{bmatrix}
1&2\\
0&1
\end{bmatrix}}
$$

### Your mistake

You wrote:

> REF = $[1\ 2;\ 1\ 1]$

The operation only changes **$R_2$**.

Unless the question explicitly says $R_1\rightarrow R_1/3$, you should **not change $R_1$**.

---

# Q10 — Let's Start Your Elimination

You correctly formed:

$$
\left[
\begin{array}{cc|c}
1&1&7\\
2&-1&2
\end{array}
\right]
$$

We want to eliminate the 2 below the first pivot.

Use:

$$
R_2\rightarrow R_2-2R_1
$$

Calculate:

$$
R_2=[2,-1|2]-2[1,1|7]
$$

$$
=[2,-1|2]-[2,2|14]
$$

$$
=[0,-3|-12]
$$

So:

$$
\left[
\begin{array}{cc|c}
1&1&7\\
0&-3&-12
\end{array}
\right]
$$

Thus:

$$
-3y=-12
$$

$$
y=4
$$

Then:

$$
x+y=7
$$

$$
x+4=7
$$

$$
x=3
$$

Therefore:

$$
\boxed{x=3,\quad y=4}
$$

---

# 🎯 Dimension Recognition Drill

Before we go to Level 4, I want you to become **automatic** with dimensions.

Answer these without doing actual multiplication.

### Q1

$$
(2\times3)(3\times5)
$$

Can multiply?  
What is the answer dimension?

### Q2

$$
(4\times2)(3\times4)
$$

Can multiply?

### Q3

$$
(3\times1)(1\times6)
$$

Can multiply? What dimension?

### Q4

$$
(5\times2)(2\times1)
$$

Can multiply? What dimension?

### Q5 🔥

$$
A=(2\times3),\quad B=(3\times2)
$$

What are the dimensions of:

$$
AB
$$

and

$$
BA
$$

**Don't calculate the actual matrices.**

After this, we'll move into **Level 4: determinants + inverse matrices + solving systems using determinants**, which is one of the most important parts for your exam.

## Prompt:
10/09/2026, 00:35:34

Q.1 3 = 3 It can multiple 
Q.2 2=! 3 it can't multiple
Q.3 1=1 yes = (3x6) = 18
Q.4 Yes = 5X1 = 5
Q.5 Yes = 2x2 = 4

## Response:
10/09/2026, 00:35:37 · gpt-5-6

Excellent. Your **dimension recognition is getting much better**. Let's check each one carefully.

## ✅ Dimension Drill Results

### Q1

$$
(2\times3)(3\times5)
$$

You said:

> $3=3$, can multiply.

✅ Correct.

Result dimension:

$$
\boxed{2\times5}
$$

You identified the matching **inside dimensions**, but remember the answer is not just "can multiply."

**Rule:**

$$
(2\times\boxed3)(\boxed3\times5)
\rightarrow\boxed{2\times5}
$$

---

### Q2

$$
(4\times2)(3\times4)
$$

You said:

> $2\neq3$, can't multiply.

✅ **100% correct.**

---

### Q3

$$
(3\times1)(1\times6)
$$

You said:

> $1=1$, yes → $3\times6=18$

Almost.

✅ Multiplication is possible.

❌ But **$3\times6$ is the dimension**, not 18.

The result is a matrix having:

$$
\boxed{3\times6}
$$

entries.

It contains:

$$
3\times6=18
$$

individual elements.

### Very important distinction:

$$
\boxed{\text{Dimension}=3\times6}
$$

$$
\boxed{\text{Number of elements}=18}
$$

For an exam, if asked **"dimension/order"**, answer:

$$
\boxed{3\times6}
$$

---

### Q4

$$
(5\times2)(2\times1)
$$

You said:

> Yes = $5\times1=5$

Again, almost perfect.

✅ Multiplication possible.

The result dimension is:

$$
\boxed{5\times1}
$$

It contains 5 elements.

So:

- **Dimension:** $5\times1$
- **Number of elements:** 5

---

# Q5 🔥

$$
A=(2\times3)
$$

$$
B=(3\times2)
$$

You said:

> Yes = $2\times2=4$

For $AB$:

$$
(2\times3)(3\times2)
$$

Inside matches:

$$
3=3
$$

Therefore:

$$
\boxed{AB=2\times2}
$$

✅ Correct.

But the question also asked about **BA**.

$$
BA=(3\times2)(2\times3)
$$

Inside:

$$
2=2
$$

So this also exists:

$$
\boxed{BA=3\times3}
$$

Therefore:

$$
\boxed{AB:2\times2}
$$

$$
\boxed{BA:3\times3}
$$

Both exist, but they have **different dimensions**, so they certainly cannot be equal.

---

# 🧠 You now need to memorize this

When you see:

$$
(m\times n)(p\times q)
$$

Immediately do this:

### Step 1 - Check inside

$$
\boxed{n=p?}
$$

If **NO** → multiplication impossible.

If **YES** → continue.

### Step 2 - Take outside

$$
\boxed{m\times q}
$$

That's the dimension of the answer.

---

# ⚡ 5-second exam trick

For:

$$
(7\times4)(4\times9)
$$

Don't think about the numbers.

Just look:

$$
(7\times\boxed4)(\boxed4\times9)
$$

Inside matches → ✅

Outside:

$$
\boxed{7\times9}
$$

Done.

---

## Your current status

**Dimension recognition: 🟢 Good**

**Matrix addition: 🟢 Good**

**Scalar multiplication: 🟢 Good**

**Matrix multiplication calculation: 🟢 Good**

**Row operations: 🟡 Need more practice**

**Cross product: 🟡 Need more practice**

**Projection: 🟢 Basic concept understood**

So we're ready for the next major section.

# 🚀 LEVEL 4 - DETERMINANTS

This is particularly important because your January 2026 paper included determinant questions, including determinant under row operations and a $4\times4$ determinant-related question. `Maths2 Jan 26 FN.pdf` `Maths2 Jan 26 AN.pdf`

We'll learn:

1. $2\times2$ determinant
2. $3\times3$ determinant
3. Minors
4. Cofactors
5. Determinant properties
6. Row/column operations
7. Determinant and invertibility
8. Solving equations using determinants
9. **PYQ-style determinant questions**

And again, the target is:

> **See determinant question → recognize the shortcut → solve quickly.**

## Prompt:
10/09/2026, 00:36:29

LEVEL 4 — DETERMINANTS

## Response:
10/09/2026, 00:36:32 · gpt-5-6

# 🚀 LEVEL 4 - DETERMINANTS

Now we move into **Determinants**, one of the highest-value topics in Chapter 1.

Your syllabus specifically includes first-, second-, and third-order determinants, elementary row/column operations, and determinants in terms of minors. `Pasted text.txt`

Our goal remains:

> **See the question → recognize the determinant method → choose the fastest method → calculate accurately.**

---

# 1. What is a Determinant?

A determinant is a **single number** associated with a square matrix.

For example:

$$
A=
\begin{bmatrix}
a&b\\
c&d
\end{bmatrix}
$$

Its determinant is written:

$$
|A|
$$

or

$$
\det(A)
$$

and:

$$
\boxed{|A|=ad-bc}
$$

---

# 2. First Recognition Rule

Before calculating a determinant, ask:

> **Is the matrix square?**

A determinant exists only for a **square matrix**.

Examples:

$$
\begin{bmatrix}
1&2\\
3&4
\end{bmatrix}
$$

✅ $2\times2$ → determinant exists.

$$
\begin{bmatrix}
1&2&3\\
4&5&6
\end{bmatrix}
$$

❌ $2\times3$ → determinant does not exist.

### Exam trigger

If you see:

- determinant
- $\det(A)$
- $|A|$
- determinant of matrix

→ First check **square matrix**.

---

# 3. $1\times1$ Determinant

Very easy.

$$
A=[5]
$$

Then:

$$
\boxed{|A|=5}
$$

For:

$$
A=[-7]
$$

$$
\boxed{|A|=-7}
$$

---

# 4. $2\times2$ Determinant 🔥

This is extremely important.

Given:

$$
A=
\begin{bmatrix}
a&b\\
c&d
\end{bmatrix}
$$

Then:

$$
\boxed{|A|=ad-bc}
$$

### Think:

> **Main diagonal × main diagonal - other diagonal × other diagonal**

Visual:

$$
\begin{bmatrix}
\color{black}{a}&b\\
c&\color{black}{d}
\end{bmatrix}
$$

$$
ad-bc
$$

---

## Example

$$
A=
\begin{bmatrix}
2&3\\
4&5
\end{bmatrix}
$$

Then:

$$
|A|=(2)(5)-(3)(4)
$$

$$
=10-12
$$

$$
\boxed{-2}
$$

---

# 5. 🚨 Common Mistake

Don't do:

$$
ad+bc
$$

It is:

$$
\boxed{ad-bc}
$$

The **minus sign is mandatory**.

---

# 6. What does determinant = 0 mean?

This is conceptually very important.

If:

$$
\boxed{|A|=0}
$$

then the matrix is **singular**.

If:

$$
\boxed{|A|\neq0}
$$

then the matrix is **non-singular/invertible**.

### Recognition

If question says:

> "Is the matrix invertible?"

Think:

$$
\boxed{\det(A)\neq0}
$$

If determinant is zero:

$$
\boxed{\text{Not invertible}}
$$

---

# 7. Determinant and Linear Equations

Suppose:

$$
AX=B
$$

If:

$$
\det(A)\neq0
$$

then the system has a **unique solution**.

If:

$$
\det(A)=0
$$

then there is **no unique solution**.

It could have:

- no solution, or
- infinitely many solutions.

So don't automatically say "no solution."

### Recognition

> "unique solution?"

→ Check:

$$
\boxed{\det(A)\neq0}
$$

---

# 8. $3\times3$ Determinant

Now things get more interesting.

Consider:

$$
A=
\begin{bmatrix}
a&b&c\\
d&e&f\\
g&h&i
\end{bmatrix}
$$

One way is expansion along the first row:

$$
\boxed{
|A|=
a
\begin{vmatrix}
e&f\\
h&i
\end{vmatrix}
-b
\begin{vmatrix}
d&f\\
g&i
\end{vmatrix}
+c
\begin{vmatrix}
d&e\\
g&h
\end{vmatrix}}
$$

Notice the signs:

$$
\boxed{+\quad-\quad+}
$$

This is extremely important.

---

# 9. Minor

The **minor** of an element means:

> Delete that element's row and column, then take the determinant of what remains.

For:

$$
A=
\begin{bmatrix}
1&2&3\\
4&5&6\\
7&8&9
\end{bmatrix}
$$

Take the element:

$$
a_{11}=1
$$

Delete its:

- first row
- first column

Remaining:

$$
\begin{bmatrix}
5&6\\
8&9
\end{bmatrix}
$$

Therefore:

$$
M_{11}
=
\begin{vmatrix}
5&6\\
8&9
\end{vmatrix}
$$

$$
=(5)(9)-(6)(8)
$$

$$
=45-48
$$

$$
\boxed{M_{11}=-3}
$$

---

# 10. Cofactor

Cofactor is closely related to minor.

$$
\boxed{C_{ij}=(-1)^{i+j}M_{ij}}
$$

The sign pattern is:

$$
\boxed{
\begin{bmatrix}
+&-&+\\
-&+&-\\
+&-&+
\end{bmatrix}}
$$

Memorize this pattern.

For example:

$$
C_{12}=-M_{12}
$$

because:

$$
(-1)^{1+2}=(-1)^3=-1
$$

---

# 11. Why do we need minors and cofactors?

Because a $3\times3$ determinant can be expanded using them.

For example:

$$
|A|
=
a_{11}C_{11}
+a_{12}C_{12}
+a_{13}C_{13}
$$

or:

$$
\boxed{|A|=\sum a_{ij}C_{ij}}
$$

along a chosen row/column.

---

# 12. 🔥 Determinant Shortcut - Look for Zeros

This will save you time.

Suppose:

$$
A=
\begin{bmatrix}
2&0&0\\
3&4&5\\
1&6&7
\end{bmatrix}
$$

Expanding along the first row:

$$
|A|=
2
\begin{vmatrix}
4&5\\
6&7
\end{vmatrix}
$$

because the other two terms contain zero.

So:

$$
|A|=2[(4)(7)-(5)(6)]
$$

$$
=2(28-30)
$$

$$
\boxed{-4}
$$

### Recognition trigger:

> **Which row/column has the most zeros?**

Expand there.

This is one of the most useful determinant shortcuts.

---

# 13. Determinant and Row Operations 🔥

This is especially important because your January 2026 paper asks about determinant changes under row operations. `Maths2 Jan 26 AN.pdf`

There are three major rules.

### Rule 1 - Swap two rows

If:

$$
R_1\leftrightarrow R_2
$$

then determinant changes sign:

$$
\boxed{D\rightarrow-D}
$$

---

### Rule 2 - Multiply a row by $k$

If:

$$
R_1\rightarrow kR_1
$$

then determinant also gets multiplied by $k$:

$$
\boxed{D\rightarrow kD}
$$

---

### Rule 3 - Add multiple of one row to another

If:

$$
R_2\rightarrow R_2+kR_1
$$

then:

$$
\boxed{\text{determinant does NOT change}}
$$

This is extremely useful.

---

# 🧠 DETerminant Recognition Map

Memorize this:

| Question says... | Think... |
|---|---|
| $2\times2$ determinant | $ad-bc$ |
| $3\times3$ determinant | Cofactor/minor expansion |
| Many zeros | Expand along zero-heavy row/column |
| Minor $M_{ij}$ | Delete row $i$, column $j$ |
| Cofactor $C_{ij}$ | $(-1)^{i+j}M_{ij}$ |
| Swap rows | Sign changes |
| Multiply row by $k$ | Determinant × $k$ |
| Add multiple of another row | Determinant unchanged |
| $\det(A)=0$ | Singular |
| $\det(A)\neq0$ | Non-singular/invertible |
| Unique solution | $\det(A)\neq0$ |

---

# 📝 LEVEL 4 PRACTICE

Let's start easy and increase difficulty.

### Q1 - Basic

Find:

$$
\begin{vmatrix}
3&4\\
2&5
\end{vmatrix}
$$

---

### Q2 - Negative numbers

Find:

$$
\begin{vmatrix}
-2&3\\
4&-5
\end{vmatrix}
$$

---

### Q3 - Zero determinant

Find:

$$
\begin{vmatrix}
1&2\\
2&4
\end{vmatrix}
$$

Then tell me:

> Is the matrix singular or non-singular?

---

### Q4 - Find $x$

Find $x$ such that:

$$
\begin{vmatrix}
x&2\\
3&4
\end{vmatrix}=10
$$

---

### Q5 - Minor

Given:

$$
A=
\begin{bmatrix}
1&2&3\\
4&5&6\\
7&8&9
\end{bmatrix}
$$

Find:

$$
M_{11}
$$

---

### Q6 - Cofactor

For the same matrix, find:

$$
C_{12}
$$

Remember:

$$
C_{12}=(-1)^{1+2}M_{12}
$$

---

### Q7 - $3\times3$ determinant

Find:

$$
\begin{vmatrix}
1&2&0\\
3&4&0\\
5&6&1
\end{vmatrix}
$$

**Hint:** Don't blindly expand. Look for the row/column with zeros.

---

### Q8 - Row operation 🔥

A determinant has value:

$$
D=5
$$

If we interchange two rows, what is the new determinant?

---

### Q9 - Row operation 🔥

A determinant has value:

$$
D=7
$$

We perform:

$$
R_2\rightarrow R_2+5R_1
$$

What is the new determinant?

---

### Q10 - Hard 🔥

A determinant has value:

$$
D=4
$$

First perform:

$$
R_1\leftrightarrow R_2
$$

Then:

$$
R_3\rightarrow3R_3
$$

What is the final determinant?

---

### Q11 - Concept recognition

Without calculating anything:

$$
A=
\begin{bmatrix}
1&2\\
3&6
\end{bmatrix}
$$

Can $A$ have an inverse?

**Tell me the concept you recognize and why.**

---

### Q12 - PYQ-style 🔥

A $4\times4$ matrix is transformed into the identity matrix using elementary row operations. During the process, **one row interchange** and **one multiplication of a row by 2** were performed.

If the final matrix is $I$, and no other determinant-changing operations occurred, what can you say about the original determinant?

Don't just calculate-**track what happened to the determinant**.

---

Send your answers **Q1-Q12**. For every wrong answer, I'll tell you whether the problem was **concept recognition, formula, sign, or calculation**.

## Prompt:
10/09/2026, 00:51:52

skip these Determinant i have already practice this

## Response:
10/09/2026, 00:51:54 · gpt-5-6

Understood. We’ll **skip determinants** and move to the next important concepts in Chapter 1.

# LEVEL 5 — SYSTEM OF LINEAR EQUATIONS

This section is closely connected to matrices and is highly exam-relevant.

We will focus on:

1. Homogeneous and non-homogeneous systems
2. Consistent and inconsistent systems
3. Unique, no, and infinitely many solutions
4. Rank of a matrix
5. Rank conditions for solutions
6. Gaussian elimination and REF/RREF
7. Solving systems quickly
8. Conceptual and PYQ-style questions

---

## 1. What is a system of linear equations?

Example:

$$
x+y=5
$$

$$
2x-y=1
$$

These equations are called a **system** because they must be satisfied together.

We can write them as:

$$
AX=B
$$

where:

$$
A=
\begin{bmatrix}
1&1\\
2&-1
\end{bmatrix},
\quad
X=
\begin{bmatrix}
x\\y
\end{bmatrix},
\quad
B=
\begin{bmatrix}
5\\1
\end{bmatrix}
$$

---

# 2. Homogeneous system

A system is **homogeneous** when every constant on the right side is zero.

Example:

$$
2x+y=0
$$

$$
x-3y=0
$$

Matrix form:

$$
AX=0
$$

### Recognition trigger

If you see:

$$
AX=0
$$

or all equations have zero constants:

$$
\boxed{\text{Homogeneous system}}
$$

A homogeneous system always has at least the **trivial solution**:

$$
\boxed{x=0,\ y=0}
$$

---

# 3. Non-homogeneous system

If at least one constant is non-zero, it is non-homogeneous.

Example:

$$
x+y=4
$$

$$
2x-y=1
$$

Matrix form:

$$
AX=B,\qquad B\neq0
$$

---

# 4. Consistent and inconsistent systems

A system is **consistent** if it has at least one solution.

A system is **inconsistent** if it has no solution.

### Recognition

| Result | Meaning |
|--------|--------|
| One solution | Consistent |
| Infinitely many solutions | Consistent |
| No solution | Inconsistent |

So:

$$
\boxed{\text{Consistent}=\text{at least one solution}}
$$

---

# 5. Three possible outcomes

A system of equations can have:

### Case 1 — Unique solution

Example:

$$
x+y=5
$$

$$
x-y=1
$$

There is exactly one pair $(x,y)$.

$$
\boxed{\text{Unique solution}}
$$

---

### Case 2 — No solution

Example:

$$
x+y=5
$$

$$
x+y=8
$$

The left sides are identical but the constants conflict.

This gives:

$$
0=3
$$

which is impossible.

$$
\boxed{\text{No solution}}
$$

---

### Case 3 — Infinitely many solutions

Example:

$$
x+y=5
$$

$$
2x+2y=10
$$

The second equation is just twice the first.

Both equations represent the same line.

$$
\boxed{\text{Infinitely many solutions}}
$$

---

# 6. Rank of a matrix

The **rank** is the number of independent rows or columns.

In row-reduction language:

$$
\boxed{\text{Rank}=\text{number of non-zero rows in REF}}
$$

Example:

$$
\begin{bmatrix}
1&2\\
0&3
\end{bmatrix}
$$

There are two non-zero rows.

Therefore:

$$
\boxed{\operatorname{rank}(A)=2}
$$

Example:

$$
\begin{bmatrix}
1&2\\
2&4
\end{bmatrix}
$$

Reduce:

$$
R_2\rightarrow R_2-2R_1
$$

$$
\begin{bmatrix}
1&2\\
0&0
\end{bmatrix}
$$

Only one non-zero row remains.

Therefore:

$$
\boxed{\operatorname{rank}(A)=1}
$$

---

# 7. Rank conditions for solutions 🔥

For:

$$
AX=B
$$

let:

- $A$ = coefficient matrix
- $[A|B]$ = augmented matrix
- $n$ = number of unknowns

Then:

## Unique solution

$$
\boxed{\operatorname{rank}(A)=\operatorname{rank}([A|B])=n}
$$

---

## Infinitely many solutions

$$
\boxed{\operatorname{rank}(A)=\operatorname{rank}([A|B])<n}
$$

---

## No solution

$$
\boxed{\operatorname{rank}(A)\neq\operatorname{rank}([A|B])}
$$

### Recognition map

| Question wording | Formula/test |
|--------|--------|
| Unique solution | Both ranks equal number of variables |
| Infinite solutions | Both ranks equal but less than variables |
| No solution | Ranks are unequal |
| Inconsistent | Ranks unequal |
| Consistent | Ranks equal |

---

# 8. The impossible row

During row reduction, if you get:

$$
\begin{bmatrix}
0&0&|&5
\end{bmatrix}
$$

this means:

$$
0=5
$$

Impossible.

Therefore:

$$
\boxed{\text{No solution}}
$$

### Recognition trigger

> A row containing all zero coefficients but a non-zero constant

→ **Inconsistent system**.

---

# 9. The free-variable row

If you get:

$$
\begin{bmatrix}
0&0&|&0
\end{bmatrix}
$$

this means:

$$
0=0
$$

It gives no new restriction.

If there are fewer pivots than variables, at least one variable is free.

That usually means:

$$
\boxed{\text{Infinitely many solutions}}
$$

---

# 10. Example: Unique solution

$$
x+y=5
$$

$$
2x-y=1
$$

Augmented matrix:

$$
\left[
\begin{array}{cc|c}
1&1&5\\
2&-1&1
\end{array}
\right]
$$

Use:

$$
R_2\rightarrow R_2-2R_1
$$

$$
\left[
\begin{array}{cc|c}
1&1&5\\
0&-3&-9
\end{array}
\right]
$$

Then:

$$
y=3
$$

and:

$$
x+3=5
$$

$$
x=2
$$

Therefore:

$$
\boxed{x=2,\ y=3}
$$

There are two pivots and two variables:

$$
\boxed{\operatorname{rank}(A)=\operatorname{rank}([A|B])=2}
$$

Unique solution.

---

# 📝 LEVEL 5 PRACTICE

### Q1 — Classification

Classify the system as homogeneous or non-homogeneous:

$$
2x+3y=0
$$

$$
x-y=0
$$

---

### Q2 — Classification

Classify:

$$
x+2y=5
$$

$$
3x-y=7
$$

---

### Q3 — Consistency

Is this system consistent or inconsistent?

$$
x+y=4
$$

$$
x+y=9
$$

---

### Q4 — Infinite solutions

Is this system unique, inconsistent, or infinitely many solutions?

$$
x+y=5
$$

$$
2x+2y=10
$$

---

### Q5 — Rank

Find the rank:

$$
A=
\begin{bmatrix}
1&2\\
2&4
\end{bmatrix}
$$

---

### Q6 — Rank

Find the rank:

$$
A=
\begin{bmatrix}
1&2&3\\
0&1&4\\
0&0&0
\end{bmatrix}
$$

---

### Q7 — Rank condition

A system has 3 unknowns and:

$$
\operatorname{rank}(A)=2
$$

$$
\operatorname{rank}([A|B])=2
$$

What type of solution does it have?

---

### Q8 — No-solution condition

A system has 3 unknowns and:

$$
\operatorname{rank}(A)=2
$$

$$
\operatorname{rank}([A|B])=3
$$

What type of solution does it have?

---

### Q9 — Row-reduction recognition

After row reduction, you obtain:

$$
\left[
\begin{array}{ccc|c}
1&2&0&4\\
0&1&3&5\\
0&0&0&0
\end{array}
\right]
$$

Does the system have:

- a unique solution,
- no solution, or
- infinitely many solutions?

Explain using pivots and variables.

---

### Q10 — Exam-style

Solve using elimination:

$$
x+y+z=6
$$

$$
2x-y+z=3
$$

$$
x+2y-z=2
$$

Write the augmented matrix and find $x,y,z$.

Use this format:

> Q1 → Concept → Answer

For Q9 and Q10, show your row operations.

## Prompt:
10/09/2026, 01:02:58

Q.1 homogeneous because RHS has 0
Q.2 non-homogeneous:  because RHS has n
Q.3 consistent  - Unique Solution Bot equation are different so it has unique solution 
Q.4 inconsistent, and infinitely many solutions?  because both equation has same line after multiply equation 1 by 2. 
Q.5 Rank =1 
Q.6 rank = 2
Q.7 Unique Solution 
Skip these part also Move to next level

## Response:
10/09/2026, 01:03:01 · gpt-5-6

Good. Since you want to **skip Systems of Linear Equations as well as Determinants**, we’ll move forward.

One correction before moving on:

- **Q1:** Correct — homogeneous because RHS is zero.
- **Q2:** Correct — non-homogeneous because RHS is non-zero.
- **Q3:** Correct classification: **inconsistent**, not unique.  
  $x+y=4$ and $x+y=9$ cannot both be true → **no solution**.
- **Q4:** Your reasoning is right that the equations represent the same line, but classification is **consistent with infinitely many solutions**, not inconsistent.
- **Q5:** Correct — rank $=1$.
- **Q6:** Correct — rank $=2$.
- **Q7:** With 3 unknowns and rank $A=\text{rank}([A|B])=2<3$, it is **infinitely many solutions**, not unique.

The key rule is:

$$
\boxed{\text{rank}(A)=\text{rank}([A|B])<n \Rightarrow \text{infinitely many}}
$$

But we'll leave this topic here as requested.

---

# 🚀 LEVEL 6 — Matrix Properties & Linear Transformations

This is the next important layer of **Vector & Matrices**. Your syllabus includes matrix operations and their properties, and PYQs can test these conceptually as well as numerically.

The goal now is:

> **See the wording → immediately recognize the matrix concept.**

## 1. Transpose

If

$$
A=
\begin{bmatrix}
1&2&3\\
4&5&6
\end{bmatrix}
$$

then

$$
A^T=
\begin{bmatrix}
1&4\\
2&5\\
3&6
\end{bmatrix}
$$

### Recognition

If the question says:

- "transpose"
- $A^T$
- "interchange rows and columns"

→ **Transpose**

Important:

$$
(AB)^T=B^TA^T
$$

Notice the **order reverses**.

---

# 2. Symmetric Matrix

A square matrix is symmetric if

$$
\boxed{A^T=A}
$$

Example:

$$
A=
\begin{bmatrix}
1&2&3\\
2&4&5\\
3&5&6
\end{bmatrix}
$$

It is symmetric because entries mirror across the main diagonal.

For example:

$$
a_{12}=a_{21}=2
$$

$$
a_{13}=a_{31}=3
$$

### Recognition

Question says:

> "Is the matrix symmetric?"

Immediately think:

$$
\boxed{A^T=A}
$$

---

# 3. Identity Matrix

Identity matrix:

$$
I=
\begin{bmatrix}
1&0\\
0&1
\end{bmatrix}
$$

and

$$
AI=IA=A
$$

Think of identity matrix as **1 in ordinary multiplication**.

$$
5\times1=5
$$

Similarly:

$$
A\times I=A
$$

### Recognition

If question says:

> "Which matrix leaves A unchanged under multiplication?"

→ **Identity matrix**

---

# 4. Zero Matrix

Example:

$$
0=
\begin{bmatrix}
0&0\\
0&0
\end{bmatrix}
$$

Then:

$$
A+0=A
$$

Think:

- Identity for **addition** → zero matrix
- Identity for **multiplication** → identity matrix

---

# 5. Inverse Matrix

This is important.

For a square matrix $A$, its inverse is written:

$$
A^{-1}
$$

and satisfies:

$$
\boxed{AA^{-1}=A^{-1}A=I}
$$

For

$$
A=
\begin{bmatrix}
a&b\\
c&d
\end{bmatrix}
$$

if

$$
ad-bc\neq0
$$

then

$$
A^{-1}
=
\frac{1}{ad-bc}
\begin{bmatrix}
d&-b\\
-c&a
\end{bmatrix}
$$

Notice:

$$
ad-bc=\det(A)
$$

So:

$$
\boxed{\det(A)\neq0\Rightarrow A^{-1}\text{ exists}}
$$

and

$$
\boxed{\det(A)=0\Rightarrow A^{-1}\text{ does not exist}}
$$

---

# 6. Matrix Equation

Suppose:

$$
AX=B
$$

If $A^{-1}$ exists:

$$
A^{-1}AX=A^{-1}B
$$

Therefore:

$$
\boxed{X=A^{-1}B}
$$

### Recognition

If you see:

> "Solve $AX=B$ using inverse"

Immediately:

$$
\boxed{X=A^{-1}B}
$$

---

# 7. Linear Transformation

This is particularly important because it appeared in your PYQ.

A transformation can be represented as:

$$
T(\mathbf{x})=A\mathbf{x}
$$

For example:

$$
T(x,y)=(2x+3y,\;4x-y)
$$

The corresponding matrix is:

$$
\boxed{
A=
\begin{bmatrix}
2&3\\
4&-1
\end{bmatrix}}
$$

because

$$
\begin{bmatrix}
2&3\\
4&-1
\end{bmatrix}
\begin{bmatrix}
x\\
y
\end{bmatrix}
=
\begin{bmatrix}
2x+3y\\
4x-y
\end{bmatrix}
$$

### Recognition

If question says:

> "Represent the transformation as a matrix"

→ Extract the coefficients.

---

# 🧠 Your Concept Recognition Map

| Question wording | Immediately think |
|---|---|
| interchange rows and columns | Transpose |
| $A^T$ | Transpose |
| $A^T=A$ | Symmetric |
| leaves matrix unchanged under multiplication | Identity |
| $A+0=A$ | Zero matrix |
| $AA^{-1}=I$ | Inverse |
| determinant non-zero | Inverse exists |
| $AX=B$ | $X=A^{-1}B$ |
| transformation $T(x)$ | Matrix representation |
| $(AB)^T$ | $B^TA^T$ |

---

## 🔥 Level 6 Practice

Don't just calculate. **First identify the concept**, then solve.

### Q1 — Transpose

Find $A^T$:

$$
A=
\begin{bmatrix}
1&2&3\\
4&5&6
\end{bmatrix}
$$

---

### Q2 — Symmetric

Is this matrix symmetric?

$$
A=
\begin{bmatrix}
2&3\\
3&5
\end{bmatrix}
$$

Give **Yes/No + reason**.

---

### Q3 — Identity

If

$$
A=
\begin{bmatrix}
4&7\\
2&5
\end{bmatrix}
$$

find $AI$, where

$$
I=
\begin{bmatrix}
1&0\\
0&1
\end{bmatrix}
$$

---

### Q4 — Inverse

For

$$
A=
\begin{bmatrix}
2&1\\
3&2
\end{bmatrix}
$$

find $A^{-1}$.

---

### Q5 — Inverse existence

Does

$$
A=
\begin{bmatrix}
2&4\\
1&2
\end{bmatrix}
$$

have an inverse?

**Don't calculate the inverse.** Just determine whether it exists.

---

### Q6 — Matrix equation

Given

$$
AX=B
$$

and $A^{-1}$ exists, write $X$ in terms of $A^{-1}$ and $B$.

---

### Q7 — Transformation

Represent

$$
T(x,y)=(3x+2y,\;x-4y)
$$

as a matrix.

---

### Q8 — Transpose property

If $A$ is $2\times3$ and $B$ is $3\times4$, what is the dimension of:

$$
(AB)^T?
$$

---

### Q9 — Conceptual

If

$$
A^T=A
$$

what type of matrix is $A$?

---

### Q10 — Harder

Suppose

$$
A=
\begin{bmatrix}
1&2\\
0&1
\end{bmatrix}
$$

Find $A^{-1}$, and then verify:

$$
AA^{-1}=I
$$

**Answer these 10.** I’ll check them and then take you to **Level 7: Eigenvalues, Eigenvectors & deeper matrix concepts** (the next substantially harder part).

## Prompt:
10/09/2026, 01:10:11

move to level 7

## Response:
10/09/2026, 01:10:14 · gpt-5-6

# 🚀 LEVEL 7 — Eigenvalues & Eigenvectors

This is a **major jump in difficulty**, but the core idea is actually simple.

The most important skill is again:

> **Look at the wording → recognize the concept → choose the equation → solve.**

---

## 7.1 The Big Idea

Suppose we have a matrix $A$ and a vector $\mathbf v$.

Normally, when we multiply:

$$
A\mathbf v
$$

the vector can change both its **direction and magnitude**.

But sometimes there are special vectors whose direction **doesn't change**.

Only their magnitude gets multiplied.

Those are **eigenvectors**.

Mathematically:

$$
\boxed{A\mathbf v=\lambda\mathbf v}
$$

where:

- $A$ = matrix
- $\mathbf v$ = eigenvector
- $\lambda$ = eigenvalue

### Recognition

If you see:

> "Find eigenvalues"

Immediately think:

$$
\boxed{\det(A-\lambda I)=0}
$$

If you see:

> "Find eigenvectors corresponding to eigenvalue $\lambda$"

Think:

$$
\boxed{(A-\lambda I)\mathbf v=0}
$$

These two formulas are the heart of this topic.

---

# 7.2 Finding Eigenvalues

Take:

$$
A=
\begin{bmatrix}
2&0\\
0&3
\end{bmatrix}
$$

We calculate:

$$
A-\lambda I
=
\begin{bmatrix}
2-\lambda&0\\
0&3-\lambda
\end{bmatrix}
$$

Then:

$$
\det(A-\lambda I)=0
$$

Therefore:

$$
(2-\lambda)(3-\lambda)=0
$$

So:

$$
\boxed{\lambda=2,\;3}
$$

These are the eigenvalues.

---

# 7.3 Finding Eigenvectors

Now find the eigenvector corresponding to:

$$
\lambda=2
$$

Use:

$$
(A-\lambda I)\mathbf v=0
$$

So:

$$
\begin{bmatrix}
0&0\\
0&1
\end{bmatrix}
\begin{bmatrix}
x\\
y
\end{bmatrix}
=
\begin{bmatrix}
0\\
0
\end{bmatrix}
$$

This gives:

$$
y=0
$$

while $x$ can be any nonzero value.

Therefore one eigenvector is:

$$
\boxed{
\mathbf v=
\begin{bmatrix}
1\\
0
\end{bmatrix}}
$$

Any nonzero multiple also works:

$$
\begin{bmatrix}
2\\0
\end{bmatrix},
\begin{bmatrix}
5\\0
\end{bmatrix},
\begin{bmatrix}
-3\\0
\end{bmatrix}
$$

All represent the same eigenvector direction.

---

# 7.4 The Complete Procedure

For:

$$
A=
\begin{bmatrix}
a&b\\
c&d
\end{bmatrix}
$$

### Step 1 — Find eigenvalues

$$
\boxed{\det(A-\lambda I)=0}
$$

### Step 2 — Solve for $\lambda$

You get one or more eigenvalues.

### Step 3 — For each eigenvalue

Use:

$$
\boxed{(A-\lambda I)\mathbf v=0}
$$

### Step 4 — Solve for $x,y,\ldots$

The resulting nonzero vector is the eigenvector.

---

# 7.5 Characteristic Equation

The equation

$$
\det(A-\lambda I)=0
$$

is called the **characteristic equation**.

The polynomial:

$$
\det(A-\lambda I)
$$

is the **characteristic polynomial**.

### Exam recognition

If the question says:

- "characteristic equation"
- "characteristic polynomial"
- "find eigenvalues"

→ Think **determinant of $A-\lambda I$**.

---

# 7.6 Very Important Shortcut for $2\times2$

For

$$
A=
\begin{bmatrix}
a&b\\
c&d
\end{bmatrix}
$$

the characteristic equation can be written:

$$
\boxed{
\lambda^2-(a+d)\lambda+(ad-bc)=0
}
$$

Notice:

$$
a+d=\operatorname{tr}(A)
$$

and

$$
ad-bc=\det(A)
$$

Therefore:

$$
\boxed{
\lambda^2-\operatorname{tr}(A)\lambda+\det(A)=0
}
$$

This is extremely useful in exams.

---

# 7.7 Trace and Eigenvalues

A very important property:

$$
\boxed{\operatorname{tr}(A)=\text{sum of eigenvalues}}
$$

For:

$$
A=
\begin{bmatrix}
2&0\\
0&3
\end{bmatrix}
$$

Trace:

$$
2+3=5
$$

Eigenvalues:

$$
2,\;3
$$

Their sum:

$$
2+3=5
$$

Correct.

---

# 7.8 Determinant and Eigenvalues

Another major property:

$$
\boxed{\det(A)=\text{product of eigenvalues}}
$$

For the same matrix:

$$
\det(A)=2(3)=6
$$

Eigenvalues:

$$
2,\;3
$$

Product:

$$
2\times3=6
$$

Therefore:

$$
\boxed{\det(A)=\lambda_1\lambda_2}
$$

---

# 🧠 Recognition Cheat Sheet

| Wording | Think |
|---|---|
| Find eigenvalues | $\det(A-\lambda I)=0$ |
| Characteristic equation | $\det(A-\lambda I)=0$ |
| Characteristic polynomial | $\det(A-\lambda I)$ |
| Find eigenvector | $(A-\lambda I)v=0$ |
| Given eigenvalue, find vector | Substitute $\lambda$, solve homogeneous system |
| Sum of eigenvalues | Trace |
| Product of eigenvalues | Determinant |
| $Av=\lambda v$ | Eigenvector/eigenvalue definition |

---

# 🔥 Level 7 Practice

Don't rush these. For each question, first tell yourself **what concept it is testing**.

### Q1 — Basic eigenvalues

Find the eigenvalues:

$$
A=
\begin{bmatrix}
4&0\\
0&7
\end{bmatrix}
$$

---

### Q2 — Basic

Find the eigenvalues:

$$
A=
\begin{bmatrix}
3&0\\
0&3
\end{bmatrix}
$$

What is special about the answer?

---

### Q3 — Characteristic equation

Find the characteristic equation of:

$$
A=
\begin{bmatrix}
2&1\\
1&2
\end{bmatrix}
$$

---

### Q4 — Eigenvalues

Using Q3, find the two eigenvalues.

---

### Q5 — Eigenvector

For

$$
A=
\begin{bmatrix}
2&1\\
1&2
\end{bmatrix}
$$

find an eigenvector corresponding to:

$$
\lambda=3
$$

---

### Q6 — Eigenvector

For the same matrix, find an eigenvector corresponding to:

$$
\lambda=1
$$

---

### Q7 — Trace

Without calculating the characteristic equation, determine the **sum of eigenvalues** of:

$$
A=
\begin{bmatrix}
5&2\\
1&4
\end{bmatrix}
$$

---

### Q8 — Determinant

Without finding the eigenvalues individually, determine their **product**:

$$
A=
\begin{bmatrix}
5&2\\
1&4
\end{bmatrix}
$$

---

### Q9 — Medium

Find the eigenvalues of:

$$
A=
\begin{bmatrix}
6&2\\
2&3
\end{bmatrix}
$$

---

### Q10 — Conceptual

If $0$ is an eigenvalue of a square matrix $A$, what can you conclude about:

1. $\det(A)$?
2. Is $A$ invertible?

---

### ⚡ One formula to memorize now

If you remember only this initially:

$$
\boxed{A\mathbf v=\lambda\mathbf v}
$$

then derive:

$$
\boxed{(A-\lambda I)\mathbf v=0}
$$

and for eigenvalues:

$$
\boxed{\det(A-\lambda I)=0}
$$

That is the **Level 7 foundation**.

## Prompt:
10/09/2026, 21:17:36

Could you Directly give me Practice set question for Complete Chapter 1

## Response:
10/09/2026, 21:17:41 · gpt-5-6

Absolutely. Since you want to **practice the entire Chapter 1 in one go**, here is a comprehensive **Easy → Medium → Hard → PYQ-style** practice set.

I’ll deliberately **not give solutions now**. The objective is to test whether you can recognize the concept from the question and select the correct method.

# 📘 Chapter 1 — Vector & Matrices
## Complete Practice Set

### Coverage

1. Vectors
2. Vector magnitude
3. Vector addition/subtraction
4. Scalar multiplication
5. Dot product
6. Angle between vectors
7. Perpendicular vectors
8. Unit vectors
9. Projection
10. Cross product
11. Parallel vectors
12. Area using vectors
13. Matrices and dimensions
14. Matrix addition
15. Scalar multiplication
16. Matrix multiplication
17. Matrix properties
18. Linear equations & augmented matrices
19. Rank
20. Determinants
21. Matrix inverse
22. Eigenvalues/eigenvectors
23. Linear transformations
24. Conceptual/PYQ-style questions

---

# 🟢 PART A — VECTORS: EASY

### Q1
Find the magnitude of

$$
\mathbf a=(3,4)
$$

### Q2
Find the magnitude of

$$
\mathbf a=(2,-3,6)
$$

### Q3
Given

$$
\mathbf a=(2,3),\qquad \mathbf b=(4,-1)
$$

find:

$$
\mathbf a+\mathbf b
$$

### Q4

Given

$$
\mathbf a=(5,-2,3),\qquad \mathbf b=(1,4,-2)
$$

find:

$$
\mathbf a-\mathbf b
$$

### Q5

Find:

$$
3(2,-1,4)
$$

### Q6

Find the unit vector in the direction of:

$$
(6,8)
$$

### Q7

Find the vector from:

$$
A=(2,3)
$$

to

$$
B=(7,11)
$$

### Q8

Determine whether

$$
\mathbf a=(1,2,3)
$$

and

$$
\mathbf b=(2,4,6)
$$

are parallel.

---

# 🟢 PART B — DOT PRODUCT

### Q9

Calculate:

$$
(2,3)\cdot(4,5)
$$

### Q10

Determine whether

$$
(2,-1,3)
$$

and

$$
(1,5,1)
$$

are perpendicular.

### Q11

Find $x$ such that

$$
(x,2,1)
$$

is perpendicular to

$$
(2,-1,3)
$$

### Q12

Find the angle between:

$$
(1,0)
$$

and

$$
(0,1)
$$

### Q13

Find the angle between:

$$
(1,1)
$$

and

$$
(1,0)
$$

### Q14

If

$$
|\mathbf a|=5,\quad |\mathbf b|=4
$$

and

$$
\mathbf a\cdot\mathbf b=10
$$

find the angle between them.

---

# 🟡 PART C — PROJECTION

### Q15

Find the **scalar projection** of

$$
\mathbf a=(3,4)
$$

onto

$$
\mathbf b=(1,0)
$$

### Q16

Find the **vector projection** of

$$
\mathbf a=(3,4)
$$

onto

$$
\mathbf b=(1,0)
$$

### Q17

Find the vector projection of

$$
\mathbf a=(2,3)
$$

onto

$$
\mathbf b=(4,0)
$$

### Q18

For

$$
\mathbf a=(1,2,2),\qquad
\mathbf b=(2,1,-2)
$$

determine whether the projection of $\mathbf a$ onto $\mathbf b$ is zero.

---

# 🟡 PART D — CROSS PRODUCT

### Q19

Calculate:

$$
(1,2,3)\times(4,5,6)
$$

### Q20

Calculate:

$$
(2,1,0)\times(1,3,2)
$$

### Q21

Find the area of the parallelogram formed by:

$$
\mathbf a=(1,0,0),\qquad
\mathbf b=(0,3,0)
$$

### Q22

Find the area of the triangle formed by:

$$
\mathbf a=(1,2,0),\qquad
\mathbf b=(3,1,0)
$$

### Q23

Determine whether these vectors are parallel:

$$
\mathbf a=(2,4,6)
$$

$$
\mathbf b=(1,2,3)
$$

### Q24

Find $x$ such that:

$$
(x,2,3)
$$

is parallel to:

$$
(2,4,6)
$$

---

# 🔴 PART E — VECTORS: HARD

### Q25

Given

$$
\mathbf a=(1,2,3),\qquad
\mathbf b=(2,-1,1)
$$

find the angle between them.

### Q26

Find the area of the triangle whose two side vectors are:

$$
\mathbf a=(2,1,3)
$$

and

$$
\mathbf b=(1,-2,2)
$$

### Q27

Find a vector perpendicular to both:

$$
\mathbf a=(1,2,3)
$$

and

$$
\mathbf b=(2,-1,1)
$$

### Q28

Find $x$ such that:

$$
\mathbf a=(x,2,1)
$$

and

$$
\mathbf b=(1,-2,3)
$$

are perpendicular.

### Q29

A vector has magnitude $10$ and makes an angle of $60^\circ$ with the positive $x$-axis.

Find its $x$- and $y$-components.

### Q30

A vector is rotated without changing its length. Its original magnitude is $7$.

What is its magnitude after rotation?

---

# 🔵 PART F — MATRICES: BASICS

### Q31

Find the order of:

$$
A=
\begin{bmatrix}
1&2&3\\
4&5&6
\end{bmatrix}
$$

### Q32

How many elements are present in a $4\times5$ matrix?

### Q33

Can the following matrices be added?

$$
A:2\times3
$$

$$
B:2\times3
$$

### Q34

Can the following matrices be added?

$$
A:2\times3
$$

$$
B:3\times2
$$

### Q35

Find:

$$
2
\begin{bmatrix}
1&3\\
4&5
\end{bmatrix}
$$

---

# 🔵 PART G — MATRIX MULTIPLICATION

### Q36

Calculate:

$$
\begin{bmatrix}
1&2\\
3&4
\end{bmatrix}
\begin{bmatrix}
5&6\\
7&8
\end{bmatrix}
$$

### Q37

Determine whether multiplication is possible:

$$
(2\times3)(3\times4)
$$

If possible, state the resulting dimension.

### Q38

Determine whether multiplication is possible:

$$
(4\times2)(3\times5)
$$

### Q39

If

$$
A:3\times2
$$

and

$$
B:2\times5
$$

what is the dimension of $AB$?

### Q40

If

$$
A:2\times3
$$

and

$$
B:3\times2
$$

what are the dimensions of:

$$
AB
$$

and

$$
BA?
$$

---

# 🔵 PART H — MATRIX PROPERTIES

### Q41

If

$$
A=
\begin{bmatrix}
1&2\\
3&4
\end{bmatrix}
$$

find $A^T$.

### Q42

Determine whether

$$
A=
\begin{bmatrix}
2&3\\
3&5
\end{bmatrix}
$$

is symmetric.

### Q43

Determine whether

$$
A=
\begin{bmatrix}
1&2\\
3&1
\end{bmatrix}
$$

is symmetric.

### Q44

If $I$ is the identity matrix, simplify:

$$
AI
$$

### Q45

Simplify:

$$
A+0
$$

where $0$ is the zero matrix of appropriate dimension.

### Q46

Is matrix multiplication generally commutative?

That is, is:

$$
AB=BA
$$

always true?

---

# 🟠 PART I — LINEAR EQUATIONS & MATRICES

### Q47

Write the following system in matrix form:

$$
2x+3y=7
$$

$$
4x-y=5
$$

Write it as:

$$
AX=B
$$

### Q48

Write the augmented matrix for:

$$
x+2y=5
$$

$$
3x-y=7
$$

### Q49

Apply:

$$
R_2\rightarrow R_2-2R_1
$$

to:

$$
\begin{bmatrix}
1&2\\
2&5
\end{bmatrix}
$$

### Q50

Reduce:

$$
\begin{bmatrix}
1&1&|&5\\
2&3&|&8
\end{bmatrix}
$$

to row-echelon form.

---

# 🟠 PART J — RANK

### Q51

Find the rank:

$$
A=
\begin{bmatrix}
1&2\\
2&4
\end{bmatrix}
$$

### Q52

Find the rank:

$$
A=
\begin{bmatrix}
1&2&3\\
0&1&4\\
0&0&0
\end{bmatrix}
$$

### Q53

Find the rank:

$$
A=
\begin{bmatrix}
1&2&3\\
2&4&6\\
3&6&9
\end{bmatrix}
$$

### Q54

What is the maximum possible rank of a $3\times5$ matrix?

### Q55

What is the maximum possible rank of a $4\times4$ matrix?

---

# 🔴 PART K — DETERMINANTS

You said you have already practiced determinants, so I'm including them mainly as **exam integration practice**.

### Q56

Find:

$$
\det
\begin{bmatrix}
2&3\\
1&4
\end{bmatrix}
$$

### Q57

Find:

$$
\det
\begin{bmatrix}
1&2\\
2&4
\end{bmatrix}
$$

### Q58

Find:

$$
\det
\begin{bmatrix}
1&2&3\\
0&1&4\\
0&0&2
\end{bmatrix}
$$

### Q59

If two rows of a matrix are identical, what is its determinant?

### Q60

If a row of a matrix is multiplied by $5$, what happens to the determinant?

### Q61

A $4\times4$ matrix is transformed into the identity matrix using elementary row operations. During the process, exactly one row interchange is performed and all other operations are of the type $R_i\rightarrow R_i+cR_j$.

If the original determinant is $d$, what is $d$?

---

# 🔴 PART L — INVERSE MATRIX

### Q62

Does the following matrix have an inverse?

$$
A=
\begin{bmatrix}
1&2\\
2&4
\end{bmatrix}
$$

### Q63

Find the inverse:

$$
A=
\begin{bmatrix}
2&1\\
1&1
\end{bmatrix}
$$

### Q64

If

$$
AX=B
$$

and $A^{-1}$ exists, find $X$.

### Q65

If

$$
\det(A)=0
$$

can $A^{-1}$ exist?

---

# 🟣 PART M — EIGENVALUES & EIGENVECTORS

### Q66

Find the eigenvalues:

$$
A=
\begin{bmatrix}
2&0\\
0&5
\end{bmatrix}
$$

### Q67

Find the eigenvalues:

$$
A=
\begin{bmatrix}
3&1\\
1&3
\end{bmatrix}
$$

### Q68

Find the eigenvector corresponding to $\lambda=4$ for:

$$
A=
\begin{bmatrix}
4&0\\
0&2
\end{bmatrix}
$$

### Q69

Find the eigenvalues of:

$$
A=
\begin{bmatrix}
5&2\\
2&2
\end{bmatrix}
$$

### Q70

For

$$
A=
\begin{bmatrix}
4&1\\
2&3
\end{bmatrix}
$$

find:

1. Sum of eigenvalues
2. Product of eigenvalues

**Do not calculate the eigenvalues individually.**

---

# 🟣 PART N — LINEAR TRANSFORMATIONS

### Q71

Represent the transformation

$$
T(x,y)=(2x+3y,\;4x-y)
$$

as a matrix.

### Q72

Represent:

$$
T(x,y,z)=
(2x+y,\;x-3z,\;y+z)
$$

as a $3\times3$ matrix.

### Q73

Given:

$$
A=
\begin{bmatrix}
2&0\\
0&3
\end{bmatrix}
$$

and

$$
v=
\begin{bmatrix}
1\\
2
\end{bmatrix}
$$

find:

$$
Av
$$

### Q74

A transformation rotates a vector in the plane.

Does rotation change the vector's magnitude?

---

# 🧠 PART O — CONCEPT RECOGNITION

For these questions, **don't immediately calculate**. Identify the concept/method first.

### Q75

> "Find the length of the vector."

Which concept?

---

### Q76

> "Find the angle between two vectors."

Which formula?

---

### Q77

> "Determine whether two vectors are perpendicular."

Which test?

---

### Q78

> "Find the component of vector $a$ along vector $b$."

Which concept?

---

### Q79

> "Find the area of the parallelogram formed by two vectors."

Which operation?

---

### Q80

> "Find whether two vectors are parallel."

Which test?

---

### Q81

> "Can these two matrices be multiplied?"

What do you check?

---

### Q82

> "Find the dimension of $AB$."

What do you check?

---

### Q83

> "Represent these linear equations in matrix form."

What form do you use?

---

### Q84

> "Find the rank of this matrix."

What procedure/concept do you use?

---

### Q85

> "Determine whether $A^{-1}$ exists."

What do you check?

---

### Q86

> "Find the characteristic equation."

What do you calculate?

---

### Q87

> "Find the eigenvector corresponding to $\lambda=2$."

What equation do you use?

---

# 🔥 PART P — MIXED HARD EXAM QUESTIONS

These are the ones I especially want you to attempt.

### Q88

Given:

$$
\mathbf a=(1,2,2)
$$

$$
\mathbf b=(2,1,-2)
$$

find the angle between them.

---

### Q89

Given:

$$
\mathbf a=(1,2,3)
$$

$$
\mathbf b=(2,-1,1)
$$

find the area of the triangle formed by these vectors.

---

### Q90

Find $x$ such that:

$$
(x,2,1)
$$

is perpendicular to:

$$
(2,-1,3)
$$

Then determine the angle between the vectors.

---

### Q91

Given:

$$
A=
\begin{bmatrix}
1&2\\
3&4
\end{bmatrix},
\qquad
B=
\begin{bmatrix}
2&0\\
1&3
\end{bmatrix}
$$

calculate:

$$
AB
$$

and

$$
BA
$$

Then determine whether:

$$
AB=BA
$$

---

### Q92

Given:

$$
A=
\begin{bmatrix}
1&2\\
2&4
\end{bmatrix}
$$

determine:

1. $\det(A)$
2. rank of $A$
3. whether $A^{-1}$ exists.

---

### Q93

Solve using matrix elimination:

$$
x+y+z=6
$$

$$
2x-y+z=3
$$

$$
x+2y-z=2
$$

---

### Q94

Find the eigenvalues and eigenvectors of:

$$
A=
\begin{bmatrix}
2&1\\
1&2
\end{bmatrix}
$$

---

### Q95 — PYQ-style conceptual

Consider the following statements:

**A.** Every identity matrix is symmetric.

**B.** Matrix multiplication is always commutative.

**C.** If $\det(A)=0$, then $A$ has no inverse.

**D.** If two non-zero vectors have zero dot product, they are perpendicular.

Which statements are correct?

---

### Q96 — PYQ-style

A matrix $A$ is $3\times4$.

What is the maximum possible rank of $A$?

---

### Q97 — PYQ-style

A matrix $A$ has eigenvalues:

$$
2,\;3,\;5
$$

Find:

$$
\operatorname{tr}(A)
$$

and

$$
\det(A)
$$

---

### Q98 — Hard

Suppose:

$$
A=
\begin{bmatrix}
1&2\\
0&1
\end{bmatrix}
$$

Find:

$$
A^{-1}
$$

and verify:

$$
AA^{-1}=I
$$

---

### Q99 — Hard

Given:

$$
A=
\begin{bmatrix}
2&1\\
1&2
\end{bmatrix}
$$

find its eigenvalues.

Then verify that the **sum of eigenvalues equals the trace** and their **product equals the determinant**.

---

### Q100 — MASTER QUESTION

Given:

$$
A=
\begin{bmatrix}
1&2\\
2&1
\end{bmatrix}
$$

do **all** of the following:

1. Find $A^T$
2. Determine whether $A$ is symmetric
3. Find $\det(A)$
4. Determine whether $A^{-1}$ exists
5. Find $A^{-1}$
6. Find the eigenvalues
7. Find an eigenvector for each eigenvalue

---

# 🎯 How I recommend you attempt this

Don't try all 100 in one sitting.

### Round 1 — Foundation
**Q1–24**

### Round 2 — Matrices
**Q31–55**

### Round 3 — Advanced
**Q62–74**

### Round 4 — Concept recognition
**Q75–87**

### Round 5 — Exam simulation
**Q88–100**

For every question, use this format:

> **Concept → Formula/Method → Calculation → Answer**

For example:

> **Q10:** Dot product → $a\cdot b=0$ → calculate → perpendicular/not perpendicular.

That is the skill you were originally trying to build: **not just knowing formulas, but recognizing which formula a question is asking for.**

**Start with Q1–24 and send me your answers. I'll mark them strictly and explain only the concepts where you make mistakes.**

## Prompt:
11/09/2026, 00:16:56

This is my previous year question paper give me practice question on basis of pdf

[Attachment: Maths2 Jan 26 FN(1).pdf]

## Response:
11/09/2026, 00:17:00 · gpt-5-6

> **Extracting Chapter 1 Practice Questions**
>
>
> **Extracted Chapter 1 practice questions**
>
> 
>
> Worked for 17s

Yes. This is much better than a generic Chapter 1 set.

I checked your **Jan 2026 FN Maths 2 paper**. The paper has **20 questions**, and the Chapter 1 questions are not simply basic vector/matrix calculations-they test **rotation of vectors, perpendicularity, steepest descent/gradient, determinant changes under row operations, determinant, rank, linear dependence, equivalent/similar matrices, and coplanarity**. `Maths2 Jan 26 FN.pdf` `Maths2 Jan 26 FN.pdf` `Maths2 Jan 26 FN.pdf`

So I'll make the practice set **in the same style and difficulty pattern as your PYQ**, rather than giving you textbook-style questions.

# 🔥 Maths 2 - Chapter 1 PYQ-Based Practice Set

**No solutions are given yet.**  
You solve them, send your answers, and I'll check them.

---

## 🟢 LEVEL 1 - Same Concepts, Easier Numbers

### Q1 - Vector Rotation

A vector $\mathbf v$ has length $7$. It is rotated anticlockwise in the $xy$-plane by $60^\circ$ about the $z$-axis.

Find the length of the resulting vector.

---

### Q2 - Perpendicular Vectors

Let

$$
\mathbf a=(x,2,1)
$$

and

$$
\mathbf b=(3,-2,4)
$$

be perpendicular.

Find $x$.

---

### Q3 - Dot Product

Let

$$
\mathbf a=(2,1,-2),\qquad
\mathbf b=(x,3,1)
$$

If

$$
\mathbf a\cdot\mathbf b=5,
$$

find $x$.

---

### Q4 - Parallel Vectors

Determine whether

$$
\mathbf a=(2,4,6)
$$

and

$$
\mathbf b=(1,2,3)
$$

are parallel.

---

### Q5 - Vector Magnitude

A vector is given by

$$
\mathbf v=(3,4,12).
$$

Find:

$$
|\mathbf v|.
$$

---

# 🟡 LEVEL 2 - PYQ-Style Vector Questions

### Q6 - Rotation Concept

Suppose

$$
\mathbf v=(3,4,0).
$$

The vector is rotated by $90^\circ$ around the $z$-axis.

Find the resulting vector.

Then find its length.

---

### Q7 - Perpendicular Condition

Let

$$
\mathbf a=(x,2,-1)
$$

and

$$
\mathbf b=(2,-3,4).
$$

If $\mathbf a\perp\mathbf b$, find $x$.

---

### Q8 - Projection

Let

$$
\mathbf a=(3,4,0),\qquad
\mathbf b=(1,0,0).
$$

Find the scalar projection of $\mathbf a$ onto $\mathbf b$.

---

### Q9 - Area

Find the area of the triangle formed by:

$$
\mathbf a=(1,2,0)
$$

and

$$
\mathbf b=(3,1,0).
$$

---

### Q10 - Conceptual

A vector is rotated in 3-dimensional space by any angle.

Which quantity necessarily remains unchanged?

**A.** Its $x$-component  
**B.** Its $y$-component  
**C.** Its $z$-component  
**D.** Its magnitude

---

# 🔴 LEVEL 3 - Gradient / Steepest Descent

Your PYQ has a question specifically about **the unit direction of steepest descent**. `Maths2 Jan 26 FN.pdf`

### Q11

Let

$$
f(x,y)=x^2+3y^2.
$$

Find the gradient:

$$
\nabla f(x,y).
$$

---

### Q12

For

$$
f(x,y)=x^2+3y^2,
$$

find the direction of **steepest descent** at:

$$
(1,2).
$$

Give the **unit direction vector**.

---

### Q13

Let

$$
f(x,y)=3x-4y.
$$

Find the unit vector in the direction of steepest descent.

---

### Q14 - PYQ-style

Suppose the unit direction of steepest descent of $f$ at a point is

$$
\mathbf u=(-3/5,4/5).
$$

If

$$
\nabla f=(3,-4),
$$

verify whether the given direction is indeed the direction of steepest descent.

---

### Q15 - Directional Derivative

Let

$$
f(x,y)=x^2+xy+y^2.
$$

Find the directional derivative at

$$
(1,1)
$$

in the direction of the unit vector

$$
\mathbf u=
\frac{1}{\sqrt2}(1,-1).
$$

---

# 🔵 LEVEL 4 - Determinant Operations

Your actual Q10 tests whether you understand **how determinant changes when row operations are performed**, rather than simply asking you to calculate a determinant. `Maths2 Jan 26 FN.pdf`

### Q16

A matrix $A$ is transformed into $B$ using:

$$
R_1\leftrightarrow R_2.
$$

If

$$
\det(A)=7,
$$

find:

$$
\det(B).
$$

---

### Q17

A matrix $A$ is transformed using:

$$
R_2\rightarrow R_2+5R_1.
$$

If

$$
\det(A)=12,
$$

what is the new determinant?

---

### Q18

A row is multiplied by $4$.

If the original determinant is $3$, what is the new determinant?

---

### Q19

A row is divided by $5$.

If the original determinant is $20$, what is the new determinant?

---

### Q20 - PYQ-style

A $4\times4$ matrix $A$ is transformed into $I$ using:

1. Swap $R_1,R_4$
2. $R_2\rightarrow R_2+3R_1$
3. $R_3\rightarrow R_3-2R_2$
4. $R_4\rightarrow R_4/5$
5. $R_1\rightarrow3R_1$

Find $\det(A)$.

**This is very similar to your actual PYQ Q10.**

---

# 🟣 LEVEL 5 - Determinant + Rank

Your paper asks both **determinant** and **rank** in the same comprehension section. `Maths2 Jan 26 FN.pdf`

### Q21

Find:

$$
\det
\begin{bmatrix}
2&3\\
1&4
\end{bmatrix}.
$$

---

### Q22

Find the rank:

$$
A=
\begin{bmatrix}
1&2\\
2&4
\end{bmatrix}.
$$

---

### Q23

Find the rank:

$$
A=
\begin{bmatrix}
1&2&3\\
2&4&6\\
3&6&9
\end{bmatrix}.
$$

---

### Q24

Find the rank:

$$
A=
\begin{bmatrix}
1&2&3\\
0&1&4\\
0&0&1
\end{bmatrix}.
$$

---

### Q25 - Combined

For

$$
A=
\begin{bmatrix}
1&2\\
2&4
\end{bmatrix}
$$

find:

1. $\det(A)$
2. rank$(A)$
3. Whether $A^{-1}$ exists.

---

# 🔴 LEVEL 6 - Linear Dependence & Independence

Your PYQ explicitly tests whether **columns are linearly dependent or independent**. `Maths2 Jan 26 FN.pdf`

### Q26

Are the vectors

$$
(1,2,3)
$$

and

$$
(2,4,6)
$$

linearly dependent or independent?

---

### Q27

Are the vectors

$$
(1,0,0),\quad
(0,1,0),\quad
(0,0,1)
$$

linearly dependent or independent?

---

### Q28

Determine whether these vectors are linearly dependent:

$$
(1,2,3),\quad
(2,4,6),\quad
(3,6,9).
$$

---

### Q29

Consider the columns of:

$$
A=
\begin{bmatrix}
1&0&1\\
0&1&1\\
1&1&2
\end{bmatrix}.
$$

Are the columns linearly dependent?

---

### Q30 - Hard

Determine whether the vectors

$$
v_1=(1,2,1),
$$

$$
v_2=(2,1,3),
$$

$$
v_3=(3,3,4)
$$

are linearly dependent.

---

# 🟠 LEVEL 7 - Coplanarity

Your PYQ Q20 also tests whether three column vectors **lie in the same plane**. `Maths2 Jan 26 FN.pdf`

### Q31

Are the vectors

$$
(1,0,0),\quad(0,1,0),\quad(0,0,1)
$$

coplanar?

---

### Q32

Determine whether

$$
(1,2,3),\quad
(2,4,6),\quad
(3,1,2)
$$

are coplanar.

---

### Q33 - Hard

Determine whether

$$
v_1=(1,2,3),
$$

$$
v_2=(2,1,4),
$$

$$
v_3=(3,3,7)
$$

are coplanar.

**Hint:** Think about linear dependence.

---

# 🔵 LEVEL 8 - Matrix Equivalence / Similarity

Your paper's Q20 includes a statement about matrices being **equivalent but not similar**. `Maths2 Jan 26 FN.pdf`

### Q34

Which transformation is associated with **row equivalence**?

**A.** Elementary row operations  
**B.** Matrix transposition only  
**C.** Scalar multiplication only  
**D.** Rotation only

---

### Q35

Two matrices $A$ and $B$ are row equivalent.

What does this tell you about their rank?

---

### Q36

If

$$
B=P^{-1}AP
$$

for an invertible matrix $P$, what is the relationship between $A$ and $B$?

---

### Q37

True or False:

> Similar matrices always have the same determinant.

---

### Q38

True or False:

> Similar matrices always have the same eigenvalues.

---

# 🔥 LEVEL 9 - PYQ-STYLE MIXED QUESTIONS

Now we're getting close to the style I want you to practice for the actual exam.

### Q39 - MSQ Style

Which of the following statements are correct?

**A.** If two vectors are perpendicular, their dot product is zero.

**B.** Rotation of a vector changes its magnitude.

**C.** If two vectors are parallel, their cross product is zero.

**D.** The magnitude of a vector is unchanged by rotation.

---

### Q40 - MSQ Style

Which statements are correct?

**A.**

$$
\det(A)=0
$$

implies $A$ is singular.

**B.**

$$
\det(A)\neq0
$$

implies $A^{-1}$ exists.

**C.** A matrix can have rank greater than both its number of rows and columns.

**D.** Rank is at most

$$
\min(m,n)
$$

for an $m\times n$ matrix.

---

### Q41 - MSQ Style

For a square matrix $A$, which statements are correct?

**A.** $A^TA=A$ always.

**B.** $A^T=A$ means $A$ is symmetric.

**C.** $AI=A$.

**D.** $A+0=A$.

---

### Q42 - MSQ Style

Which statements about eigenvalues are correct?

**A.**

$$
Av=\lambda v
$$

defines an eigenvalue/eigenvector relationship.

**B.**

$$
\det(A-\lambda I)=0
$$

is used to find eigenvalues.

**C.** The sum of eigenvalues equals the trace.

**D.** The product of eigenvalues equals the determinant.

---

# 💀 LEVEL 10 - FULL EXAM-STYLE CHALLENGE

### Q43

Let

$$
A=
\begin{bmatrix}
2&1\\
1&2
\end{bmatrix}.
$$

Find:

1. $\det(A)$
2. rank$(A)$
3. $A^{-1}$
4. Eigenvalues
5. An eigenvector corresponding to each eigenvalue.

---

### Q44

Let

$$
v_1=(1,2,3),
$$

$$
v_2=(2,-1,1),
$$

$$
v_3=(3,1,4).
$$

Determine:

1. Whether $v_1$ and $v_2$ are perpendicular.
2. Whether the three vectors are linearly dependent.
3. Whether the three vectors are coplanar.

---

### Q45 - PYQ-Level Determinant

A $3\times3$ matrix $A$ is transformed into $I$ using:

1. $R_1\leftrightarrow R_3$
2. $R_2\rightarrow R_2+2R_1$
3. $R_3\rightarrow3R_3$
4. $R_1\rightarrow R_1-R_2$

If the final matrix is $I$, find $\det(A)$.

---

# 🏆 FINAL MASTER QUESTION

### Q46

Consider

$$
A=
\begin{bmatrix}
1&2&3\\
2&4&6\\
1&1&1
\end{bmatrix}.
$$

Find:

**(a)** $\det(A)$

**(b)** rank$(A)$

**(c)** Are the columns linearly independent?

**(d)** Are the three column vectors coplanar?

**(e)** Does $A^{-1}$ exist?

**(f)** How are your answers in (a)-(e) related?

---

## 🎯 Most Important Difference From My Previous Set

Your actual paper shows that Chapter 1 questions are **mixed with calculus/linear-transformation concepts**, not just "calculate a matrix." For example, your paper asks about a linear transformation, vector rotation, perpendicular vectors, steepest descent, determinant under row operations, rank, and linear dependence/coplanarity. `Maths2 Jan 26 FN.pdf` `Maths2 Jan 26 FN.pdf` `Maths2 Jan 26 FN.pdf`

So **don't solve all 46 immediately**.

### Your first target:

**Q1-Q15**

Send me just your answers, even if you're unsure. I'll mark them **PYQ-style** and identify exactly which concepts you're still weak in. Then we'll attack **Q16-46**.

## Prompt:
11/09/2026, 01:44:37

Give me chapter 2 entire practice set from basic to exam style.

## Response:
11/09/2026, 01:44:41 · gpt-5-6

> **Created Chapter 2 systems practice set**
>
> 
>
> Worked for 6s

Yes. I checked the **actual course material for Chapter 2**, rather than treating it as a generic linear-equations chapter.

Your Chapter 2 is **“Solving system of linear equations”** and covers linear equations, systems and matrix representation, solutions, Cramer’s Rule, solving with an invertible coefficient matrix, and Gauss elimination including REF/RREF, homogeneous/non-homogeneous systems, elementary row operations, determinant effects, and the Gauss elimination algorithm. `Pasted text.txt` `Pasted text.txt` `Pasted text.txt`

So here is a **complete Chapter 2 practice set from absolute basics → IIT Madras exam style**.

---

# 📘 CHAPTER 2 - SOLVING SYSTEM OF LINEAR EQUATIONS
## Complete Practice Set

### Your progression

**Level 1:** Linear equation basics  
**Level 2:** Systems + matrix representation  
**Level 3:** Solving systems  
**Level 4:** Cramer's Rule  
**Level 5:** Inverse-matrix method  
**Level 6:** Gaussian elimination  
**Level 7:** REF/RREF  
**Level 8:** Homogeneous systems  
**Level 9:** Conceptual/MCQ/MSQ  
**Level 10:** Exam-style mixed problems

---

# 🟢 LEVEL 1 - LINEAR EQUATION BASICS

### Q1

Is the following a linear equation?

$$
3x+5=0
$$

Answer **Yes/No**.

---

### Q2

Is this a linear equation?

$$
x^2+2x+1=0
$$

---

### Q3

Is this a linear equation?

$$
3x+2y-5z=7
$$

---

### Q4

Is this a linear equation?

$$
xy+2x=5
$$

---

### Q5

Solve:

$$
3x+6=15
$$

---

### Q6

Solve:

$$
5x-7=18
$$

---

### Q7

Solve:

$$
2x+3y=12
$$

for $y$ in terms of $x$.

---

### Q8

How many variables are present?

$$
2x-3y+4z=10
$$

---

# 🟢 LEVEL 2 - SYSTEM OF LINEAR EQUATIONS

### Q9

How many equations and variables are present?

$$
x+y=5
$$

$$
2x-y=1
$$

---

### Q10

Write the coefficient matrix $A$ and constant matrix $B$:

$$
2x+3y=7
$$

$$
4x-y=5
$$

---

### Q11

Write the system in matrix form:

$$
x+2y=8
$$

$$
3x-y=3
$$

Use:

$$
AX=B
$$

---

### Q12

Write the augmented matrix:

$$
x+2y=5
$$

$$
3x-y=7
$$

---

### Q13

Write the augmented matrix:

$$
2x-y+3z=7
$$

$$
x+4y-z=2
$$

$$
3x+y+2z=9
$$

---

### Q14

Identify whether the following system is:

- homogeneous
- non-homogeneous

$$
2x+3y-z=0
$$

$$
x-y+2z=0
$$

---

### Q15

Classify:

$$
x+2y=5
$$

$$
3x-y=7
$$

as homogeneous or non-homogeneous.

---

# 🟡 LEVEL 3 - NUMBER OF SOLUTIONS

### Q16

Determine whether the system has:

**unique solution / no solution / infinitely many solutions**

$$
x+y=5
$$

$$
x-y=1
$$

---

### Q17

Determine the number of solutions:

$$
x+y=4
$$

$$
x+y=9
$$

---

### Q18

Determine the number of solutions:

$$
x+y=5
$$

$$
2x+2y=10
$$

---

### Q19

Determine the number of solutions:

$$
2x+4y=8
$$

$$
x+2y=4
$$

---

### Q20

Determine the number of solutions:

$$
2x+4y=8
$$

$$
x+2y=7
$$

---

# 🟡 LEVEL 4 - SOLVING SYSTEMS DIRECTLY

### Q21

Solve:

$$
x+y=7
$$

$$
x-y=1
$$

---

### Q22

Solve:

$$
2x+y=7
$$

$$
x-y=2
$$

---

### Q23

Solve:

$$
3x+2y=12
$$

$$
x+y=5
$$

---

### Q24

Solve:

$$
x+y+z=6
$$

$$
x-y+z=4
$$

$$
2x+y-z=3
$$

---

### Q25

Solve:

$$
2x+y-z=3
$$

$$
x+2y+z=6
$$

$$
3x-y+2z=5
$$

---

# 🟠 LEVEL 5 - CRAMER'S RULE

Your course specifically includes Cramer's Rule for **order 2, order 3, and general order $n$**. `Pasted text.txt`

### Q26

Use Cramer's Rule to solve:

$$
2x+y=5
$$

$$
x-y=1
$$

---

### Q27

Use Cramer's Rule:

$$
3x+2y=8
$$

$$
x+y=3
$$

---

### Q28

Use Cramer's Rule:

$$
x+2y=5
$$

$$
3x+4y=11
$$

---

### Q29

Use Cramer's Rule to solve:

$$
x+y+z=6
$$

$$
2x-y+z=3
$$

$$
x+2y-z=2
$$

---

### Q30

For the system

$$
ax+by=e
$$

$$
cx+dy=f
$$

write the determinant $D$.

---

### Q31

For Cramer's Rule, what happens when

$$
D=0?
$$

Does the ordinary Cramer's Rule formula for a unique solution apply?

---

### Q32

For

$$
A=
\begin{bmatrix}
2&3\\
4&6
\end{bmatrix}
$$

determine whether Cramer's Rule can give a unique solution.

---

# 🔵 LEVEL 6 - INVERSE MATRIX METHOD

The course separately covers solving a system when the **coefficient matrix is invertible**. `Pasted text.txt`

### Q33

Given:

$$
AX=B
$$

write $X$ in terms of $A^{-1}$ and $B$.

---

### Q34

Solve using the inverse matrix method:

$$
2x+y=5
$$

$$
x+y=3
$$

---

### Q35

Solve:

$$
3x+2y=8
$$

$$
x+y=3
$$

using:

$$
X=A^{-1}B.
$$

---

### Q36

For

$$
A=
\begin{bmatrix}
1&2\\
2&4
\end{bmatrix},
$$

can the inverse method be used?

Explain why.

---

### Q37

If

$$
\det(A)\neq0,
$$

what can you conclude about:

1. $A^{-1}$?
2. The system $AX=B$?

---

# 🔵 LEVEL 7 - GAUSS ELIMINATION

This is a **very important section**. Your material explicitly includes homogeneous/non-homogeneous systems, REF/RREF, elementary row operations, row reduction and the Gauss elimination algorithm. `Pasted text.txt`

### Q38

Perform:

$$
R_2\rightarrow R_2-2R_1
$$

on:

$$
\begin{bmatrix}
1&2\\
2&5
\end{bmatrix}
$$

---

### Q39

Perform:

$$
R_3\rightarrow R_3-3R_1
$$

on:

$$
\begin{bmatrix}
1&2&3\\
0&1&4\\
3&5&10
\end{bmatrix}
$$

---

### Q40

Perform:

$$
R_2\rightarrow R_2+3R_1
$$

on:

$$
\begin{bmatrix}
1&2\\
4&5
\end{bmatrix}.
$$

---

### Q41

Reduce to REF:

$$
\begin{bmatrix}
1&1&5\\
2&3&8
\end{bmatrix}
$$

---

### Q42

Reduce to REF:

$$
\begin{bmatrix}
1&2&3\\
2&4&6\\
1&3&4
\end{bmatrix}
$$

---

### Q43

Solve using Gaussian elimination:

$$
x+y=5
$$

$$
2x+3y=13
$$

---

### Q44

Solve using Gaussian elimination:

$$
x+y+z=6
$$

$$
2x-y+z=3
$$

$$
x+2y-z=2
$$

---

# 🔴 LEVEL 8 - REF & RREF

### Q45

Is this matrix in REF?

$$
\begin{bmatrix}
1&2&3\\
0&1&4\\
0&0&1
\end{bmatrix}
$$

---

### Q46

Is this matrix in REF?

$$
\begin{bmatrix}
1&2&3\\
0&1&4\\
0&0&0
\end{bmatrix}
$$

---

### Q47

Is this matrix in RREF?

$$
\begin{bmatrix}
1&0&3\\
0&1&4\\
0&0&0
\end{bmatrix}
$$

---

### Q48

Is this matrix in RREF?

$$
\begin{bmatrix}
1&2&0\\
0&1&3\\
0&0&0
\end{bmatrix}
$$

---

### Q49

Convert:

$$
\begin{bmatrix}
1&2\\
2&4
\end{bmatrix}
$$

to RREF.

---

### Q50

Convert:

$$
\begin{bmatrix}
1&2&3\\
2&4&6\\
1&3&4
\end{bmatrix}
$$

to RREF.

---

# 🔴 LEVEL 9 - HOMOGENEOUS SYSTEMS

### Q51

Classify:

$$
2x+y=0
$$

$$
x-3y=0
$$

Is it homogeneous?

---

### Q52

Does every homogeneous system have at least one solution?

---

### Q53

What is the name of the solution:

$$
x=0,\quad y=0,\quad z=0?
$$

---

### Q54

Consider:

$$
x+y+z=0
$$

$$
2x+2y+2z=0.
$$

Does it have a unique solution or infinitely many solutions?

---

### Q55

Consider:

$$
x+y+z=0
$$

$$
2x+2y+2z=0
$$

$$
x-y=0.
$$

Determine the number of solutions.

---

### Q56

A homogeneous system has 3 variables and rank $2$.

Does it have:

**A.** No solution  
**B.** Exactly one solution  
**C.** Infinitely many solutions

---

# 🟣 LEVEL 10 - RANK + SYSTEM OF EQUATIONS

### Q57

A system has $n=3$ variables.

Given:

$$
\operatorname{rank}(A)=3
$$

and

$$
\operatorname{rank}([A|B])=3.
$$

How many solutions?

---

### Q58

For a system with 3 variables:

$$
\operatorname{rank}(A)=2
$$

$$
\operatorname{rank}([A|B])=2.
$$

How many solutions?

---

### Q59

For a system with 3 variables:

$$
\operatorname{rank}(A)=2
$$

$$
\operatorname{rank}([A|B])=3.
$$

How many solutions?

---

### Q60

For a system with 4 variables:

$$
\operatorname{rank}(A)=3
$$

$$
\operatorname{rank}([A|B])=3.
$$

How many solutions?

---

# 🧠 LEVEL 11 - RECOGNITION QUESTIONS

This section is **especially important for you**.

Don't solve anything. Just identify the method.

### Q61

> "Represent the following equations in matrix form."

What should you use?

---

### Q62

> "Find whether the system has a unique solution."

What concepts could you use?

---

### Q63

> "Solve using elementary row operations."

Which method?

---

### Q64

> "Convert the augmented matrix into reduced row echelon form."

Which method?

---

### Q65

> "Solve using Cramer's Rule."

What quantities do you calculate?

---

### Q66

> "Solve $AX=B$, where $A$ is invertible."

Which formula?

---

### Q67

> "Determine whether the system is homogeneous."

What do you inspect?

---

### Q68

> "The system has no solution."

What kind of row might appear after elimination?

---

### Q69

You obtain:

$$
[0\quad0\quad0\mid5].
$$

What does this mean?

---

### Q70

You obtain:

$$
[0\quad0\quad0\mid0].
$$

What does this mean?

---

# 🔥 LEVEL 12 - EXAM-STYLE MCQ

### Q71

Consider:

$$
x+y=5
$$

$$
2x+2y=10.
$$

The system has:

**A.** No solution  
**B.** Exactly one solution  
**C.** Infinitely many solutions  
**D.** Cannot determine

---

### Q72

Consider:

$$
x+y=5
$$

$$
2x+2y=12.
$$

The system has:

**A.** No solution  
**B.** Exactly one solution  
**C.** Infinitely many solutions  
**D.** Two solutions

---

### Q73

For an $m\times n$ coefficient matrix $A$, the maximum possible rank is:

**A.** $m+n$

**B.** $mn$

**C.** $\min(m,n)$

**D.** $\max(m,n)$

---

### Q74

Which row indicates an inconsistent system?

**A.**

$$
[1\quad2\mid5]
$$

**B.**

$$
[0\quad1\mid3]
$$

**C.**

$$
[0\quad0\mid0]
$$

**D.**

$$
[0\quad0\mid7]
$$

---

### Q75

For a homogeneous system $AX=0$:

**A.** It can never have a solution.

**B.** It always has the trivial solution.

**C.** It always has infinitely many solutions.

**D.** It always has a unique non-zero solution.

---

# 🔥 LEVEL 13 - EXAM-STYLE MSQ

### Q76

Which statements are correct?

**A.** Every homogeneous system has the trivial solution.

**B.** A system can have infinitely many solutions.

**C.** A system can have no solution.

**D.** A linear system can have exactly two solutions.

---

### Q77

Which operations are elementary row operations?

**A.** Interchanging two rows

**B.** Multiplying a row by a non-zero scalar

**C.** Adding a multiple of one row to another row

**D.** Multiplying an entire row by zero

---

### Q78

For an invertible square matrix $A$, which are true?

**A.**

$$
\det(A)\neq0
$$

**B.** $A^{-1}$ exists.

**C.** $AX=B$ has a unique solution for every $B$.

**D.** $\operatorname{rank}(A)<n$

---

# 💀 LEVEL 14 - FULL EXAM-STYLE QUESTIONS

### Q79

Solve using Gaussian elimination:

$$
x+2y+z=9
$$

$$
2x-y+3z=13
$$

$$
3x+y+2z=16.
$$

---

### Q80

Consider:

$$
\begin{bmatrix}
1&2&3\\
2&4&6\\
1&3&4
\end{bmatrix}.
$$

Find:

1. REF
2. RREF
3. Rank

---

### Q81

Consider the system:

$$
x+y+z=6
$$

$$
2x+2y+2z=12
$$

$$
x-y+z=4.
$$

Determine whether it has:

- no solution
- unique solution
- infinitely many solutions.

---

### Q82

Consider:

$$
x+y+z=3
$$

$$
2x+2y+2z=7
$$

$$
3x-y+z=5.
$$

Determine whether the system is consistent.

---

### Q83 - Cramer's Rule

Solve using Cramer's Rule:

$$
2x+y+z=8
$$

$$
x-y+2z=3
$$

$$
3x+2y-z=4.
$$

---

### Q84 - Inverse Method

Solve using:

$$
X=A^{-1}B
$$

$$
2x+y=7
$$

$$
x+2y=8.
$$

---

# 🏆 LEVEL 15 - MASTER EXAM QUESTIONS

These combine several Chapter 2 concepts.

### Q85

Consider:

$$
A=
\begin{bmatrix}
1&2\\
2&4
\end{bmatrix}.
$$

Determine:

1. $\det(A)$
2. rank$(A)$
3. whether $A$ is invertible
4. whether $AX=B$ has a unique solution for every $B$
5. whether Cramer's Rule can be used for a unique solution.

---

### Q86

Consider the system:

$$
x+y+z=6
$$

$$
2x+2y+2z=12
$$

$$
x+2y+3z=14.
$$

Use the augmented matrix and row reduction to determine:

1. Rank of $A$
2. Rank of $[A|B]$
3. Number of solutions
4. General solution, if infinitely many.

---

### Q87

Consider:

$$
x+y+z=6
$$

$$
2x+2y+2z=13
$$

$$
x+2y+3z=14.
$$

Use row reduction and determine exactly **why** the system has no solution.

---

### Q88

A system has 4 variables.

After row reduction, its augmented matrix becomes:

$$
\begin{bmatrix}
1&0&2&0&|&5\\
0&1&3&0&|&4\\
0&0&0&1&|&2\\
0&0&0&0&|&0
\end{bmatrix}.
$$

Determine:

1. Rank
2. Number of pivot variables
3. Number of free variables
4. Whether the solution is unique or infinite
5. General form of the solution.

---

### Q89

A system has 3 variables and its RREF is:

$$
\begin{bmatrix}
1&0&2&|&3\\
0&1&-1&|&4\\
0&0&0&|&0
\end{bmatrix}.
$$

Find:

1. Rank
2. Pivot variables
3. Free variables
4. General solution
5. Number of solutions.

---

# 🧠 Q90 - THE MOST IMPORTANT CONCEPT QUESTION

Without calculating anything, match the condition with the result.

For a system with $n$ variables:

### Case A

$$
\operatorname{rank}(A)
=
\operatorname{rank}([A|B])
=n
$$

### Case B

$$
\operatorname{rank}(A)
=
\operatorname{rank}([A|B])
<n
$$

### Case C

$$
\operatorname{rank}(A)
\neq
\operatorname{rank}([A|B])
$$

Match each with:

1. Unique solution
2. Infinitely many solutions
3. No solution

---

# 🎯 YOUR CHAPTER 2 EXAM CHEAT MAP

Memorize the **recognition**, not just formulas:

| If question says... | Think... |
|---|---|
| Write equations as $AX=B$ | Matrix representation |
| Write augmented matrix | $[A|B]$ |
| Homogeneous | $AX=0$ |
| Solve using determinants | Cramer's Rule |
| $A^{-1}$ given/exists | $X=A^{-1}B$ |
| Elementary row operations | Gaussian elimination |
| Row echelon form | REF |
| Reduced row echelon form | RREF |
| Find number of solutions | Rank comparison |
| $0=5$ row | No solution |
| $0=0$ row | No new constraint |
| Rank = number of pivots | Rank |
| Free variables present + consistent | Infinite solutions |
| Rank = number of variables + consistent | Unique solution |

### The one table you absolutely need:

$$
\boxed{
\begin{array}{c|c}
\text{Condition}&\text{Solution}\\
\hline
r_A=r_{aug}=n&\text{Unique}\\
r_A=r_{aug}<n&\text{Infinitely many}\\
r_A\neq r_{aug}&\text{No solution}
\end{array}}
$$

This chapter is especially worth practicing because your earlier mistakes were mainly **classification mistakes**, not arithmetic mistakes. So for this set, I want you to first master **“What is the question asking me to identify?”** and only then calculate.

**Start with Q1-20. Send your answers, and I'll mark them before you move to the Cramer's Rule/Gaussian-elimination section.**

## Prompt:
12/09/2026, 23:50:31

Practice Set 2 Answers: 
Q.1 - Yes
Q.2 - No (Its quadratic Eq)
Q.3 - Yes
Q.4 - Yes
Q.5 - x=3
Q.6 - x=5
Q.7 - 2/3+4
Q.8 - 3 
Q.9 - 2
Q.10 - [2 3 \n 4 -1 | 7 \n 5] I know i wrote Aug matrix here 
Q.11 - [1 2 \n 3 -1 | 8\n 3] I know i wrote Aug matrix here 
Q.12 - [1 2 \n 3 -1 | 5\n7] I know i wrote Aug matrix here 
Q.13 - [2 -1 3 \n 1 4 -1 \n 3 1 2 | 7\n2\n9|
Q.14 - homogeneous  
Q.15 - non-homogeneous
Q.16 - unique solution  
Q.17 - no solution  
Q.18 - infinitely many solutions  
Q.19 - infinitely many solutions  
Q.20 - unique solution 
Q.21 - x=4 & y=3
Q.22 - x=3 & y=1
Skipping already solved 
Q.71 - infinitely many solutions  
Q.72 No solution  
Q.73 - min(m,n)  
Q.74 - C
Q.75 - B
Q.76 - A,B,C
Q.78 - 
Lets start Chapter 3 Practice Question set. 
Note : I need to practice all chapter question overnight because tomorrow is my exam.

## Response:
12/09/2026, 23:50:33 · gpt-5-6

Good. Since your exam is **tomorrow**, we should switch to **high-speed exam mode**: cover the entire Chapter 3 from basic → PYQ-level → exam-style, but avoid spending time on unnecessary theory.

I’ll also check your Chapter 2 answers later, but **Chapter 3 first** as requested.

# 📘 Chapter 3 — Complete Practice Set
### Basic → Concept → Application → Exam Style

I’m keeping the same progression style we used for Chapters 1 and 2.

---

## 🟢 LEVEL 1 — Basic Concept Recognition

### Q1.
What is the derivative of

$$
f(x)=x^5
$$

### Q2.
Find

$$
\frac{d}{dx}(3x^4-5x^2+7)
$$

### Q3.
Find

$$
\frac{d}{dx}(e^x)
$$

### Q4.
Find

$$
\frac{d}{dx}(\ln x)
$$

### Q5.
Find

$$
\frac{d}{dx}(\sin x)
$$

### Q6.
Find

$$
\frac{d}{dx}(\cos x)
$$

### Q7.
Find

$$
\frac{d}{dx}(x^2e^x)
$$

**Concept:** Product Rule.

### Q8.
Find

$$
\frac{d}{dx}(x^2+1)^5
$$

**Concept:** Chain Rule.

---

# 🟢 LEVEL 2 — Partial Derivatives

Let

$$
f(x,y)=x^2+3xy+y^2
$$

### Q9.
Find

$$
\frac{\partial f}{\partial x}
$$

### Q10.
Find

$$
\frac{\partial f}{\partial y}
$$

---

Let

$$
f(x,y)=x^3y^2+4xy+7
$$

### Q11.
Find

$$
\frac{\partial f}{\partial x}
$$

### Q12.
Find

$$
\frac{\partial f}{\partial y}
$$

---

## 🔵 LEVEL 3 — Second-Order Partial Derivatives

Let

$$
f(x,y)=x^3+3x^2y+xy^2+y^3
$$

### Q13.
Find

$$
f_x
$$

### Q14.
Find

$$
f_y
$$

### Q15.
Find

$$
f_{xx}
$$

### Q16.
Find

$$
f_{yy}
$$

### Q17.
Find

$$
f_{xy}
$$

### Q18.
Find

$$
f_{yx}
$$

---

# 🔵 LEVEL 4 — Gradient

For

$$
f(x,y)=x^2+xy+y^2
$$

### Q19.
Find the gradient

$$
\nabla f
$$

### Q20.
Find $\nabla f$ at

$$
(1,2)
$$

---

For

$$
f(x,y,z)=x^2+y^2+z^2+xyz
$$

### Q21.
Find

$$
\nabla f
$$

### Q22.
Find the gradient at

$$
(1,1,1)
$$

---

# 🟡 LEVEL 5 — Directional Derivative

### Q23.
Find the directional derivative of

$$
f(x,y)=x^2+y^2
$$

at $(1,2)$ in the direction

$$
\mathbf v=(3,4)
$$

**Important:** Normalize the direction vector first.

---

### Q24.
Find the directional derivative of

$$
f(x,y)=x^2y+y^3
$$

at

$$
(1,1)
$$

in the direction

$$
\mathbf v=(1,1)
$$

---

### Q25.
Find the directional derivative of

$$
f(x,y)=xe^y
$$

at $(1,0)$ in direction

$$
(4,3)
$$

---

# 🟡 LEVEL 6 — Maximum Directional Derivative

### Q26.
For

$$
f(x,y)=x^2+3y^2
$$

find the **maximum directional derivative** at

$$
(1,1)
$$

---

### Q27.
For

$$
f(x,y)=x^2+xy+y^2
$$

find the maximum directional derivative at

$$
(1,2)
$$

---

### Q28.
What direction gives the **maximum rate of increase** of a scalar function?

A. Direction perpendicular to gradient  
B. Direction of gradient  
C. Direction opposite gradient  
D. Any direction

---

### Q29.
What is the maximum possible directional derivative at a point?

A. $0$  
B. $-|\nabla f|$  
C. $|\nabla f|$  
D. $1$

---

# 🟠 LEVEL 7 — Steepest Descent

This is especially important because your previous-year paper includes **steepest descent**.

### Q30.
For

$$
f(x,y)=x^2+y^2
$$

at $(2,3)$:

1. Find $\nabla f$
2. Find the direction of steepest ascent.
3. Find the direction of steepest descent.
4. Find the maximum rate of increase.

---

### Q31.
For

$$
f(x,y)=x^2+4y^2
$$

at $(1,2)$, find the **unit vector in the direction of steepest descent**.

---

### Q32.
If

$$
\nabla f=(3,4)
$$

at a point, find:

1. Maximum directional derivative.
2. Unit direction of steepest ascent.
3. Unit direction of steepest descent.

---

# 🟠 LEVEL 8 — Tangent Plane

For

$$
z=x^2+y^2
$$

### Q33.
Find the tangent plane at

$$
(1,2,5)
$$

---

For

$$
z=x^2+xy+y^2
$$

### Q34.
Find the tangent plane at

$$
(1,1,3)
$$

---

# 🔴 LEVEL 9 — Critical Points

### Q35.
Find the critical point(s) of

$$
f(x,y)=x^2+y^2-4x-6y
$$

---

### Q36.
Find the critical point(s) of

$$
f(x,y)=x^2+y^2
$$

---

### Q37.
Find the critical point(s) of

$$
f(x,y)=x^2-y^2
$$

---

# 🔴 LEVEL 10 — Classification of Critical Points

For classification, remember the important quantity:

$$
D=f_{xx}f_{yy}-(f_{xy})^2
$$

### Q38.
For

$$
f(x,y)=x^2+y^2
$$

classify the critical point.

---

### Q39.
For

$$
f(x,y)=x^2-y^2
$$

classify the critical point.

---

### Q40.
For

$$
f(x,y)=-x^2-y^2
$$

classify the critical point.

---

### Q41.
If at a critical point:

$$
D>0,\qquad f_{xx}>0
$$

what type of point is it?

A. Local maximum  
B. Local minimum  
C. Saddle point  
D. Cannot determine

---

### Q42.
If

$$
D>0,\qquad f_{xx}<0
$$

what type of point?

---

### Q43.
If

$$
D<0
$$

what type of point?

---

### Q44.
If

$$
D=0
$$

what can you conclude?

---

# 🔴 LEVEL 11 — Mixed Concept Recognition

### Q45.
A question asks:

> “Find the rate of change of $f(x,y)$ in the direction of vector $(3,4)$.”

Which concept?

A. Gradient  
B. Directional derivative  
C. Hessian  
D. Determinant

---

### Q46.
A question asks:

> “In which direction does the function decrease most rapidly?”

Which concept?

A. Gradient  
B. Negative gradient  
C. Hessian  
D. Partial derivative only

---

### Q47.
A question asks:

> “Find the maximum rate at which $f$ increases.”

Which quantity do you calculate?

---

### Q48.
A question asks:

> “Find all points where the gradient is zero.”

What are you looking for?

A. Eigenvalues  
B. Critical points  
C. Direction vectors  
D. Determinants

---

# 🔴 LEVEL 12 — Exam-Style Numerical Questions

### Q49.

Given

$$
f(x,y)=x^2y+2xy^2
$$

find

$$
\nabla f(1,2)
$$

---

### Q50.

For

$$
f(x,y)=x^2+2xy+3y^2
$$

find the directional derivative at $(1,1)$ in direction

$$
(3,4)
$$

---

### Q51.

For

$$
f(x,y)=x^2+xy+y^2
$$

at $(1,1)$, find the direction of **steepest descent**.

---

### Q52.

For

$$
f(x,y)=x^2+4y^2-2x-8y
$$

find the critical point and classify it.

---

### Q53.

For

$$
f(x,y)=x^2-y^2+4x+6y
$$

find the critical point and classify it.

---

# 🔥 LEVEL 13 — MCQ Exam Style

### Q54.

If

$$
\nabla f=(6,8)
$$

then the maximum directional derivative is:

A. 8  
B. 10  
C. 14  
D. 2

---

### Q55.

The direction of steepest descent is:

A. $\nabla f$  
B. $-\nabla f$  
C. $|\nabla f|$  
D. $0$

---

### Q56.

The gradient vector is always:

A. Parallel to level curve  
B. Perpendicular to level curve  
C. Zero  
D. A scalar

---

### Q57.

If

$$
\nabla f(a,b)=0
$$

then $(a,b)$ is:

A. Always a minimum  
B. Always a maximum  
C. A critical point  
D. Always a saddle point

---

### Q58.

For a differentiable function, the directional derivative in unit direction $\mathbf u$ is:

A. $\nabla f+\mathbf u$  
B. $\nabla f\cdot\mathbf u$  
C. $\nabla f/\mathbf u$  
D. $|\mathbf u|$

---

# 🔥 LEVEL 14 — MSQ

### Q59.
Which statements about gradient are correct?

A. Gradient contains partial derivatives.  
B. Gradient points in direction of maximum increase.  
C. Gradient is perpendicular to level curves.  
D. Negative gradient gives steepest descent.

---

### Q60.
For a directional derivative:

A. Direction vector should normally be converted to a unit vector.  
B. It is based on the gradient.  
C. Maximum directional derivative is $|\nabla f|$.  
D. Minimum directional derivative is $-|\nabla f|$.

---

# 🚨 LEVEL 15 — MASTER EXAM QUESTIONS

These are the questions I want you to be able to solve before sleeping.

### Q61.

Given

$$
f(x,y)=x^3+3xy^2
$$

at the point

$$
(1,2)
$$

find:

1. $f_x$
2. $f_y$
3. $\nabla f(1,2)$
4. Maximum directional derivative.
5. Direction of steepest ascent.
6. Direction of steepest descent.

---

### Q62.

Given

$$
f(x,y)=x^2+2xy+2y^2
$$

at $(1,1)$, find:

1. Gradient.
2. Directional derivative in direction $(3,4)$.
3. Maximum directional derivative.
4. Direction of steepest descent.

---

### Q63.

Find and classify all critical points of

$$
f(x,y)=x^3+y^3-3x-3y.
$$

---

### Q64.

Find the tangent plane to

$$
z=x^2+xy+y^2
$$

at

$$
(1,2,7).
$$

---

### Q65. 🔥 Full Exam Question

Let

$$
f(x,y)=x^2+xy+y^2-4x-5y.
$$

Find:

**(a)** $f_x,f_y$

**(b)** all critical points

**(c)** $f_{xx},f_{yy},f_{xy}$

**(d)** $D$

**(e)** classify the critical point

---

# ⚡ 30-SECOND CHAPTER 3 RECOGNITION MAP

Memorize this tonight:

| Question wording | Immediately think |
|---|---|
| Rate of change in a direction | **Directional derivative** |
| Direction of maximum increase | **Gradient** |
| Maximum rate of increase | **$|\nabla f|$** |
| Decreases most rapidly | **$-\nabla f$** |
| Unit direction | **Normalize vector** |
| Find gradient | **Partial derivatives** |
| Gradient = 0 | **Critical point** |
| Classify critical point | **$D=f_{xx}f_{yy}-f_{xy}^2$** |
| $D>0,f_{xx}>0$ | **Local minimum** |
| $D>0,f_{xx}<0$ | **Local maximum** |
| $D<0$ | **Saddle point** |
| Tangent plane | **Partial derivatives + tangent-plane formula** |
| Function of $x,y$ | **Partial derivatives** |
| Product of functions | **Product rule** |
| Function inside another function | **Chain rule** |

### 🚨 Your overnight strategy

Don't try to solve all 65 questions equally.

**Priority 1:** Q1–25 → fundamentals  
**Priority 2:** Q26–32 → directional derivative + steepest descent  
**Priority 3:** Q35–44 → critical points  
**Priority 4:** Q49–65 → exam-style

And because you said you need to cover **all chapters overnight**, don't get stuck for 20 minutes on one question. **Send me your answers in batches (e.g. Q1–20), and I'll rapidly mark ✅/❌ + correct only the concepts you're getting wrong.**

## Prompt:
13/09/2026, 01:35:50

Q.1 = 5x^4
Q.2 = 12x^3 - 10x
Q.3 = e^x
Q.4 = 1/x
Q.5 = cosx
Q.6 = -sinx
Q.7 = e^x(2x+x^2)
Q.8 = 10x(x^2+1)^4
Q.9 = x = 2x+3y 
Q.10 = y = 3y + 2y
Q.11 = 3x^2y^2 + 4y
Q.12 = 2yx^3 + 4x
Q.13  = 3x^2 + 6xy +y^2
Q.14 = 3x^2 + 2xy + 3y^2
Q.15 = 6x+6y
Q,16 = 2x+6y
Q.17 = 6x+2y
Q.18 = 6x+2y
Q.19 = (2x+y, x+2y) 
Q.20 (4,5)
Q.21 = fx = 2x+zy, fy = 2y+xz, fz = 2z+xy  
Q.22  = (3,3,3)
Q.23 = 22/7 = 4.4
Q.24 = 3root2
Q.25 = 7/5
Q.26 = 2root10
Q.27 = root41
Q.28 = B
Q.29 = C
Q.30 = 1.= (4,6) 2. 2root13, 3root13 3. -2root13, -3root13 4. 7.21
start Chapter 4 Practice with important questions from chapter 10

## Response:
13/09/2026, 01:35:52 · gpt-5-6

> **Located and searched syllabus Chapters 4 and 10 practice questions**
>
> 
>
> Worked for 10s

Yes. Since your exam is **tomorrow**, I’ll keep this in **exam-survival mode**: important concepts first, then direct numericals, then exam-style/MSQ.

One important correction before moving on: a few of your Chapter 3 answers need fixing, especially **Q9, Q10, Q13, Q14, Q17/Q18, Q20, Q23-27**. We can do a rapid correction pass later; don't spend time on it now.

For Chapter 4, the material I found identifies it as **Basis and Dimension**, beginning with **linear combinations, linear dependence/independence, span, basis and dimension**. `M2_LINEARALGEBRA.pdf`

# 📘 CHAPTER 4 - BASIS & DIMENSION
## Complete Practice Set: Basic → Exam Style

### 🔥 Priority
If time becomes very short, focus on:

**Q1-15 → Q21-35 → Q41-55 → Q61-70**

---

# 🟢 LEVEL 1 - Linear Combination

### Q1.
Determine whether

$$
(5,7)
$$

is a linear combination of

$$
v_1=(1,2),\qquad v_2=(2,1).
$$

---

### Q2.
Find $a,b$ such that

$$
a(1,2)+b(2,1)=(5,4).
$$

---

### Q3.
Express

$$
(4,5)
$$

as a linear combination of

$$
(1,2),\quad(2,1).
$$

---

### Q4.
Can

$$
(3,6)
$$

be expressed as a linear combination of

$$
(1,2)
$$

and

$$
(2,4)?
$$

Give a reason.

---

### Q5.
Find $a,b,c$ such that

$$
a(1,0,1)+b(0,1,1)+c(1,1,0)=(2,3,4).
$$

---

# 🟢 LEVEL 2 - Linear Dependence / Independence

### Q6.
Determine whether

$$
(1,2),\;(2,4)
$$

are linearly dependent or independent.

---

### Q7.
Determine whether

$$
(1,0),\;(0,1)
$$

are linearly dependent or independent.

---

### Q8.
Determine whether

$$
(1,2,3),\;(2,4,6)
$$

are linearly dependent or independent.

---

### Q9.
Determine whether

$$
(1,0,0),\;(0,1,0),\;(0,0,1)
$$

are linearly independent.

---

### Q10.
Determine whether

$$
(1,2,3),\;(2,3,4),\;(3,5,7)
$$

are linearly dependent or independent.

---

### Q11.
If

$$
v_3=2v_1-3v_2,
$$

are

$$
v_1,v_2,v_3
$$

linearly dependent or independent?

---

### Q12.
If one vector in a set can be expressed as a linear combination of the remaining vectors, what can you immediately conclude?

---

# 🟡 LEVEL 3 - Span

### Q13.
What does it mean for a set of vectors to **span** $\mathbb R^2$?

---

### Q14.
Do

$$
(1,0),\;(0,1)
$$

span $\mathbb R^2$?

---

### Q15.
Do

$$
(1,2),\;(2,4)
$$

span $\mathbb R^2$?

---

### Q16.
Do the vectors

$$
(1,2),\;(2,3)
$$

span $\mathbb R^2$?

---

### Q17.
Determine whether

$$
(1,0,0),\;(0,1,0),\;(0,0,1)
$$

span $\mathbb R^3$.

---

### Q18.
Can two vectors span $\mathbb R^3$?

Answer **Yes/No** with reason.

---

# 🟡 LEVEL 4 - Basis

### Q19.
What are the two conditions required for a set of vectors to be a **basis**?

---

### Q20.
Is

$$
\{(1,0),(0,1)\}
$$

a basis for $\mathbb R^2$?

---

### Q21.
Is

$$
\{(1,2),(2,4)\}
$$

a basis for $\mathbb R^2$?

Explain.

---

### Q22.
Is

$$
\{(1,0,0),(0,1,0),(0,0,1)\}
$$

a basis for $\mathbb R^3$?

---

### Q23.
Determine whether

$$
\{(1,1),(1,-1)\}
$$

is a basis for $\mathbb R^2$.

---

### Q24.
Determine whether

$$
\{(1,2,3),(2,4,6),(1,1,1)\}
$$

is a basis for $\mathbb R^3$.

---

# 🟠 LEVEL 5 - Finding a Basis

### Q25.
Find a basis for the span of

$$
(1,2),\;(2,4),\;(3,6).
$$

---

### Q26.
Find a basis for the span of

$$
(1,0,0),\;(0,1,0),\;(1,1,0).
$$

---

### Q27.
Find a basis for

$$
W=\{(x,y,z):x+y+z=0\}.
$$

---

### Q28.
Find a basis for

$$
W=\{(x,y,z):x-y=0\}.
$$

---

### Q29.
Find a basis for

$$
W=\{(x,y,z):x+y=0,\;z=0\}.
$$

---

# 🔵 LEVEL 6 - Dimension

### Q30.
What is the dimension of $\mathbb R^2$?

### Q31.
What is the dimension of $\mathbb R^3$?

### Q32.
What is the dimension of the vector space of all $2\times2$ matrices?

### Q33.
What is the dimension of the vector space of all $3\times3$ matrices?

### Q34.
Find the dimension of

$$
W=\{(x,y,z):x+y+z=0\}.
$$

### Q35.
Find the dimension of

$$
W=\{(x,y,z):x-y=0\}.
$$

---

# 🔵 LEVEL 7 - Basis + Dimension Combined

### Q36.
Let

$$
W=\operatorname{span}\{(1,2,3),(2,4,6),(1,0,1)\}.
$$

Find:

1. A basis of $W$
2. $\dim(W)$

---

### Q37.
Let

$$
W=\operatorname{span}\{(1,0,1),(0,1,1),(1,1,2)\}.
$$

Find the dimension of $W$.

---

### Q38.
Determine whether

$$
\{(1,2,3),(2,1,3),(3,3,6)\}
$$

is a basis of $\mathbb R^3$.

---

### Q39.
Find a basis and dimension of

$$
W=\{(x,y,z):x+y+z=0\}.
$$

---

### Q40.
Find a basis and dimension of

$$
W=\{(x,y,z):x+2y-z=0\}.
$$

---

# 🔴 LEVEL 8 - Exam-Style Concept Questions

### Q41.
If a set of $n$ vectors in $\mathbb R^n$ is linearly independent, then the set:

A. Cannot span $\mathbb R^n$  
B. Spans $\mathbb R^n$  
C. Contains zero vector  
D. Is dependent

---

### Q42.
If a set contains the zero vector, then the set is:

A. Independent  
B. Dependent  
C. A basis  
D. Orthogonal

---

### Q43.
A basis must be:

A. Linearly independent only  
B. Spanning only  
C. Both linearly independent and spanning  
D. Orthogonal

---

### Q44.
A vector space of dimension $n$ can have a basis containing:

A. Less than $n$ vectors  
B. Exactly $n$ vectors  
C. More than $n$ vectors  
D. Any number of vectors

---

### Q45.
If three vectors in $\mathbb R^2$ are given, they must be:

A. Linearly independent  
B. Linearly dependent  
C. A basis  
D. Orthogonal

---

# 🔴 LEVEL 9 - MSQ

### Q46.
Which statements are correct?

A. Every basis is linearly independent.  
B. Every basis spans the vector space.  
C. A basis can contain the zero vector.  
D. All bases of a finite-dimensional vector space have the same number of vectors.

---

### Q47.
Which sets can be bases of $\mathbb R^2$?

A.

$$
\{(1,0),(0,1)\}
$$

B.

$$
\{(1,2),(2,4)\}
$$

C.

$$
\{(1,1),(1,-1)\}
$$

D.

$$
\{(1,0),(0,0)\}
$$

---

### Q48.
Which statements are true?

A. Two independent vectors in $\mathbb R^2$ form a basis of $\mathbb R^2$.

B. Three vectors in $\mathbb R^2$ must be dependent.

C. Four vectors in $\mathbb R^3$ must be dependent.

D. Two vectors can form a basis of $\mathbb R^3$.

---

# 🔥 LEVEL 10 - High-Probability Numerical Questions

### Q49.

Determine whether the vectors

$$
v_1=(1,2,1),\quad
v_2=(2,1,3),\quad
v_3=(3,3,4)
$$

are linearly dependent or independent.

---

### Q50.

Determine whether

$$
v_1=(1,2,3),\quad
v_2=(2,4,6),\quad
v_3=(3,1,2)
$$

are linearly independent.

---

### Q51.

Find a basis and dimension of

$$
W=\operatorname{span}
\{(1,2,3),(2,4,6),(1,1,1)\}.
$$

---

### Q52.

Find a basis and dimension of

$$
W=\{(x,y,z)\in\mathbb R^3:x+2y+3z=0\}.
$$

---

### Q53.

Find a basis and dimension of

$$
W=\{(x,y,z)\in\mathbb R^3:x-y=0,\;y-z=0\}.
$$

---

# 🚨 LEVEL 11 - PYQ-Type Questions

The supplied material includes questions around identifying spans/subspaces and basis/dimension, so these are particularly worth practicing. `M2_LINEARALGEBRA.pdf`

### Q54.

Let

$$
v_1=(1,2,3),\quad
v_2=(2,4,6),\quad
v_3=(1,1,0).
$$

Find the dimension of

$$
\operatorname{span}\{v_1,v_2,v_3\}.
$$

---

### Q55.

Find the dimension of

$$
W=\{(x,y,z,w)\mid
x+y=z+w,\;
x+w=y+z\}.
$$

---

### Q56.

Find a basis for

$$
W=\{(x,y,z)\mid x+y+z=0\}.
$$

---

### Q57.

Let

$$
U=\operatorname{span}
\{(1,0,-1),(0,1,-3)\}.
$$

Find whether

$$
(2,3,-11)
$$

belongs to $U$.

---

### Q58.

Let

$$
U=\operatorname{span}
\{(1,2,3),(2,4,6)\}.
$$

Find the dimension of $U$.

---

# 🔥 LEVEL 12 - MASTER QUESTIONS

### Q59.

Given

$$
S=\{(1,2,3),(2,4,6),(1,0,1),(3,4,7)\},
$$

find:

1. Whether $S$ is linearly independent.
2. A basis for $\operatorname{span}(S)$.
3. Dimension of $\operatorname{span}(S)$.

---

### Q60.

Let

$$
W=\{(x,y,z,w)\in\mathbb R^4:
x+y=0,\quad z+w=0\}.
$$

Find:

1. A basis of $W$.
2. $\dim(W)$.

---

### Q61.

Let

$$
W=\{(x,y,z)\in\mathbb R^3:
x+y+z=0\}.
$$

Find:

1. A basis.
2. Dimension.
3. Whether $(1,2,-3)\in W$.
4. Whether $(1,2,3)\in W$.

---

### Q62. 🔥 Exam-Level

Determine whether the following vectors form a basis of $\mathbb R^3$:

$$
(1,2,3),\quad
(0,1,2),\quad
(2,3,5).
$$

Show your reasoning.

---

### Q63. 🔥 Exam-Level

Find all values of $k$ for which

$$
(1,2,3),\quad
(2,4,k),\quad
(3,6,9)
$$

are linearly dependent.

---

### Q64. 🔥 Exam-Level

Find a basis and dimension of the solution space of

$$
x+y+z=0.
$$

Then determine whether the solution

$$
(2,-5,3)
$$

belongs to this space.

---

### Q65. 🚨 FINAL MASTER

Let

$$
S=\{(1,2,0),(2,1,1),(3,3,1)\}.
$$

Determine:

**(a)** Is $S$ linearly independent?

**(b)** Does $S$ span $\mathbb R^3$?

**(c)** Is $S$ a basis of $\mathbb R^3$?

**(d)** Find $\dim(\operatorname{span}S)$.

---

# ⚡ CHAPTER 4 - EXAM RECOGNITION MAP

Memorize this rather than trying to memorize dozens of solutions:

| If question says... | Think... |
|---|---|
| "linear combination" | Solve coefficients |
| "can $v$ be expressed using..." | Linear combination |
| "linearly dependent" | Check $c_1v_1+\cdots+c_nv_n=0$ |
| "linearly independent" | Only trivial solution |
| "span" | Can generate every vector in space? |
| "basis" | **Independent + Spanning** |
| "find basis" | Remove redundant vectors |
| "dimension" | Number of vectors in a basis |
| Zero vector included | **Dependent** |
| More than $n$ vectors in $\mathbb R^n$ | **Dependent** |
| $n$ independent vectors in $\mathbb R^n$ | **Basis** |
| $n$ spanning vectors in $\mathbb R^n$ | **Basis** |

### 🚨 Most important relationship

$$
\boxed{\text{Basis}=\text{Linear Independence}+\text{Spanning}}
$$

and

$$
\boxed{\dim(V)=\text{number of vectors in any basis of }V}
$$

---

## ⏱️ Since your exam is tomorrow

Don't attempt Q1-65 sequentially if time is tight.

**Do these first:**

**Q1-12 → understand linear combination/dependence**

**Q19-29 → basis**

**Q30-40 → dimension**

**Q41-48 → MCQ/MSQ**

**Q49-65 → exam-level**

Send me your answers **in batches of 10-15**. I'll mark them extremely quickly and explain only the mistakes so we can get through the remaining chapters tonight.

## Prompt:
13/09/2026, 02:48:28

move to next chapter practice important only question

## Response:
13/09/2026, 02:48:29 · gpt-5-6

Absolutely. Since you're doing **overnight revision**, we'll skip the long sets and take only the **highest-priority questions** from the next chapter.

# 📘 Next Chapter - Important Questions Only

## 🟢 Must-Do Basics

### Q1.
Determine whether the following set is a vector subspace:

$$
W=\{(x,y,z)\in\mathbb R^3:x+y+z=0\}
$$

---

### Q2.
Determine whether

$$
W=\{(x,y,z)\in\mathbb R^3:x\geq0\}
$$

is a subspace of $\mathbb R^3$.

Give the reason for your answer.

---

### Q3.
Determine whether

$$
W=\{(x,y)\in\mathbb R^2:x+y=1\}
$$

is a subspace.

---

## 🔥 Important Concept Questions

### Q4.
Which of the following are subspaces of $\mathbb R^2$?

A. $\{(x,y):x+y=0\}$

B. $\{(x,y):x+y=1\}$

C. $\{(x,y):y=2x\}$

D. $\{(x,y):x\geq0\}$

---

### Q5.
What are the **three conditions** that must be satisfied for $W$ to be a vector subspace?

---

### Q6.
Why must a subspace contain the zero vector?

---

## 🔵 Exam-Style

### Q7.
Determine whether

$$
W=\{(x,y,z):x-y+2z=0\}
$$

is a subspace of $\mathbb R^3$.

If yes, find its dimension.

---

### Q8.
Determine whether

$$
W=\{(x,y,z):x+y=0,\;y-z=0\}
$$

is a subspace of $\mathbb R^3$.

Find a basis and dimension.

---

### Q9.
Let

$$
W=\{(x,y,z)\in\mathbb R^3:x+y+z=0\}.
$$

Find a basis for $W$.

---

### Q10. 🔥
Determine whether

$$
W=\{(x,y,z)\in\mathbb R^3:x\geq z\}
$$

is a subspace.

This is particularly important because the provided material contains this exact type of **“$x\geq z$” non-subspace** question. `M2_LINEARALGEBRA.pdf`

---

# 🚨 Highest Priority

If you have very little time, solve only:

**Q2 → Q3 → Q4 → Q7 → Q8 → Q10**

### Recognition trick

- Equation like $x+y+z=0$ → **likely subspace**
- Equation like $x+y=1$ → **NOT subspace** because zero vector fails
- Inequality like $x\geq0$ or $x\geq z$ → **usually NOT subspace** because scalar multiplication can fail
- Once confirmed subspace → find **basis + dimension**

Send your answers to **Q1-10**, and I'll immediately mark them and move you to the **next chapter**.

## Prompt:
13/09/2026, 02:55:06

move to next chapter practice important only question

## Response:
13/09/2026, 02:55:07 · gpt-5-6

Yes. We now move to **Chapter 5 - Rank and Nullity of a Matrix**. The PDF explicitly organizes this chapter into **Rank of a Matrix, Nullity, and the Rank-Nullity Theorem**. `Pasted text.txt`

Since your exam is tomorrow, I’ll give you **only the high-priority questions**-the ones most worth practicing.

# Chapter 5 - Rank & Nullity
## 🔥 Important Exam Practice

### First: remember these 4 things

| If question asks... | Think... |
|---|---|
| Rank of matrix | Number of pivots / non-zero rows after row reduction |
| Null space | Solve **AX = 0** |
| Nullity | Number of free variables |
| Rank + Nullity | **Number of columns** |

---

## 🟢 Level 1 - Rank Basics

### Q1 ⭐
Find the rank of

$$
A=
\begin{bmatrix}
1&2\\
2&4
\end{bmatrix}
$$

---

### Q2 ⭐
Find the rank of

$$
A=
\begin{bmatrix}
1&2&3\\
0&1&2\\
0&0&1
\end{bmatrix}
$$

---

### Q3 ⭐
Find the rank of

$$
A=
\begin{bmatrix}
1&2&3\\
2&4&6\\
3&6&9
\end{bmatrix}
$$

**Hint:** Look for dependent rows before doing lengthy calculations.

---

### Q4
Find the rank of

$$
A=
\begin{bmatrix}
1&2&3\\
2&5&8\\
1&3&5
\end{bmatrix}
$$

Use row reduction.

---

# 🟡 Level 2 - Rank by Row Reduction

### Q5 ⭐⭐

Find the rank of

$$
A=
\begin{bmatrix}
1&2&3\\
2&4&7\\
3&6&10
\end{bmatrix}
$$

Show the row operations.

---

### Q6 ⭐⭐

Find the rank of

$$
A=
\begin{bmatrix}
1&2&1\\
2&4&2\\
1&1&2
\end{bmatrix}
$$

---

### Q7 ⭐⭐

Find the rank of

$$
A=
\begin{bmatrix}
1&2&3\\
2&4&6\\
1&3&4
\end{bmatrix}
$$

---

# 🔵 Level 3 - Null Space

Now the important new idea.

If

$$
AX=0
$$

then the solutions form the **null space** of $A$.

### Q8 ⭐⭐⭐

Find the null space of

$$
A=
\begin{bmatrix}
1&2\\
2&4
\end{bmatrix}.
$$

That means solve:

$$
AX=0.
$$

---

### Q9 ⭐⭐⭐

Find the null space of

$$
A=
\begin{bmatrix}
1&2&3\\
0&1&2
\end{bmatrix}.
$$

Write the answer in **vector form**.

---

### Q10 ⭐⭐⭐

Find a **basis for the null space** of

$$
A=
\begin{bmatrix}
1&2&1\\
2&4&2
\end{bmatrix}.
$$

Also find its **dimension**.

---

# 🔴 Level 4 - Rank + Nullity

### Q11 ⭐⭐⭐ MUST DO

For

$$
A=
\begin{bmatrix}
1&2&3\\
2&4&6
\end{bmatrix},
$$

find:

1. Rank
2. Nullity
3. A basis for the null space

---

### Q12 ⭐⭐⭐ MUST DO

For

$$
A=
\begin{bmatrix}
1&2&0\\
0&1&3
\end{bmatrix},
$$

find:

1. Rank
2. Nullity
3. Verify the rank-nullity theorem.

---

### Q13 ⭐⭐⭐

A matrix $A$ has **5 columns** and rank $=3$.

Find its nullity.

---

### Q14 ⭐⭐⭐

A matrix has **7 columns** and nullity $=2$.

Find its rank.

---

### Q15 ⭐⭐⭐

A $4\times6$ matrix has rank $4$.

Find its nullity.

---

# 🟣 Level 5 - Exam-Type Concept Questions

### Q16 ⭐⭐

If $A$ is an $m\times n$ matrix, which statement is correct?

**A.**

$$
\text{rank}(A)+\text{nullity}(A)=m
$$

**B.**

$$
\text{rank}(A)+\text{nullity}(A)=n
$$

**C.**

$$
\text{rank}(A)\times\text{nullity}(A)=n
$$

**D.**

$$
\text{rank}(A)-\text{nullity}(A)=n
$$

---

### Q17 ⭐⭐

A $3\times5$ matrix has rank 3.

Which is true?

A. Nullity = 0  
B. Nullity = 2  
C. Nullity = 3  
D. Nullity = 5

---

### Q18 ⭐⭐

A matrix has 4 linearly independent columns and 6 columns in total.

What is its nullity?

---

### Q19 ⭐⭐

If rank of an $n\times n$ matrix is $n$, then:

A. Matrix has a non-trivial null space  
B. Nullity is $n$  
C. Nullity is $0$  
D. Rank is $0$

---

# 🔥 Level 6 - Most Important Numerical

### Q20 ⭐⭐⭐⭐

Given

$$
A=
\begin{bmatrix}
1&2&3\\
2&4&6\\
1&1&1
\end{bmatrix}
$$

find:

**(a)** Rank of $A$

**(b)** Nullity of $A$

**(c)** Basis for the null space

**(d)** Verify:

$$
\boxed{\operatorname{rank}(A)+\operatorname{nullity}(A)=n}
$$

---

### Q21 ⭐⭐⭐⭐

Find the rank and nullity of

$$
A=
\begin{bmatrix}
1&2&3&4\\
2&4&6&8\\
1&2&2&3
\end{bmatrix}.
$$

---

### Q22 ⭐⭐⭐⭐

Find a basis for the null space of

$$
A=
\begin{bmatrix}
1&2&1&0\\
0&1&2&1
\end{bmatrix}.
$$

Then find its nullity.

---

# 🚨 Final 5 - Don't Skip These

If you're short on time, **do these first**:

**Q5 → Q9 → Q11 → Q20 → Q22**

These cover the main computational pattern:

$$
\boxed{\text{Row reduction}
\rightarrow \text{Rank}
\rightarrow \text{Free variables}
\rightarrow \text{Null space}
\rightarrow \text{Nullity}}
$$

The chapter in your material specifically progresses from **rank → nullity → rank-nullity theorem**, so this is the order we'll use. `Pasted text.txt`

**Start with Q1-Q7. Send me just your answers/working, and I'll check them quickly before we move to null space.**

## Prompt:
13/09/2026, 08:40:09

We have Exam Today I want you list all Practice question from all chapter act as your Quiz question setter what question you will set for student from entire syllabus. Create 3 Set of Practice Question from entire syallabus.

## Response:
13/09/2026, 08:40:11 · gpt-5-6

> **Created comprehensive syllabus, mathematics, and topic-based practice sets**
>
> 
>
> Worked for 19s

Absolutely. **Today we switch from chapter-wise practice to full-paper simulation.**

I checked the Maths 2 material and the actual Jan/Sept Foundation Mathematics II papers. The papers use a mixture of **MCQ, MSQ, short-answer numerical questions, and comprehension-based groups**, with topics including vectors/matrices, systems, determinants/rank, vector spaces/basis, linear transformations, continuity/differentiability, gradient/directional derivatives, tangent planes, extrema, and related linear-algebra concepts. `Maths2 Jan 26 FN.pdf` `Maths2 Jan 26 FN.pdf`

The linear-algebra material itself runs through **Vector & Matrices → Systems → Vector Spaces/Subspaces → Basis & Dimension → Rank & Nullity → Linear Transformation → Equivalence/Similarity → Affine Spaces → Inner Product Space**. `Pasted text.txt` `Pasted text.txt`

So I'm giving you **3 complete practice sets**, designed like I would set the exam.

# 🔥 MATHS 2 - FULL SYLLABUS PRACTICE

### How to use today

- **Set 1:** Warm-up + identify concepts
- **Set 2:** Exam-level
- **Set 3:** Hard / trap questions
- **Do NOT look for solutions yet.**
- Send me your answers in batches and I will check them.
- ⭐ = **very high priority**

---

# 🟢 SET 1 - FULL SYLLABUS REVISION

## PART A - Vectors & Matrices

### Q1 ⭐
Given

$$
u=(2,-1,3),\qquad v=(1,2,-1)
$$

find

$$
u\cdot v.
$$

### Q2 ⭐
Find the projection of

$$
u=(2,1,3)
$$

onto

$$
v=(1,2,2).
$$

### Q3
Find a vector perpendicular to both

$$
u=(1,2,3),\qquad v=(2,-1,1).
$$

### Q4 ⭐
If $A$ is $2\times3$ and $B$ is $3\times4$, determine the dimensions of:

1. $AB$
2. $BA$

### Q5 ⭐
Find

$$
\det
\begin{bmatrix}
2&1\\
3&4
\end{bmatrix}.
$$

### Q6 ⭐
A square matrix has determinant $0$. What can you conclude about its invertibility and its columns?

---

# PART B - Systems of Linear Equations

### Q7 ⭐
Solve using elimination:

$$
x+y=5
$$

$$
2x-y=4.
$$

### Q8 ⭐
Classify the system:

$$
x+y=2
$$

$$
2x+2y=4.
$$

Choose:

- unique solution
- no solution
- infinitely many solutions

### Q9 ⭐
For a system $AX=B$,

$$
rank(A)=rank([A|B])=2
$$

and the number of unknowns is $3$.

How many solutions are possible?

### Q10 ⭐⭐
Solve using Cramer's Rule:

$$
2x+y=5
$$

$$
x-y=1.
$$

### Q11
Convert the following matrix to row echelon form:

$$
\begin{bmatrix}
1&2&3\\
2&4&7\\
1&3&5
\end{bmatrix}.
$$

Then determine its rank.

---

# PART C - Derivatives / Multivariable Calculus

### Q12 ⭐
Find

$$
\frac{d}{dx}(x^3e^x).
$$

### Q13 ⭐
If

$$
f(x,y)=x^2+3xy+y^2,
$$

find

$$
f_x,\qquad f_y.
$$

### Q14 ⭐
Find the gradient of

$$
f(x,y)=x^2+xy+y^2
$$

at $(1,2)$.

### Q15 ⭐⭐
Find the directional derivative of

$$
f(x,y)=x^2+y^2
$$

at $(1,2)$ in the direction

$$
v=(3,4).
$$

### Q16 ⭐
Find the maximum rate of change of

$$
f(x,y)=x^2+3y^2
$$

at $(1,1)$.

### Q17 ⭐⭐
Find the unit direction of **steepest descent** of

$$
f(x,y)=x^2+4y^2
$$

at $(1,2)$.

### Q18 ⭐⭐
Find the tangent plane to

$$
z=x^2+y^2
$$

at $(1,2,5)$.

---

# PART D - Vector Spaces / Basis / Dimension

### Q19 ⭐
Which condition is required for a set to be a basis?

### Q20 ⭐
Determine whether

$$
\{(1,2),(2,4)\}
$$

is linearly independent.

### Q21 ⭐
Find a basis and dimension of

$$
W=\{(x,y,z):x+y+z=0\}.
$$

### Q22 ⭐⭐
Find a basis and dimension of the subspace spanned by

$$
(1,0,1),\quad(2,1,3),\quad(3,1,4).
$$

### Q23 ⭐
A subspace of $R^5$ has a basis containing 3 vectors. What is its dimension?

---

# PART E - Rank & Nullity

### Q24 ⭐⭐
Find the rank of

$$
A=
\begin{bmatrix}
1&2&3\\
2&4&6\\
1&1&1
\end{bmatrix}.
$$

### Q25 ⭐⭐
For a $3\times5$ matrix having rank $3$, find its nullity.

### Q26 ⭐⭐
State the rank-nullity theorem for an $m\times n$ matrix.

### Q27 ⭐⭐⭐
Find the null space and nullity of

$$
A=
\begin{bmatrix}
1&2\\
2&4
\end{bmatrix}.
$$

---

# PART F - Linear Transformation

### Q28 ⭐
Determine whether

$$
T(x,y)=(2x,3y)
$$

is a linear transformation.

### Q29 ⭐
Determine whether

$$
T(x,y)=(x+1,y)
$$

is a linear transformation.

### Q30 ⭐⭐
For

$$
T:R^2\rightarrow R^2
$$

defined by

$$
T(x,y)=(2x+y,x-y),
$$

find its matrix representation with respect to the standard basis.

### Q31 ⭐⭐
For

$$
T:R^3\rightarrow R^2,
$$

$$
T(x,y,z)=(2x+3z,4y+z),
$$

find the matrix representation.

---

# PART G - Inner Product / Orthogonality

### Q32 ⭐
Determine whether

$$
u=(1,2,3),\quad v=(2,-1,0)
$$

are orthogonal.

### Q33 ⭐
Find the norm of

$$
v=(3,4).
$$

### Q34 ⭐⭐
Find the projection of

$$
u=(2,3)
$$

onto

$$
v=(1,1).
$$

---

# 🔴 SET 2 - ACTUAL EXAM LEVEL

# PART A

### Q1 ⭐⭐
If

$$
u=(1,2,3),\quad v=(2,-1,4),
$$

find

$$
|u+v|^2.
$$

### Q2 ⭐⭐
Find the angle between

$$
u=(1,1,0)
$$

and

$$
v=(1,0,1).
$$

### Q3 ⭐⭐
Find the determinant:

$$
\begin{vmatrix}
1&2&3\\
2&1&4\\
3&0&1
\end{vmatrix}.
$$

### Q4 ⭐⭐
If

$$
A=
\begin{bmatrix}
1&2\\
3&4
\end{bmatrix},
$$

find $A^{-1}$.

---

# PART B - SYSTEMS

### Q5 ⭐⭐⭐
Determine whether

$$
x+y+z=3
$$

$$
2x+2y+2z=6
$$

$$
x+y+z=4
$$

has a solution.

### Q6 ⭐⭐⭐
Using rank, classify the system

$$
AX=B
$$

when

$$
rank(A)=2,\qquad rank([A|B])=3.
$$

### Q7 ⭐⭐
Solve:

$$
x+2y+z=4
$$

$$
2x+4y+2z=8.
$$

Give the general solution.

### Q8 ⭐⭐
For what value of $k$ does the system

$$
x+y=2
$$

$$
2x+ky=4
$$

have infinitely many solutions?

---

# PART C - CALCULUS

### Q9 ⭐⭐
Find

$$
f_x,\ f_y
$$

for

$$
f(x,y)=x^3y+2xy^2.
$$

### Q10 ⭐⭐⭐
For

$$
f(x,y)=x^2y+y^3,
$$

find the directional derivative at $(1,1)$ in the direction

$$
(1,1).
$$

### Q11 ⭐⭐⭐
Find the maximum directional derivative of

$$
f(x,y)=x^2+xy+2y^2
$$

at $(1,2)$.

### Q12 ⭐⭐⭐
Find the tangent plane to

$$
z=x^2+xy+y^2
$$

at $(1,1,3)$.

### Q13 ⭐⭐
Find all critical points of

$$
f(x,y)=x^2+y^2-4x-6y.
$$

### Q14 ⭐⭐⭐
Find the absolute maximum and minimum of

$$
f(x,y)=x^2+y^2
$$

on the closed region

$$
x^2+y^2\leq4.
$$

---

# PART D - BASIS / DIMENSION

### Q15 ⭐⭐⭐
Determine whether the vectors

$$
(1,2,3),\quad(2,4,6),\quad(1,0,1)
$$

form a basis for $R^3$.

### Q16 ⭐⭐⭐
Find a basis for

$$
W=\{(x,y,z):x-y+z=0\}.
$$

### Q17 ⭐⭐
Find the dimension of

$$
V=\{(x,y,z,w):x+y=z+w,\ x+w=y+z\}.
$$

This is very close to the type appearing in your material. `M2_LINEARALGEBRA.pdf`

---

# PART E - RANK / NULLITY

### Q18 ⭐⭐⭐
Find rank and nullity:

$$
A=
\begin{bmatrix}
1&2&3&4\\
2&4&6&8\\
1&1&1&1
\end{bmatrix}.
$$

### Q19 ⭐⭐⭐
Find a basis for the null space of

$$
A=
\begin{bmatrix}
1&2&1\\
2&4&2
\end{bmatrix}.
$$

### Q20 ⭐⭐⭐
A $4\times7$ matrix has rank $3$. Find its nullity.

### Q21 ⭐⭐⭐
Can a $4\times3$ matrix have rank $4$? Explain.

---

# PART F - LINEAR TRANSFORMATION

### Q22 ⭐⭐⭐
Determine whether

$$
T(x,y,z)=(x+y,y+z)
$$

is linear.

### Q23 ⭐⭐⭐
For

$$
T(x,y,z)=(2x+3z,4y+z),
$$

find:

1. Matrix representation
2. Rank
3. Dimension of range

### Q24 ⭐⭐⭐
For the transformation in Q23, find the kernel.

The official material uses essentially this transformation as a rank-nullity exercise. `M2_LINEARALGEBRA.pdf`

---

# PART G - INNER PRODUCT

### Q25 ⭐⭐
Determine whether

$$
u=(2,0,3,0,8)
$$

and

$$
v=(3,2,-2,4,0)
$$

are orthogonal.

This mirrors the style of the inner-product exercise in the material. `M2_LINEARALGEBRA.pdf`

### Q26 ⭐⭐⭐
Apply Gram-Schmidt to

$$
v_1=(1,1),\qquad v_2=(1,0).
$$

Find an orthonormal basis.

---

# 🔥 SET 3 - HARD / TRAP / TOPPER LEVEL

This is the set I would use to separate students who **know formulas** from students who actually understand the concepts.

---

## Q1 ⭐⭐⭐⭐ - Matrix Trap

If $A$ is a $3\times4$ matrix with rank $3$:

1. Find nullity.
2. Can $Ax=0$ have infinitely many solutions?
3. Can $Ax=b$ have a unique solution?

---

## Q2 ⭐⭐⭐⭐ - Dependence Trap

Determine whether

$$
v_1=(1,2,3),\quad
v_2=(2,4,6),\quad
v_3=(1,0,1)
$$

are linearly independent.

---

## Q3 ⭐⭐⭐⭐ - Basis Trap

A set contains 4 vectors in $R^3$.

Can it be:

1. linearly independent?
2. a basis of $R^3$?
3. spanning $R^3$?

Give precise answers.

---

## Q4 ⭐⭐⭐⭐ - Subspace Trap

Determine whether

$$
W=\{(x,y,z)\in R^3:x\geq z\}
$$

is a subspace of $R^3$.

This is specifically represented in the material as a question about subspace validity. `M2_LINEARALGEBRA.pdf`

---

## Q5 ⭐⭐⭐⭐ - Dimension

Find the dimension of

$$
V=
\left\{
A\in M_{2\times2}(R):
A=A^T
\right\}.
$$

---

## Q6 ⭐⭐⭐⭐ - Matrix Space

Find the dimension of the space of all $3\times3$ symmetric matrices.

---

## Q7 ⭐⭐⭐⭐ - Rank + Nullity

Given

$$
A=
\begin{bmatrix}
1&2&3\\
2&4&6\\
1&2&2
\end{bmatrix},
$$

find:

1. rank
2. nullity
3. basis of null space
4. whether columns are linearly independent.

---

## Q8 ⭐⭐⭐⭐ - Null Space

Find the complete solution of

$$
\begin{bmatrix}
1&2&1&0\\
0&1&2&1
\end{bmatrix}
\begin{bmatrix}
x_1\\x_2\\x_3\\x_4
\end{bmatrix}
=
\begin{bmatrix}
0\\0
\end{bmatrix}.
$$

Then give a basis for the null space.

---

## Q9 ⭐⭐⭐⭐ - Linear Transformation

Consider

$$
T:R^3\rightarrow R^2
$$

defined by

$$
T(x,y,z)=(2x+3z,4y+z).
$$

Find:

1. matrix representation
2. kernel
3. basis of kernel
4. nullity
5. rank
6. dimension of range
7. whether $T$ is one-to-one
8. whether $T$ is onto.

This combines almost the entire rank-nullity exercise from the course material. `M2_LINEARALGEBRA.pdf`

---

# 🔥 Q10 - Rank-Nullity Logic

Suppose

$$
T:R^4\rightarrow R^3.
$$

Can $T$ be one-to-one?

Prove your answer using rank-nullity.

The course material explicitly contains this type of reasoning. `M2_LINEARALGEBRA.pdf`

---

# Q11 ⭐⭐⭐⭐ - Calculus Concept Trap

Suppose

$$
\nabla f(a,b)=0.
$$

What can you conclude about the directional derivative at $(a,b)$ in every direction?

---

# Q12 ⭐⭐⭐⭐ - Directional Derivative

For

$$
f(x,y)=x^2+xy+y^2,
$$

calculate the directional derivative at

$$
(1,2)
$$

in the direction

$$
(3,4).
$$

---

# Q13 ⭐⭐⭐⭐ - Steepest Descent

For

$$
f(x,y)=x^2+3y^2,
$$

at $(1,1)$:

1. Find the gradient.
2. Find the direction of steepest ascent.
3. Find the direction of steepest descent.
4. Find the maximum rate of increase.

---

# Q14 ⭐⭐⭐⭐ - Tangent Plane

Find the tangent plane to

$$
z=x^2y+y^3
$$

at

$$
(1,1,2).
$$

---

# Q15 ⭐⭐⭐⭐ - Critical Point Classification

Find and classify the critical point of

$$
f(x,y)=x^2+y^2-2x-4y.
$$

---

# Q16 ⭐⭐⭐⭐ - Orthogonality

Given

$$
v_1=(1,1,0),\qquad
v_2=(1,-1,0),
$$

1. Verify orthogonality.
2. Normalize both.
3. Show that the resulting set is orthonormal.

---

# Q17 ⭐⭐⭐⭐ - Projection

Find the projection of

$$
u=(3,4)
$$

onto

$$
v=(1,2).
$$

---

# Q18 ⭐⭐⭐⭐ - Gram-Schmidt

Use Gram-Schmidt to obtain an orthonormal basis from

$$
v_1=(1,1,0),
$$

$$
v_2=(1,0,1).
$$

---

# Q19 ⭐⭐⭐⭐ - Rotation

A vector is rotated in $R^2$ anticlockwise through angle $\theta$.

Write the corresponding rotation matrix.

Then state whether rotation preserves:

- length
- angle
- dot product

The material includes rotation matrices and their orthogonal properties. `M2_LINEARALGEBRA.pdf`

---

# Q20 ⭐⭐⭐⭐⭐ - MASTER QUESTION

Consider a linear transformation

$$
T:R^3\rightarrow R^2
$$

with

$$
T(x,y,z)=(x+y,\;y+z).
$$

Find:

**(a)** matrix representation

**(b)** rank

**(c)** nullity

**(d)** basis for kernel

**(e)** determine whether $T$ is one-to-one

**(f)** determine whether $T$ is onto

**(g)** verify rank-nullity theorem.

---

# 🚨 TODAY'S PRIORITY LIST

You don't have time to solve everything equally.

If I were sitting beside you **on exam day**, I'd force you to solve these first:

### 🔴 Tier 1 - MUST SOLVE

**Set 1:**  
Q5, Q8, Q9, Q10, Q15, Q17, Q18, Q21, Q24, Q25, Q27, Q30, Q34

**Set 2:**  
Q3, Q5, Q6, Q8, Q10, Q11, Q12, Q15, Q17, Q18, Q19, Q23, Q24, Q26

**Set 3:**  
Q4, Q7, Q8, Q9, Q10, Q12, Q13, Q14, Q15, Q18, Q20

---

## 🧠 The recognition map you should have in your head

| Question wording | Immediately think |
|---|---|
| "dot product" | $u\cdot v$ |
| "perpendicular" | dot product $=0$ |
| "projection" | projection formula |
| "angle between vectors" | dot product |
| "rank" | row reduction / pivots |
| "number of solutions" | rank comparison |
| "Cramer's rule" | determinant |
| "linearly independent" | homogeneous system / rank |
| "basis" | independent + spanning |
| "dimension" | number of basis vectors |
| "subspace" | zero + closure |
| "null space" | solve $Ax=0$ |
| "nullity" | free variables |
| "rank + nullity" | number of columns |
| "linear transformation" | $T(u+v)=T(u)+T(v)$, $T(cv)=cT(v)$ |
| "matrix representation of T" | images of basis vectors |
| "one-to-one" | kernel $=\{0\}$ |
| "onto" | range dimension = codomain dimension |
| "gradient" | $\nabla f$ |
| "directional derivative" | $\nabla f\cdot\hat u$ |
| "maximum rate" | $\|\nabla f\|$ |
| "steepest descent" | $-\nabla f/\|\nabla f\|$ |
| "tangent plane" | partial derivatives |
| "critical point" | $f_x=f_y=0$ |
| "orthogonal" | inner product $=0$ |
| "orthonormal" | orthogonal + unit norm |
| "Gram-Schmidt" | make orthogonal → normalize |
| "rotation" | rotation matrix |

The course material itself emphasizes that rank is the number of independent columns and that the rank-nullity theorem is $rank(A)+nullity(A)=n$. `M2_LINEARALGEBRA.pdf` `M2_LINEARALGEBRA.pdf`

### One important correction to our earlier chapter numbering

Your **actual uploaded linear-algebra book** labels Vector Spaces/Subspaces as Chapter 3 and Basis & Dimension as Chapter 4, whereas our earlier study conversation grouped the calculus material differently. I have therefore **not relied blindly on chapter numbers**; these three sets are organized by the **actual concepts appearing across your Maths 2 papers/material**, which is safer for today's exam. `Pasted text.txt`

**Start with Set 1. Send me Q1-Q10 answers in one message. I’ll mark them rapidly and give you only the corrections you need before you attack Set 2.**

## Prompt:
13/09/2026, 09:49:58

Q.1 (2,-2,-3)
Q.2 10/9,20/9,30/9
Q.3 (5,5,-5)
Q.4 ab = 8 ba = not defined
Q.5 det(a) = 5
Q.6 The matrix is not Invertible and linearly dependent
Q.7 x=3 & y=2
Q.8 Infinitely many solutions  
Q.9 1 solutions
Q.10 x=2 & y = 1
Q.11 [1 2 3 \n 0 1 2\n 0 0 1] Rank is 3 
Q.12 3xe^x
Q.13 x = 2x+3y y = 3x + 2y
Q.14 = 4,5
Q.15 = 22/5
Q.16 = 2root10
Q.17 = -2/2root65,-8/2root65
Q.18 = 2x+4y-z=5
Q.25 Rank =2
Q.26 = Rank + Nullity = number of columns 
Q.27 = nullity is 1 and null space is (-2,1)
Q.28 = linear transformation.  
Q.29 Not a linear transformation.  
Q.30 [2 1 \n 1 -1]
Q.31 = [2 0 3 \n 0 4 1

## Response:
13/09/2026, 09:50:04 · gpt-5-6

Good. I’ll check these against **Set 1**. You’ve answered Q1–18 and Q25–31. I’ll mark them strictly exam-style.

### Set 1 — Checking

| Q | Your answer | Correct answer | Result |
|---|---|---|---|
| **1** | (2, −2, −3) | **−1** | ❌ |
| **2** | 10/9, 20/9, 30/9 | **(8/9, 4/9, 4/9)** | ❌ |
| **3** | (5, 5, −5) | **(5, 5, −5)** | ✅ |
| **4** |

## Prompt:
20/09/2026, 13:27:51

we restarting the question practice from chapter 1 because I gave exam and i didnt understand single question in exam hall. my mind didn't strike which concept will be use for which question. so restart everything guide me what path and approach should i take.

## Response:
20/09/2026, 13:27:54 · gpt-5-6

Yes. The problem to fix is **question recognition**, not just doing more calculations.

You may know formulas, but in the exam the chain needs to become automatic:

**Question wording → concept → method/formula → calculation → answer.**

So we’ll restart from **Chapter 1** and train that chain deliberately. I’ll avoid throwing 30 mixed questions at you before the recognition skill is built.

## New study method

For every topic, we’ll use four stages:

**Stage A — Recognition.** I show different question wordings and you identify only the concept. No calculation.

**Stage B — Method selection.** You identify the concept **and** tell me what formula/method should be used.

**Stage C — Guided solving.** You solve problems with small hints from me when needed.

**Stage D — Exam simulation.** I remove topic headings and mix questions. Your first task is always: **“What is this question testing?”** Then solve it.

That last stage is especially important because an exam paper doesn't tell you: *“This is a projection question; use projection.”*

---

# Chapter 1 — Vectors & Matrices

We'll build Chapter 1 in this order:

**Vectors → Dot Product → Angle/Orthogonality → Projection → Cross Product → Matrices → Matrix Operations → Matrix Multiplication → Determinant → Inverse**

Don't memorize all formulas simultaneously.

## 1. First learn to recognize the language

When you see these words, your brain should make these connections:

| Question says... | Your brain should think... |
|---|---|
| magnitude / length / norm | **Magnitude** |
| unit vector | **Divide vector by magnitude** |
| dot product / scalar product | **Dot product** |
| perpendicular / orthogonal | **Dot product = 0** |
| angle between vectors | **Dot product + cosine** |
| projection of **u onto v** | **Projection formula** |
| component of u along v | **Scalar projection** |
| perpendicular to both vectors | **Cross product** |
| area of parallelogram | **Magnitude of cross product** |
| area of triangle | **½ × magnitude of cross product** |
| AB | **Matrix multiplication** |
| determinant / det(A) / \|A\| | **Determinant** |
| invertible / nonsingular | **det(A) ≠ 0** |
| singular / not invertible | **det(A) = 0** |
| inverse A⁻¹ | **Inverse matrix** |

This table is more important for you right now than memorizing twenty solved examples.

---

# Topic 1 — Vector basics

A vector such as

$$
\mathbf v=(3,4)
$$

contains components.

Its **magnitude** is

$$
\|\mathbf v\|=\sqrt{x^2+y^2}
$$

Therefore,

$$
\|(3,4)\|=\sqrt{3^2+4^2}=5.
$$

### Recognition rule

> **length / magnitude / norm → square → add → square root**

For a 3D vector:

$$
\|(x,y,z)\|=\sqrt{x^2+y^2+z^2}.
$$

Example:

$$
\|(2,-3,6)\|
=\sqrt{4+9+36}
=7.
$$

Notice that the negative sign disappears after squaring.

---

# Topic 2 — Unit vector

A **unit vector** has magnitude **1**.

If the question says:

> Find the unit vector in the direction of $(3,4)$.

Immediately think:

$$
\boxed{\hat v=\frac{v}{\|v\|}}
$$

Since

$$
\|v\|=5,
$$

we get

$$
\hat v=
\left(\frac35,\frac45\right).
$$

### Recognition rule

> **"unit vector in the direction of..." → find magnitude → divide every component by magnitude.**

---

# Topic 3 — Dot product

For

$$
u=(u_1,u_2,u_3),\quad
v=(v_1,v_2,v_3),
$$

$$
\boxed{u\cdot v=u_1v_1+u_2v_2+u_3v_3}
$$

Example:

$$
u=(1,2,3),\qquad v=(2,-1,4)
$$

Then

$$
u\cdot v
=(1)(2)+(2)(-1)+(3)(4)
=2-2+12
=12.
$$

The answer to a dot product is a **number**, not a vector.

That's one reason your previous Q1 went wrong: you produced a vector when the question requested a dot product.

### Recognition rule

> **dot/scalar product → multiply matching positions → add**

---

# Topic 4 — Perpendicular / Orthogonal

This is actually a dot-product question disguised with different language.

If

$$
u\perp v,
$$

then

$$
\boxed{u\cdot v=0}
$$

Suppose:

$$
u=(1,2),\qquad v=(4,k)
$$

and the question says:

> Find $k$ if the vectors are perpendicular.

Don't search your memory for a "perpendicular formula."

The word **perpendicular** should trigger:

$$
u\cdot v=0.
$$

Therefore,

$$
(1)(4)+(2)(k)=0
$$

$$
4+2k=0
$$

$$
\boxed{k=-2}.
$$

This is exactly the kind of recognition we need to train.

---

# Topic 5 — Angle between vectors

If you see:

> Find the angle between $u$ and $v$.

Think:

**Angle → dot product → cosine formula**

$$
\boxed{
\cos\theta=
\frac{u\cdot v}
{\|u\|\|v\|}
}
$$

Don't try to memorize this as an unrelated formula. It connects the three things you've just learned:

**dot product + magnitude + angle.**

---

# Topic 6 — Projection

This caused trouble in your previous attempt, so we'll make the wording automatic.

If the question says:

> Find the projection of **u onto v**

then **v is the target/destination vector**.

$$
\boxed{
\operatorname{proj}_v u
=
\frac{u\cdot v}{v\cdot v}v
}
$$

Memory pattern:

> **u onto v → answer points along v → denominator uses v.**

Suppose

$$
u=(3,4),\quad v=(1,0).
$$

Then

$$
u\cdot v=3
$$

and

$$
v\cdot v=1.
$$

Therefore,

$$
\operatorname{proj}_v u
=3(1,0)
=\boxed{(3,0)}.
$$

---

# Topic 7 — Cross product

Cross product is different.

$$
u\times v
$$

produces a **vector perpendicular to both** $u$ and $v$.

So if the exam asks:

> Find a vector perpendicular to both $u$ and $v$.

Your brain should immediately say:

$$
\boxed{u\times v}
$$

Also:

$$
\boxed{\text{Area of parallelogram}=\|u\times v\|}
$$

and

$$
\boxed{\text{Area of triangle}=\frac12\|u\times v\|}.
$$

So one mathematical operation can appear under several different question wordings.

---

# Now we train recognition FIRST

**Do not calculate anything.**

For each question, tell me only **which concept/method you would use**.

### Recognition Round 1

**R1.** Find the length of $v=(3,-4,12)$.

**R2.** Find a vector of length 1 pointing in the direction of $v=(2,3)$.

**R3.** Calculate $u\cdot v$.

**R4.** Determine whether two given vectors are orthogonal.

**R5.** Find $k$ so that $(2,k,1)$ is perpendicular to $(1,3,-2)$.

**R6.** Find the angle between two vectors.

**R7.** Find the projection of $u$ onto $v$.

**R8.** Find a vector perpendicular to both $u$ and $v$.

**R9.** Find the area of the parallelogram formed by $u$ and $v$.

**R10.** Find the area of the triangle formed by two vectors.

Reply like:

**R1 = Magnitude  
R2 = Unit vector  
R3 = Dot product  
...**

No solving yet. Once you can identify all 10 quickly, we'll move to **Round 2: I remove the obvious keywords and disguise the questions more like an actual exam.** That is where we'll train your brain to strike the correct concept under exam pressure.

## Prompt:
13/11/2026, 01:08:56

Recognition Round 1
Q.1 Magnitude = 13
Q.2 Unit vector  = (2/13,3/13)
Q.3 dot product
Q.4 Perpendicular/orthogonal u.v=0 if its  equal to 0 then its perpendicular. 
Q.5 Perpendicular/orthogonal  = K=3
Q6 Its angle Between question cos=u.v/||u||||v||
Q.7 Projection u.v/v.v *v
Q.8 Cross product u * v
Q.9 Cross Product ||u * v||
Q.10 Cross Product 1/2 X ||u * v||

## Response:
13/11/2026, 01:08:57 · gpt-6

Excellent progress. You have understood most of the recognition patterns. However, I want to distinguish between **identifying a concept correctly** and **solving the numerical question correctly**\.

## Recognition Round 1 — Evaluation

# 10/10

(All concepts identified)

| Question | Your response | Evaluation |
|--------|--------|--------|
| R1 | Magnitude | (Correct) |
| R2 | Unit vector | (Correct concept) |
| R3 | Dot product | (Correct) |
| R4 | Orthogonality, dot = 0 | (Correct) |
| R5 | Perpendicularity | (Correct concept) |
| R6 | Angle, cosine formula | (Correct) |
| R7 | Projection | (Correct) |
| R8 | Cross product | (Correct) |
| R9 | Cross product magnitude | (Correct) |
| R10 | Half cross product magnitude | (Correct) |

### Two numerical corrections

You went beyond the instructions and attempted calculations. Let's correct those too.

**R1.** Magnitude of $(3,-4,12)$\:

$$
\sqrt{3^2+(-4)^2+12^2}
=\sqrt{169}=\boxed{13}
$$

Correct\!

**R2.** Unit vector of $(2,3)$\:

$$
\|v\|=\sqrt{2^2+3^2}=\sqrt{13}
$$

Therefore\:

$$
\boxed{\left(\frac2{\sqrt{13}},\frac3{\sqrt{13}}\right)}
$$

Your denominator should be $\sqrt{13}$, not 13.

**R5.** Find $k$\:

$$
(2,k,1)\cdot(1,3,-2)=0
$$

$$
2+3k-2=0
$$

$$
3k=0
$$

$$
\boxed{k=0}
$$

Your concept was correct, but the numerical answer was incorrect.

---

# Recognition Round 2 — Exam-style disguised questions

Now I'm increasing the difficulty.

This time, I won't directly use words like *magnitude*, *projection*, *orthogonal*, or *cross product* in every question.

**Your task\:** Identify the concept and the method/formula. Don't calculate.

**10 questions** (Concept recognition)

[Submit my answers]

## What happens after this?

Our Chapter 1 learning path will be\:

1. Vector concepts and calculations.
2. Matrix dimensions and types.
3. Matrix addition, subtraction and multiplication.
4. Determinants.
5. Inverse matrices.
6. Mixed, unlabelled exam questions.

**One rule for every future lesson\:** I will never assume that understanding a worked example means you can recognize the same concept in a different question. We will test both separately.

## Prompt:
13/11/2026, 01:45:27

Here are my Recognition Round 2 answers. Please evaluate each one:
Q1: Its a vector basis or magnitude question asking to find the length of its endpoint from origin. root(36+64)=10. formula use is root(X^2+Y^2)
Q2: Magnitude question asking length again which will be length 5 
Q3: orthogonal concept used k will not vanish k value will be the 0 
Q4: angle between Concept used. formula can be use is cosine = u.v/|u||v|
Q5: project concept used answer will be (4,0)
Q6: For finding direction we need to use Magnitude and angle between formulas together i think
Q7: Using cross product we can fine the area of parallelogram using ||u*v||
Q8: Its Area of triangle in in cross product we will use 1/2*||u*v||
Q9: project concept can be used maybe
Q10: right angle in most post if the angle are perpendicular to each other

## Response:
13/11/2026, 01:45:43 · gpt-6

Good attempt. You're beginning to recognize the concepts even when the question wording changes. That's exactly the skill we're trying to build.

Your main weakness right now is not formula memorization. It's distinguishing between **similar-looking vector questions**\.

## Recognition Round 2 - Results

# 7/10

(Good progress)

| Question | Your answer | Evaluation |
|--------|--------|--------|
| Q1 | Magnitude | (Correct) |
| Q2 | Magnitude | (Partially correct) |
| Q3 | Orthogonality | (Correct) |
| Q4 | Angle between vectors | (Correct) |
| Q5 | Projection | (Correct) |
| Q6 | Magnitude + angle | (Incorrect method) |
| Q7 | Cross product magnitude | (Correct) |
| Q8 | Half cross product magnitude | (Correct) |
| Q9 | Projection | (Partially correct) |
| Q10 | Right angle | (Partially correct) |

### Let's correct the important mistakes

**Q2 - Unit vector, not just magnitude**

You correctly calculated the magnitude of $(3,4)$ as 5, but the question asks for a vector of length 1 in the same direction.

$$
\hat v=\frac{(3,4)}{5}
=\boxed{\left(\frac35,\frac45\right)}
$$

Remember: **magnitude gives a number; unit vector gives a vector.**

**Q3 - Orthogonality**

You identified the correct concept, but your calculation needs correction.

$$
2(1)+3(k)+4(-2)=0
$$

$$
2+3k-8=0
$$

$$
3k=6
$$

$$
\boxed{k=2}
$$

**Q6 - Direction perpendicular to both vectors**

This is a cross-product question, not a magnitude-and-angle question.

Given two vectors $u$ and $v$\:

$$
\boxed{w=u\times v}
$$

The resulting vector is perpendicular to both original vectors.

**Q9 - Scalar projection versus vector projection**

This distinction is important in exams.

| Wording | Formula | Answer |
|--------|--------|--------|
| Scalar component of u along v | $\frac{u\cdot v}{\\|v\\|}$ | Number |
| Projection of u onto v | $\frac{u\cdot v}{\\|v\\|^2}v$ | Vector |

The word **scalar** is the clue.

**Q10 - Classifying angles without finding the angle**

Use the sign of the dot product\:

| Dot product | Angle |
|--------|--------|
| $u\cdot v>0$ | Acute angle |
| $u\cdot v=0$ | Right angle |
| $u\cdot v<0$ | Obtuse angle |

Your answer identified the right-angle case, but the question asked you to classify all three possibilities.

---

## Your current learning gaps

## Priority topics to strengthen

**1\. Scalar vs vector projection** (High priority)

**2\. Cross product applications** (Practice)

**3\. Unit vector vs magnitude** (Practice)

**4\. Dot product and angle classification** (Practice)

Your recognition is improving, but we should not move to matrices just yet. First, let's check whether you can independently calculate these vector problems.

# Recognition Round 3 - Concept + Calculation

This time, identify the concept and solve the question.

[Submit answers for checking]

**My teaching rule from now on\:** I will mark two things separately for every problem\:

1. Did you recognize the correct concept?
2. Could you execute the calculation correctly?

We need both skills before attempting a mixed examination paper.

## Prompt:
13/11/2026, 02:05:53

Evaluate my Chapter 1 Recognition Round 3 answers. Please mark concept recognition and calculation separately:
Q1: magnitude is number so answer is root(169) = 13
Q2: Earlier I was confused but i understand now so vector direction is (5/13,12/13)
Q3: No its not perpendicular we can find value for k 
Q4: 1
Q5: Not answered
Q6: Here Scaler is clue for using projection and here we need to find the vector for project using u.v/|v|^2 *v answer is (3,0)
Q7: If we find dot product here we will get 0 so listed both vector are perpendicular to each other
Q8: cross product will be use 1/2*u*v answer is 0 because multiplying both vector returns 0 so 0*1/2 =0

## Response:
13/11/2026, 02:06:04 · gpt-6

> **Evaluating solutions**
>
> I’m checking Q5–Q8: Q5 needs scalar projection 3; Q6’s vector projection is (3,0); Q7 requires a cross product; Q8 gives cross product (0,0,8), so triangle area is 4.
>
> **Evaluated solutions**
>
> 
>
> Worked for 7s

Let's evaluate this carefully. Your concept recognition is improving, but I can see one important issue: sometimes you recognize the right operation but don't distinguish what the question actually asks you to return — a number, a vector, or an angle.

I'll mark **concept recognition and calculation separately**, as promised.

# Chapter 1 — Recognition Round 3 results

**Concept recognition**

# 6/8

**Calculation**

# 3/8

Partial credit is awarded where the method is understood but the final answer is missing or incorrect.

| Q | Concept | Calculation | Assessment |
|--------|--------|--------|--------|
| 1 | Correct | Correct | (Correct) |
| 2 | Correct | Correct | (Correct) |
| 3 | Correct | Incorrect / incomplete | (Revise) |
| 4 | Correct | Incorrect | (Revise) |
| 5 | Not identified | Not attempted | (Missing) |
| 6 | Partially correct | Correct answer, wrong explanation | (Revise) |
| 7 | Partially correct | Not calculated | (Revise) |
| 8 | Correct | Incorrect | (Revise) |

## Let's correct each question

**Q1 — Magnitude**

(Completely correct)

$$
\|u\|=\sqrt{5^2+12^2}
=\sqrt{169}=\boxed{13}
$$

**Q2 — Unit vector**

(Completely correct)

$$
\hat u=\frac{(5,12)}{13}
=\boxed{\left(\frac5{13},\frac{12}{13}\right)}
$$

You have corrected your earlier confusion. Good.

**Q3 — Orthogonality**

You recognized that this is a perpendicularity problem, but you stopped before finding $k$\.

$$
(1,k,2)\cdot(3,2,-1)=0
$$

$$
3+2k-2=0
$$

$$
1+2k=0
$$

$$
\boxed{k=-\frac12}
$$

Important: The question asks you to find a value of $k$, not simply decide whether the vectors are perpendicular.

**Q4 — Angle between vectors**

You answered 1. The correct answer is\:

$$
u=(1,0),\quad v=(0,1)
$$

$$
u\cdot v=1(0)+0(1)=0
$$

$$
\cos\theta=0
$$

$$
\boxed{\theta=90^\circ}
$$

The dot product is 0, but the angle is 90°. Don't confuse the intermediate result with the final answer.

**Q5 — Scalar projection**

(Not attempted)

The keyword is **scalar component**\. That means the answer must be a number.

$$
\operatorname{comp}_v u=\frac{u\cdot v}{\|v\|}
$$

Given $u=(3,4)$, $v=(1,0)$\:

$$
u\cdot v=3
$$

$$
\|v\|=1
$$

$$
\boxed{3}
$$

**Q6 — Vector projection**

(Correct numerical answer)

You used the correct formula\:

$$
\operatorname{proj}_v u=
\frac{u\cdot v}{\|v\|^2}v
$$

$$
=\frac31(1,0)=\boxed{(3,0)}
$$

One correction: Q6 asks for a **vector projection**, not a scalar projection. Your formula and answer are correct.

**Q7 — Vector perpendicular to both**

(Method needs correction)

You used the dot product to check perpendicularity, but the question asks you to *find a vector* perpendicular to both.

Use cross product\:

$$
u=(1,0,0),\quad v=(0,1,0)
$$

$$
u\times v=\boxed{(0,0,1)}
$$

You can then verify that the answer is perpendicular to both using dot products.

**Q8 — Area of triangle**

(Concept correct, calculation incorrect)

Given\:

$$
u=(2,0,0),\quad v=(0,4,0)
$$

Cross product\:

$$
u\times v=(0,0,8)
$$

Magnitude\:

$$
\|u\times v\|=8
$$

Triangle area\:

$$
A=\frac12(8)=\boxed{4}
$$

Your mistake: You treated the cross product like a dot product. They are different operations.

---

## Four distinctions you must remember

| Question asks for | Use | Output |
|--------|--------|--------|
| Scalar projection | Dot product / magnitude | Number |
| Vector projection | Dot product / squared magnitude × vector | Vector |
| Perpendicular vector to both | Cross product | Vector |
| Area of triangle | Half cross product magnitude | Number |

## Before moving ahead: correction test

I want you to retry these four questions without looking at the solutions.

[Submit correction test]

**My recommendation\:** Don't rush through Chapter 1. We will move to matrices only after you can identify and solve these vector questions independently. The objective is to make the correct method come to mind naturally when you see an unfamiliar exam question.

## Prompt:
13/11/2026, 02:35:54

Check my Chapter 1 correction test:
Q1: K=0
Q2: cos(theta) is 0 means Angle is 90 degree and its perpendicular
Q3: 6(1,0) = (6,0)
Q4: Area = 3 How? = 1/2*6 = 3

## Response:
13/11/2026, 02:35:56 · gpt-6

Excellent\! This time you got all four questions correct. More importantly, your explanations show that you're beginning to connect the question wording to the mathematical method.

# 4/4

(All correct)

**Chapter 1 correction test**

Concept recognition and calculations

## Answer-by-answer evaluation

| Question | Your answer | Result |
|--------|--------|--------|
| Q1 | $k=0$ | (Correct) |
| Q2 | $90^\circ$ | (Correct) |
| Q3 | $(6,0)$ | (Correct) |
| Q4 | Area = 3 | (Correct) |

### Q1 — Perpendicular vectors

## Prompt:
13/11/2026, 02:36:08

First of all you didn't tell how to solve cross product that why answer are getting wrong. 
Q1: K=0
Q2: cos(theta) is 0 means Angle is 90 degree and its perpendicular
Q3: 6(1,0) = (6,0)
Q4: Area = 3 How? = 1/2*6 = 3

## Response:
13/11/2026, 02:36:10 · gpt-6

You're absolutely right. I made a mistake in the teaching sequence. I expected you to solve cross-product questions without first teaching you how to calculate a cross product.

**We will not test you on a concept before teaching you its method.** Let's fix that now.

Your four correction-test answers are all correct. Now let's properly learn cross product from the beginning.

# Chapter 1 — Cross Product

## 1\. What is a cross product?

The cross product is an operation between two vectors that produces a **new vector perpendicular to both original vectors**\.

For example\:

$$
u=(1,0,0),\quad v=(0,1,0)
$$

Their cross product is\:

$$
u\times v=(0,0,1)
$$

Notice that the resulting vector points in the third coordinate direction.

## 2\. Formula for cross product in 3D

Suppose\:

$$
u=(a,b,c)
$$

$$
v=(d,e,f)
$$

Then\:

$$
\boxed{
u\times v=
(bf-ce,\;cd-af,\;ae-bd)
}
$$

Don't try to memorize the expanded formula immediately. Learn the determinant method instead.

## 3\. Determinant method — step by step

Write the vectors as a determinant\:

$$
u\times v=
\begin{vmatrix}
i&j&k\\
a&b&c\\
d&e&f
\end{vmatrix}
$$

Expand along the first row\:

$$
=i(bf-ce)-j(af-cd)+k(ae-bd)
$$

Remember the signs\:

## Plus, minus, plus

# \+

**i**

# −

**j**

# \+

**k**

## 4\. Let's solve one example together

Given\:

$$
u=(2,0,0)
$$

$$
v=(0,4,0)
$$

**Step 1 — Write the determinant**

$$
u\times v=
\begin{vmatrix}
i&j&k\\
2&0&0\\
0&4&0
\end{vmatrix}
$$

**Step 2 — Expand the first term**

$$
i(0\times0-0\times4)=0i
$$

**Step 3 — Expand the second term**

$$
-j(2\times0-0\times0)=0j
$$

**Step 4 — Expand the third term**

$$
+k(2\times4-0\times0)=8k
$$

**Step 5 — Final answer**

$$
\boxed{u\times v=(0,0,8)}
$$

(Cross product solved)

## 5\. How does this connect to area?

This is why we learned cross product.

$$
\text{Parallelogram area}=\|u\times v\|
$$

$$
\text{Triangle area}=\frac12\|u\times v\|
$$

For our example\:

$$
u\times v=(0,0,8)
$$

Magnitude\:

$$
\sqrt{0^2+0^2+8^2}=8
$$

Triangle area\:

$$
\boxed{\frac12\times8=4}
$$

Now you know exactly where the cross-product calculation comes from.

---

# 6\. Your first cross-product practice

We will start with simple calculations and increase difficulty gradually.

(Beginner practice)

[Submit answers]

**Our revised Chapter 1 sequence\:**

1. Vector magnitude and unit vector — learned.
2. Dot product and orthogonality — learned.
3. Angle and projections — learned, with further practice.
4. Cross product — learning now.
5. Area applications — after cross-product practice.
6. Matrix operations and determinants — next.

We will build understanding first, then speed. No more unexplained formulas or surprise questions.

## Prompt:
13/11/2026, 02:39:35

We covered chapter 1 almost so I know how to calculate cross product now by determinant method that how I answered previous questions. right now give me complete set of question for chapter 1 from basic to exam level. then we will move to chapter 2.

## Response:
13/11/2026, 02:39:38 · gpt-6

> **Clarified Chapter 1 syllabus content**
>
> 
>
> Worked for 27s

# Chapter 1 — Complete Practice Workbook: Vectors and Matrices

We'll now do a proper chapter-completion test, from beginner level through exam-level questions.

I've checked your IIT Madras Mathematics for Data Science-II Linear Algebra material. Chapter 1 is **Vector and Matrices**\. It covers vector fundamentals and operations, matrices, matrix multiplication and determinants. We'll also practise the dot product, projections and cross product applications we've been working on.

**How we'll use this workbook\:**

1. Solve questions in order: Basic → Intermediate → Advanced → Exam level.
2. Attempt each section before checking solutions.
3. I'll evaluate your concept recognition and calculation separately.
4. If you make a mistake, we'll revise that exact concept before moving forward.
5. We move to Chapter 2 only after you pass the Chapter 1 final mixed test.

Do not try to finish everything in one sitting. Accuracy comes first.

## Section A — Basic vector operations

**Skills tested\:** vector components, addition, subtraction, scalar multiplication, magnitude and unit vectors.

| Q | Practice question |
|--------|--------|
| A1 | If $u=(2,3)$, find $\\|u\\|$\. |
| A2 | Find the magnitude of $v=(3,-4,12)$\. |
| A3 | Find $u+v$, where $u=(2,3)$, $v=(4,1)$\. |
| A4 | Find $u-v$, where $u=(5,7)$, $v=(2,3)$\. |
| A5 | Find $3u$, where $u=(2,-1,4)$\. |
| A6 | Find $2u+3v$, where $u=(1,2)$, $v=(3,-1)$\. |
| A7 | Find the unit vector in the direction of $(3,4)$\. |
| A8 | Find the unit vector in the direction of $(2,3,6)$\. |
| A9 | Find the distance between points $A=(1,2)$ and $B=(4,6)$\. |
| A10 | If $u=(x,2)$ and $\\|u\\|=\sqrt{13}$, find possible values of $x$\. |

## Section B — Dot product and orthogonality

**Skills tested\:** scalar product, perpendicularity, unknown components and angle classification.

| Q | Practice question |
|--------|--------|
| B1 | Calculate $u\cdot v$, where $u=(2,3)$, $v=(4,5)$\. |
| B2 | Calculate $(1,2,3)\cdot(2,-1,4)$\. |
| B3 | Determine whether $(2,3)$ and $(3,-2)$ are orthogonal. |
| B4 | Find $k$ if $(1,k)$ and $(2,4)$ are perpendicular. |
| B5 | Find $k$ if $(2,k,1)$ and $(1,3,-2)$ are perpendicular. |
| B6 | Determine whether the angle between $u=(1,2)$ and $v=(3,4)$ is acute, right or obtuse. |
| B7 | If $u\cdot v=12$, $\\|u\\|=3$, and $\\|v\\|=4$, find $\cos\theta$\. |
| B8 | If $u$ and $v$ are nonzero vectors and $u\cdot v=0$, what is their relationship? |
| B9 | Find $x$ if $(x,2,1)\cdot(2,1,3)=9$\. |
| B10 | If $\\|u\\|=5$, $\\|v\\|=4$, and the angle between them is $60^\circ$, calculate $u\cdot v$\. |

## Section C — Angle, projection and scalar component

**Skills tested\:** angle formula, scalar projection and vector projection.

| Q | Practice question |
|--------|--------|
| C1 | Find the angle between $(1,0)$ and $(0,1)$\. |
| C2 | Find the angle between $(1,1)$ and $(1,0)$\. |
| C3 | Find the scalar projection of $u=(3,4)$ along $v=(1,0)$\. |
| C4 | Find the vector projection of $u=(3,4)$ onto $v=(1,0)$\. |
| C5 | Find the scalar projection of $u=(2,3)$ along $v=(2,0)$\. |
| C6 | Find the vector projection of $u=(2,3)$ onto $v=(2,0)$\. |
| C7 | Find the vector projection of $u=(2,1)$ onto $v=(1,1)$\. |
| C8 | Find the scalar projection of $u=(4,3)$ along $v=(0,1)$\. |

Remember the distinction\:

- Scalar projection gives a number.
- Vector projection gives a vector.

## Section D — Cross product and area

**Skills tested\:** determinant expansion, perpendicular vectors, parallelogram area and triangle area.

For three-dimensional vectors\:

$$
u=(a,b,c),\quad v=(d,e,f)
$$

$$
u\times v=
\begin{vmatrix}
i&j&k\\
a&b&c\\
d&e&f
\end{vmatrix}
$$

| Q | Practice question |
|--------|--------|
| D1 | Find $(1,0,0)\times(0,1,0)$\. |
| D2 | Find $(2,0,0)\times(0,3,0)$\. |
| D3 | Find $(1,2,0)\times(0,1,0)$\. |
| D4 | Find $(2,1,0)\times(1,3,0)$\. |
| D5 | Find $(1,2,3)\times(2,1,0)$\. |
| D6 | Find $(2,-1,3)\times(1,0,2)$\. |
| D7 | Find a vector perpendicular to both $(1,2,0)$ and $(0,1,1)$\. |
| D8 | Find the area of the parallelogram formed by $(2,0,0)$ and $(0,4,0)$\. |
| D9 | Find the area of the triangle formed by $(3,0,0)$ and $(0,2,0)$\. |
| D10 | Find the area of the parallelogram formed by $u=(1,2,0)$ and $v=(0,1,3)$\. |

**Important recognition rule\:**

- Perpendicular to both → cross product.
- Parallelogram area → magnitude of cross product.
- Triangle area → half the magnitude of cross product.

## Section E — Matrix fundamentals

**Skills tested\:** order, elements, matrix types, equality and transpose.

| Q | Practice question |
|--------|--------|
| E1 | State the order of a matrix having 3 rows and 4 columns. |
| E2 | How many elements are present in a $4\times5$ matrix? |
| E3 | Identify whether $\begin{bmatrix}1&0\\0&1\end{bmatrix}$ is an identity matrix. |
| E4 | Identify the type of matrix $\begin{bmatrix}2&0&0\\0&3&0\\0&0&4\end{bmatrix}$\. |
| E5 | Find the transpose of $\begin{bmatrix}1&2\\3&4\end{bmatrix}$\. |
| E6 | Find the transpose of $\begin{bmatrix}1&2&3\\4&5&6\end{bmatrix}$\. |
| E7 | If $A$ is $2\times3$, what is the order of $A^T$? |
| E8 | If $A=\begin{bmatrix}1&2\\3&4\end{bmatrix}$, find $a_{21}$ and $a_{12}$\. |
| E9 | Are two matrices equal if their corresponding elements are equal but their orders differ? Explain. |
| E10 | Is a $2\times3$ matrix a square matrix? |

## Section F — Matrix addition, subtraction and scalar multiplication

**Skills tested\:** element-wise operations and compatible matrix orders.

| Q | Practice question |
|--------|--------|
| F1 | Find $A+B$, where $A=\begin{bmatrix}1&2\\3&4\end{bmatrix}$, $B=\begin{bmatrix}5&6\\7&8\end{bmatrix}$\. |
| F2 | Find $A-B$, where $A=\begin{bmatrix}5&7\\8&9\end{bmatrix}$, $B=\begin{bmatrix}2&3\\4&1\end{bmatrix}$\. |
| F3 | Find $3A$, where $A=\begin{bmatrix}1&-2\\3&4\end{bmatrix}$\. |
| F4 | Find $2A+3B$, where $A=\begin{bmatrix}1&0\\2&1\end{bmatrix}$, $B=\begin{bmatrix}0&2\\1&3\end{bmatrix}$\. |
| F5 | Can a $2\times3$ matrix be added to a $3\times2$ matrix? Why? |
| F6 | If $A+B$ is defined, what must be true about the orders of $A$ and $B$? |
| F7 | Find $A+2B$, where $A=\begin{bmatrix}1&2&3\\4&5&6\end{bmatrix}$, $B=\begin{bmatrix}2&0&1\\1&2&0\end{bmatrix}$\. |

## Section G — Matrix multiplication

**Skills tested\:** dimension compatibility, row-by-column multiplication and product order.

| Q | Practice question |
|--------|--------|
| G1 | If $A$ is $2\times3$ and $B$ is $3\times4$, find the order of $AB$\. |
| G2 | If $A$ is $2\times3$ and $B$ is $3\times4$, is $BA$ defined? |
| G3 | If $A$ is $3\times2$ and $B$ is $2\times3$, state the orders of $AB$ and $BA$\. |
| G4 | Calculate $\begin{bmatrix}1&2\\3&4\end{bmatrix}\begin{bmatrix}2&0\\1&3\end{bmatrix}$\. |
| G5 | Calculate $\begin{bmatrix}1&2&3\\4&5&6\end{bmatrix}\begin{bmatrix}1\\2\\3\end{bmatrix}$\. |
| G6 | Calculate $\begin{bmatrix}1&0\\0&1\end{bmatrix}\begin{bmatrix}3&4\\5&6\end{bmatrix}$\. |
| G7 | Given $A=\begin{bmatrix}1&2\\0&1\end{bmatrix}$, find $A^2$\. |
| G8 | Give an example showing why $AB$ need not equal $BA$\. |
| G9 | If $A$ is $m\times n$ and $B$ is $p\times q$, what condition is required for $AB$ to exist? |
| G10 | If $A$ is $3\times2$ and $B$ is $2\times5$, how many entries will $AB$ contain? |

**Matrix multiplication recognition rule\:**

$$
(m\times n)(n\times p)=m\times p
$$

The inner dimensions must match. The outer dimensions give the answer's order.

## Section H — Determinants

**Skills tested\:** 2×2 determinant, 3×3 determinant, cofactor expansion and determinant properties.

The determinant of a 2×2 matrix is\:

$$
\det(A)=
\begin{vmatrix}a&b\\c&d\end{vmatrix}
=ad-bc
$$

| Q | Practice question |
|--------|--------|
| H1 | Find $\begin{vmatrix}2&3\\1&4\end{vmatrix}$\. |
| H2 | Find $\begin{vmatrix}5&2\\3&1\end{vmatrix}$\. |
| H3 | Find $\begin{vmatrix}1&2\\2&4\end{vmatrix}$\. |
| H4 | Find $k$ if $\begin{vmatrix}k&2\\3&4\end{vmatrix}=10$\. |
| H5 | Find $\begin{vmatrix}1&2&3\\0&1&4\\5&6&0\end{vmatrix}$\. |
| H6 | Find $\begin{vmatrix}2&1&0\\3&4&1\\1&2&3\end{vmatrix}$\. |
| H7 | Calculate the determinant of the upper triangular matrix $\begin{bmatrix}2&3&1\\0&4&5\\0&0&6\end{bmatrix}$\. |
| H8 | What is the determinant of an identity matrix of order 3? |
| H9 | What is the determinant of a matrix having an entire row of zeros? |
| H10 | If two rows of a matrix are identical, what is its determinant? |
| H11 | If $\det(A)=5$, find $\det(A^T)$\. |
| H12 | If $\det(A)=3$ and $\det(B)=4$, find $\det(AB)$\. |
| H13 | If two rows of a matrix are interchanged, what happens to its determinant? |
| H14 | If one row is multiplied by 5, how does the determinant change? |
| H15 | If $\det(A)=0$, is the matrix invertible? Explain. |

These determinant questions follow the determinant section and properties in your course material. fileciteturn14file2

## Section I — Inverse matrices

**Skills tested\:** invertibility, determinant condition and 2×2 inverse.

For a 2×2 matrix\:

$$
A=\begin{bmatrix}a&b\\c&d\end{bmatrix}
$$

$$
A^{-1}=\frac1{ad-bc}
\begin{bmatrix}d&-b\\-c&a\end{bmatrix}
$$

provided $ad-bc\neq0$\.

| Q | Practice question |
|--------|--------|
| I1 | Is $A=\begin{bmatrix}1&2\\2&4\end{bmatrix}$ invertible? |
| I2 | Find the inverse of $\begin{bmatrix}1&2\\3&4\end{bmatrix}$\. |
| I3 | Find the inverse of $\begin{bmatrix}2&1\\1&1\end{bmatrix}$\. |
| I4 | Find $k$ if $\begin{bmatrix}k&2\\3&6\end{bmatrix}$ is singular. |
| I5 | If $AA^{-1}=I$, what does $I$ represent? |
| I6 | If $\det(A)=5$, find $\det(A^{-1})$\. |
| I7 | Can a non-square matrix have an ordinary two-sided inverse? Explain. |

## Section J — Exam-level mixed questions

(Important: No topic labels)

These questions deliberately mix concepts. In your actual exam, you won't be told which formula to use.

For every question, write\:

1. Concept identified.
2. Formula or method selected.
3. Calculation.
4. Final answer.

| Q | Question |
|--------|--------|
| J1 | Given $u=(2,-1,2)$, find a vector of unit length in its direction. |
| J2 | Given $u=(1,2,3)$, $v=(2,-1,1)$, calculate the product of their corresponding components and add the results. |
| J3 | Find $k$ such that the vectors $(k,2)$ and $(4,-2)$ are perpendicular. |
| J4 | Two vectors have lengths 6 and 4 and make an angle of $60^\circ$\. Find their dot product. |
| J5 | Find the vector projection of $(4,3)$ onto $(1,0)$\. |
| J6 | Find a vector perpendicular to both $(1,2,3)$ and $(2,1,0)$\. |
| J7 | Find the area of a triangle formed by vectors $(2,0,0)$ and $(0,5,0)$\. |
| J8 | $A$ has order $3\times4$ and $B$ has order $4\times2$\. Find the order of $AB$\. |
| J9 | Calculate $AB$, where $A=\begin{bmatrix}1&2\\2&1\end{bmatrix}$, $B=\begin{bmatrix}2&1\\1&2\end{bmatrix}$\. |
| J10 | Find the determinant of $\begin{bmatrix}3&2\\6&4\end{bmatrix}$\. What does the result tell you about invertibility? |
| J11 | Find $k$ if $\begin{bmatrix}k&1\\2&3\end{bmatrix}$ has determinant 7. |
| J12 | If $A$ is $2\times3$, $B$ is $3\times2$, determine the orders of $AB$ and $BA$\. |
| J13 | If $\det(A)=2$, calculate $\det(3A)$ for a 2×2 matrix. |
| J14 | If $\det(A)=-4$, find $\det(A^{-1})$\. |
| J15 | Given $A=\begin{bmatrix}1&2\\3&4\end{bmatrix}$, calculate $A^T$ and $\det(A)$\. |

## How to complete this workbook

There are 82 questions in total. We'll work in manageable batches rather than checking all 82 at once.

## Chapter 1 completion tracker

**Progress**

# /10

Mark a section complete only after we have checked your answers and corrected mistakes.

## Let's start: Section A

Do only **A1–A5** first. Show your calculations, not just final answers.

I'll check each answer, explain mistakes and then give you A6–A10.

One important point: your course PDF's Chapter 1 contents include vector introduction and matrix operations, while dot-product material is also developed in the later inner-product chapter. We're retaining our current vector practice sequence so you don't lose the concepts we've already trained. fileciteturn16file1

**Start with A1–A5. We won't move ahead until you understand them.**

## Prompt:
13/11/2026, 18:59:43

Answers 
Section A 
A1 = root(13)
A2 = 13
A3 = (6,4)
A4 = (3,4)
A5 = (6,-3,12)
A6 = (2,4) + (9,-3) = (11,1)
A7 = 5
A8 = 7
A9 = Using distance formula root[(x2-x1)+(y2-y1)] answer is 5 (Get help from google)
A10 = x=3
Section B 
B1 = (8,15)
B2 = (2,-2,12)
B3 = dot prod is 0 so yes its orthogonal
B4 = k= 1/2
B5 = k=0
B6 = Acute Angle
B7 = 0degree 
B8 = Relation maybe its perpendicular to each other both vectors. values can be non zero but when we do dot products answer can be 0 which leads to orthogonal and perpendicular
B9 = x=2
B10 = got help from google answer is 10 but I learn new approach to tackle this question
Section C
C1 = 90Degree angle 
C2 = 45 Degree angle 
C3 = 3
C4 = (3,0)
C5 = 2 
C6 (2,0)
C7 = 3 
C8 = (3/2,3/2)
Section D 
D1 = (0,0,1) 
D2 = (0,0,6)
D3 = (0,0,1)
D4 = (0,0,5)
D5 = (-3,6,-3)
D6 = (-2,-1,1)
D7 = (2,-1,1)
D8 = 8
D9 = 3
D10 = sqrt{46}
Section E 
E1 = 3 X 4 
E2 = 20
E3 = Yes it Identity Matrix because Diagonal entries are 1 and 1 
E4 = Scaler Matrix. In Scaler matrix entries are any K Number but its must be diagonal
E5 = [1 3 \n 2 4]
E6 = [ 1 4 \n 2 5\n 3 6]
E7 = 3 X 2 
E8 = a21 = 3, a12 = 2

## Prompt:
14/11/2026, 02:21:41

Answers 
Section A 
A1 = root(13)
A2 = 13
A3 = (6,4)
A4 = (3,4)
A5 = (6,-3,12)
A6 = (2,4) + (9,-3) = (11,1)
A7 = 5
A8 = 7
A9 = Using distance formula root[(x2-x1)+(y2-y1)] answer is 5 (Get help from google)
A10 = x=3
Section B 
B1 = (8,15)
B2 = (2,-2,12)
B3 = dot prod is 0 so yes its orthogonal
B4 = k= 1/2
B5 = k=0
B6 = Acute Angle
B7 = 0degree 
B8 = Relation maybe its perpendicular to each other both vectors. values can be non zero but when we do dot products answer can be 0 which leads to orthogonal and perpendicular
B9 = x=2
B10 = got help from google answer is 10 but I learn new approach to tackle this question
Section C
C1 = 90Degree angle 
C2 = 45 Degree angle 
C3 = 3
C4 = (3,0)
C5 = 2 
C6 (2,0)
C7 = 3 
C8 = (3/2,3/2)
Section D 
D1 = (0,0,1) 
D2 = (0,0,6)
D3 = (0,0,1)
D4 = (0,0,5)
D5 = (-3,6,-3)
D6 = (-2,-1,1)
D7 = (2,-1,1)
D8 = 8
D9 = 3
D10 = sqrt{46}
Section E 
E1 = 3 X 4 
E2 = 20
E3 = Yes it Identity Matrix because Diagonal entries are 1 and 1 
E4 = Scaler Matrix. In Scaler matrix entries are any K Number but its must be diagonal
E5 = [1 3 \n 2 4]
E6 = [ 1 4 \n 2 5\n 3 6]
E7 = 3 X 2 
E8 = a21 = 3, a12 = 2
E9 = If the two matrix are equal. their order must equal or same and there element also match establish both matrix are same. if there orders are different then that matrix will be not same. 
E10 = Yes, Its Square matrix. 
Section F 
F1 = [6 9 \n 10 12]
F2 = [ 3 4 \n 4 8]
F3 = [3 -6 \n 9 12]
F4 = [2 6 \n 7 11]
F5 = Yes It can add, for Matrix Addition m x n and n x p mean for matrix addition first matrix column == second matrix row if its matching we can add two matrix. 
F6 = There rows must be same to calculate A+B
F7 = [5 2 5\n 6 9 6]
Section G 
G1 = 2 X 4 
G2  = Not Defined AB Can defined by this matrix but BA can not because B = 3 X 4 A = 2 X 3 there columns are not matching means no order means not defined
G3 = Yes defined both AB and BA Can be defined columns are matching. 
G4 = [4 6 \n 10 12]
G5 = [14 32]
G6 = [3 4 \n 5 6]
G7 = [1 4 \n 0 1}
G9= there Order must be match to calculate AB. 
G10 = 15
Section H — Determinants
H1 = 6
H2 = -1
H3 = 0
H4 = 4
H5 = 1
H6 = 12
H7 = 12 
H8 = 1
H9 = 0
H10 = 0
H11 = 5
H12 = 12
H13 = it becomes negative determinant|
H14 = Determinant will multiple by Scaler value. 

Skipping question moved to section J
J1 = 3 
J2 = 3
J3 = 1 
J4 = 12
J5 = (4,0)
J6 = Yes they are perpendicular
J7 = 5
J8 = 6
J9 = [4 5 \n 5 4]
J10 = Det(A) = 0 not invertible because determinant is zero. 
J11 = K=3
J12 = AB = 2 X 2, BA = 3 X 3
J13 = 1/-4
J14

## Prompt:
14/11/2026, 02:25:23

Answers 
Section A 
A1 = root(13)
A2 = 13
A3 = (6,4)
A4 = (3,4)
A5 = (6,-3,12)
A6 = (2,4) + (9,-3) = (11,1)
A7 = 5
A8 = 7
A9 = Using distance formula root[(x2-x1)+(y2-y1)] answer is 5 (Get help from google)
A10 = x=3
Section B 
B1 = (8,15)
B2 = (2,-2,12)
B3 = dot prod is 0 so yes its orthogonal
B4 = k= 1/2
B5 = k=0
B6 = Acute Angle
B7 = 0degree 
B8 = Relation maybe its perpendicular to each other both vectors. values can be non zero but when we do dot products answer can be 0 which leads to orthogonal and perpendicular
B9 = x=2
B10 = got help from google answer is 10 but I learn new approach to tackle this question
Section C
C1 = 90Degree angle 
C2 = 45 Degree angle 
C3 = 3
C4 = (3,0)
C5 = 2 
C6 (2,0)
C7 = 3 
C8 = (3/2,3/2)
Section D 
D1 = (0,0,1) 
D2 = (0,0,6)
D3 = (0,0,1)
D4 = (0,0,5)
D5 = (-3,6,-3)
D6 = (-2,-1,1)
D7 = (2,-1,1)
D8 = 8
D9 = 3
D10 = sqrt{46}
Section E 
E1 = 3 X 4 
E2 = 20
E3 = Yes it Identity Matrix because Diagonal entries are 1 and 1 
E4 = Scaler Matrix. In Scaler matrix entries are any K Number but its must be diagonal
E5 = [1 3 \n 2 4]
E6 = [ 1 4 \n 2 5\n 3 6]
E7 = 3 X 2 
E8 = a21 = 3, a12 = 2
E9 = If the two matrix are equal. their order must equal or same and there element also match establish both matrix are same. if there orders are different then that matrix will be not same. 
E10 = Yes, Its Square matrix. 
Section F 
F1 = [6 9 \n 10 12]
F2 = [ 3 4 \n 4 8]
F3 = [3 -6 \n 9 12]
F4 = [2 6 \n 7 11]
F5 = Yes It can add, for Matrix Addition m x n and n x p mean for matrix addition first matrix column == second matrix row if its matching we can add two matrix. 
F6 = There rows must be same to calculate A+B
F7 = [5 2 5\n 6 9 6]
Section G 
G1 = 2 X 4 
G2  = Not Defined AB Can defined by this matrix but BA can not because B = 3 X 4 A = 2 X 3 there columns are not matching means no order means not defined
G3 = Yes defined both AB and BA Can be defined columns are matching. 
G4 = [4 6 \n 10 12]
G5 = [14 32]
G6 = [3 4 \n 5 6]
G7 = [1 4 \n 0 1}
G9= there Order must be match to calculate AB. 
G10 = 15
Section H — Determinants
H1 = 6
H2 = -1
H3 = 0
H4 = 4
H5 = 1
H6 = 12
H7 = 12 
H8 = 1
H9 = 0
H10 = 0
H11 = 5
H12 = 12
H13 = it becomes negative determinant|
H14 = Determinant will multiple by Scaler value. 

Skipping question moved to section J
J1 = 3 
J2 = 3
J3 = 1 
J4 = 12
J5 = (4,0)
J6 = Yes they are perpendicular
J7 = 5
J8 = 6
J9 = [4 5 \n 5 4]
J10 = Det(A) = 0 not invertible because determinant is zero. 
J11 = K=3
J12 = AB = 2 X 2, BA = 3 X 3
J13 = 18
J14 = 1/-4
J15 = AT = [1 3 \n 2 4] Det(A) =-2

## Response:
14/11/2026, 02:25:29 · gpt-6

> **Checking vector answers**
>
> I’m reviewing each result against the formulas. Most early computations are correct, but several responses confuse magnitudes or componentwise multiplication with dot products. I’m also flagging incomplete sign possibilities and checking projection calculations.
>
> **Verifying remaining sections**
>
> I’m finding additional errors in projections, matrix classification, dimensions, multiplication, and determinants. Many cross products are correct, while several matrix and determinant answers need correction or more precise dimensional notation.
>
> **Finalizing the review**
>
> I’m consolidating the assessment: strengths include cross products, determinants, and many basic operations. I’m separating fully correct, partial, incorrect, and omitted items so the final feedback is accurate and useful.
>
> **Checked vector answers and finalized the review**
>
> 
>
> ****
>
> 
>
> Worked for 21s

I have checked your answers section by section. You have made good progress, especially in **cross products, matrix multiplication, determinants and mixed questions**\. However, there are a few recurring concept-confusion errors that we should fix before moving forward.

# Chapter 1 — Evaluation

# 71

Fully correct

# 7

Partial credit

# 15

Incorrect

---

**93 questions attempted**

The 7 partially correct answers receive credit for the correct result, method, or concept where applicable. This is a learning assessment, not an official exam score.

## 1\. Section-wise performance

| Section | Correct | Partial | Incorrect |
|--------|--------|--------|--------|
| A — Vector basics | 6 | 2 | 2 |
| B — Dot product | 7 | 0 | 3 |
| C — Projection and angles | 6 | 0 | 2 |
| D — Cross product | 10 | 0 | 0 |
| E — Matrix fundamentals | 8 | 0 | 2 |
| F — Matrix operations | 4 | 1 | 2 |
| G — Matrix multiplication | 6 | 3 | 0 |
| H — Determinants | 12 | 0 | 2 |
| J — Mixed exam | 12 | 1 | 2 |

(Strongest section: D — Cross product)

You got all 10 cross-product questions correct. That is a good sign that you understand the determinant method.

---

## 2\. Corrections — Section A

**A7 — Unit vector in the direction of (3,4)**

You answered 5. That is the magnitude, not the unit vector.

First calculate the magnitude\:

$$
\|u\|=\sqrt{3^2+4^2}=5
$$

Then divide every component by the magnitude\:

$$
\hat u=\left(\frac35,\frac45\right)
$$

**Correct answer\:** $(3/5,4/5)$

**A8 — Unit vector in the direction of (2,3,6)**

You answered 7, which is the magnitude.

$$
\|u\|=\sqrt{2^2+3^2+6^2}=7
$$

The unit vector is\:

$$
\boxed{(2/7,3/7,6/7)}
$$

**A9 — Distance between two points**

Your final answer, 5, is correct. Your written formula needs a correction: you must square both coordinate differences.

For A = (1,2), B = (4,6)\:

$$
d=\sqrt{(4-1)^2+(6-2)^2}
$$

$$
=\sqrt{9+16}=\boxed{5}
$$

**A10 — Find x when the magnitude is √13**

$$
\sqrt{x^2+2^2}=\sqrt{13}
$$

$$
x^2+4=13
$$

$$
x^2=9
$$

$$
\boxed{x=3\text{ or }x=-3}
$$

You gave only one possible answer.

## 3\. Corrections — Section B

Your biggest issue here is understanding what a dot product produces.

**A dot product always produces a scalar (a single number), not a vector.**

**B1**

$$
(2,3)\cdot(4,5)
$$

$$
=2(4)+3(5)=8+15
$$

$$
\boxed{23}
$$

You answered (8,15), which is component-wise multiplication.

**B2**

$$
(1,2,3)\cdot(2,-1,4)
$$

$$
=2-2+12=\boxed{12}
$$

Again, the answer must be a scalar.

**B4 — Find k for perpendicular vectors**

$$
(1,k)\cdot(2,4)=0
$$

$$
2+4k=0
$$

$$
4k=-2
$$

$$
\boxed{k=-1/2}
$$

You wrote positive 1/2. Watch the negative sign when transposing terms.

Your B5, B6, B7, B8, B9 and B10 are correct.

## 4\. Corrections — Section C

**C7 — Vector projection of (2,1) onto (1,1)**

You answered 3. That is the dot product, not the vector projection.

The vector projection formula is\:

$$
\operatorname{proj}_v u=
\frac{u\cdot v}{\|v\|^2}v
$$

Substitute\:

$$
=\frac{2(1)+1(1)}{1^2+1^2}(1,1)
$$

$$
=\frac32(1,1)
$$

$$
\boxed{(3/2,3/2)}
$$

**C8 — Scalar projection of (4,3) along (0,1)**

You answered (3/2,3/2), which is a vector. The question asks for a scalar.

$$
\frac{(4,3)\cdot(0,1)}{\|(0,1)\|}
=\frac{3}{1}
=\boxed{3}
$$

Remember this distinction\:

| Operation | Output |
|--------|--------|
| Dot product | Scalar |
| Scalar projection | Scalar |
| Vector projection | Vector |
| Cross product | Vector |

## 5\. Corrections — Section E

**E4 — Identify the matrix type**

$$
\begin{bmatrix}
2&0&0\\
0&3&0\\
0&0&4
\end{bmatrix}
$$

Your answer: Scalar matrix.

Correct answer: **Diagonal matrix**\.

A scalar matrix must have equal diagonal entries.

For example\:

$$
\begin{bmatrix}
3&0\\
0&3
\end{bmatrix}
$$

This is a scalar matrix because both diagonal entries are equal.

**E10 — Is a 2 × 3 matrix square?**

No. A square matrix must have the same number of rows and columns.

- 2 × 2 = Square
- 3 × 3 = Square
- 2 × 3 = Not square
- 3 × 2 = Not square

## 6\. Corrections — Section F

**F1 — Matrix addition**

$$
\begin{bmatrix}1&2\\3&4\end{bmatrix}
+
\begin{bmatrix}5&6\\7&8\end{bmatrix}
$$

$$
=\boxed{\begin{bmatrix}6&8\\10&12\end{bmatrix}}
$$

You wrote 9 instead of 8 in the top-right position.

**F5 — Can a 2 × 3 matrix be added to a 3 × 2 matrix?**

No.

Your answer confused matrix addition with matrix multiplication.

For addition, both matrices must have exactly the same order.

**F6 — If A+B is defined, what must be the orders?**

Both rows AND columns must match.

For example, a 2 × 3 matrix can only be added to another 2 × 3 matrix.

## 7\. Corrections — Section G

You have a good understanding of multiplication. Three answers need more precise presentation.

**G3**

Given A is 3 × 2 and B is 2 × 3\:

- AB = 3 × 3
- BA = 2 × 2

Both are defined. Your concept was correct, but include the resulting dimensions.

**G5**

Your numerical entries, 14 and 32, are correct.

But the result is a 2 × 1 matrix, not a 1 × 2 matrix\:

$$
\boxed{\begin{bmatrix}14\\32\end{bmatrix}}
$$

**G9 — Condition for AB**

If A is $m\times n$ and B is $p\times q$, multiplication is defined only when\:

$$
\boxed{n=p}
$$

The resulting matrix has order $m\times q$\.

## 8\. Corrections — Section H

Two determinant calculations need attention.

**H1**

$$
\begin{vmatrix}2&3\\1&4\end{vmatrix}
$$

$$
=(2)(4)-(3)(1)
$$

$$
=8-3=\boxed{5}
$$

You answered 6.

**H7 — Upper triangular matrix**

$$
\begin{vmatrix}
2&3&1\\
0&4&5\\
0&0&6
\end{vmatrix}
$$

For a triangular matrix, multiply the diagonal elements\:

$$
\det(A)=2\times4\times6
$$

$$
\boxed{48}
$$

You answered 12.

Your remaining H1–H14 answers were correct except these two.

---

## 9\. Corrections — Section J

**J1 — Unit vector in the direction of (2,-1,2)**

You answered 3, which is the magnitude.

$$
\|u\|=\sqrt{2^2+(-1)^2+2^2}=3
$$

Therefore\:

$$
\boxed{\hat u=(2/3,-1/3,2/3)}
$$

**J6 — Vector perpendicular to both vectors**

You correctly identified that the required vector must be perpendicular, but you didn't provide the actual vector.

$$
(1,2,3)\times(2,1,0)
$$

$$
\boxed{(-3,6,-3)}
$$

**J8 — Order of AB**

A is 3 × 4 and B is 4 × 2.

$$
AB=(3\times4)(4\times2)
$$

The resulting order is\:

$$
\boxed{3\times2}
$$

You answered 6, which is the number of elements in the resulting matrix, not its order.

Your J2–J5, J7 and J9–J15 answers are correct.

---

# 10\. What we need to improve next

Your results show three main learning gaps\:

**Priority 1 — Unit vectors** (Needs practice)

You repeatedly gave the magnitude when asked for the unit vector.

---

**Priority 2 — Dot product and projection** (Needs revision)

You sometimes give component-wise multiplication instead of a dot product, and confuse scalar projection with vector projection.

---

**Priority 3 — Matrix rules** (Needs revision)

Matrix addition, diagonal matrices, scalar matrices, and matrix order need more practice.

Your cross product and determinant methods are progressing well, but let's not assume the entire chapter is mastered yet.

## 11\. Questions you haven't attempted

You skipped the following\:

- Section G: G8
- Section H: H15
- Section I: I1–I7 (the entire inverse-matrix section)

We should complete these before declaring Chapter 1 finished.

## Next step: Targeted correction round

Let's first fix the three biggest recurring mistakes. I want to check whether you can recognize the correct operation without being told which formula to use.

**Five-question concept check** (Practice)

Choose one answer for each question. Your score will be calculated after submission.

[Check my answers]

After this correction round, we'll complete the missing inverse-matrix questions and G8/H15. We will not move to the next chapter until these concepts are reliable.

## Prompt:
14/11/2026, 20:36:45

Section H&#x20;

H15 = No if det is 0 then matrix can't be invertible

Section I&#x20;

I1 = A is not invertible because det is 0 and 1/0 is not acceptable in maths.&#x20;

I2 = [[1/-2,1][3/-2,1/-2]]

I3 = [[1,-1][-1,2]]

I4 = Yes its singular because det is 1

I5 = I means Identity Matrix.&#x20;

I6 = 1/5

**Five-question concept check** &#x20;

1. \= (6/10, 8/10)
2. \= (8,15)
3. \= 3
4. \= for Addition of matrix order must be equal and for matrix multiple order should m x n & n x p.&#x20;
5. 10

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



---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)