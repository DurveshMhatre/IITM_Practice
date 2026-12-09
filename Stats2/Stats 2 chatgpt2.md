# Daily Statistics practice

**User:** Anonymous  
**Created:** 11/12/2026 18:26:32  
**Updated:** 11/20/2026 18:42:04  
**Exported:** 11/22/2026 15:52:30  
**Link:** [https://chatgpt.com/c/6af5b780-9724-83ee-b481-3da945323eb3](https://chatgpt.com/c/6af5b780-9724-83ee-b481-3da945323eb3)  

## Response:
12/11/2026, 18:26:13 · gpt-6

# Daily Statistics Practice - Lesson 3

**Topic: Applying Combinations in Probability**

(Statistics I → Statistics II)

Beginner to exam level

Yesterday, we learned how to calculate combinations. Today, we'll use combinations to solve probability questions involving selection without replacement.

This is directly relevant to the 52-card question in your exam paper.

## 1\. Understand the question type

Suppose a bag contains\:

- 5 red balls
- 3 blue balls

You randomly select 2 balls without replacement.

What is the probability of selecting exactly 1 red ball?

First, identify the clues\:

| Question information | What it tells us |
|--------|--------|
| Select 2 balls | We are choosing objects |
| Without replacement | The first selection is not returned |
| Exactly 1 red | We need a specific favourable selection |
| Order does not matter | Use combinations |

## 2\. The probability approach

For equally likely selections\:

$$
P(E)=\frac{\text{Number of favourable selections}}{\text{Total possible selections}}
$$

**Step 1 - Calculate total possible selections.**

There are 8 balls altogether, and we select 2.

So the total number of selections is 28.

**Step 2 - Calculate favourable selections.**

We need exactly 1 red and 1 blue.

- Select 1 red from 5.
- Select 1 blue from 3.

$$
{5\choose1}\times{3\choose1}
=5\times3=15
$$

**Step 3 - Calculate probability.**

$$
P(\text{exactly 1 red})=\frac{15}{28}
$$

(Final answer)

$$
\boxed{P(E)=0.5357}
$$

The important insight: when two different categories are required, count the selections from each category and multiply them.

## 3\. How to recognise which combination to use

| Question wording | Counting approach |
|--------|--------|
| Both red | Choose the required number of red balls |
| Exactly one red | Choose 1 red × choose remaining blue |
| At least one red | Often easier using the complement |
| Given one king | Apply the condition first, then count |

Remember the difference\:

- **Exactly\:** only the specified number.
- **At least\:** the specified number or more.
- **At most\:** the specified number or fewer.
- **Given\:** conditional probability; restrict the sample space first.

---

## 4\. Your practice assessment

Try these four questions. They progress from basic combinations to an exam-style conditional probability problem.

**Combination in probability** (/4 answered)

[Submit my answers]

## 5\. One important exam habit

Before solving any probability question involving selection, write these three things on rough paper\:

1. Total available objects ($n$\).
2. Number of objects selected ($r$\).
3. Whether order matters and whether selection is with or without replacement.

This small habit will help prevent formula-selection mistakes.

**Next lesson\:** Conditional probability using combinations - we'll practise why the denominator changes when the question says "given that".

## Response:
13/11/2026, 18:43:05 · gpt-6

# Daily Statistics Practice - Lesson 4

**Topic: Conditional Probability using Combinations**

(Statistics I + Statistics II)

Intermediate foundation

Today we'll learn an important exam skill: how to solve a probability question when it says **"given that"**, especially when objects are selected without replacement.

## 1\. What changes when a question says "given"?

Suppose a bag contains 4 red balls and 3 blue balls. You select 2 balls.

Now imagine the question tells you\:

"Given that at least one selected ball is red, what is the probability that both balls are red?"

The condition changes the sample space. We no longer consider every possible selection. We consider only selections satisfying the condition.

Here\:

- $A$ \= both balls are red.
- $B$ \= at least one ball is red.
- $A\cap B$ \= both red and at least one red. This is simply both red.

## 2\. Fully worked example

**Step 1 - Calculate all possible selections.**

There are 7 balls, and we select 2\:

$$
{7\choose2}=\frac{7!}{2!5!}=21
$$

**Step 2 - Count selections satisfying the condition.**

We need at least one red ball.

An easier method is to subtract the selections containing no red balls.

There are 3 blue balls\:

$$
\text{At least one red}
={7\choose2}-{3\choose2}
$$

$$
=21-3=18
$$

**Step 3 - Count favourable selections.**

Both balls must be red. Select 2 from 4 red balls\:

$$
{4\choose2}=6
$$

**Step 4 - Calculate the conditional probability.**

$$
P(A\mid B)=\frac{6}{18}
$$

$$
\boxed{P(A\mid B)=\frac13=0.3333}
$$

(Final answer: 0.3333)

**What you should learn\:** The denominator is not always the total number of original outcomes. When a condition is given, count only the outcomes satisfying that condition.

## 3\. Important exam recognition techniques

| Words in question | What to do |
|--------|--------|
| Given that | Restrict the sample space |
| At least one | Consider using the complement |
| Exactly two | Count only two |
| Without replacement | The available objects change |
| Both A and B | Count the intersection |

## 4\. Your practice questions

Do these without looking for solutions. Show your calculations, not just the final answer.

**Q1 - Basic conditional probability**

A bag contains 5 red balls and 3 blue balls. Two balls are drawn without replacement.

Given that the first ball is red, find the probability that the second ball is blue.

**Q2 - Combination application**

A box contains 6 white balls and 4 black balls. Two balls are selected randomly.

Given that at least one ball is black, find the probability that both balls are black.

**Q3 - Card probability**

Two cards are drawn from a standard deck of 52 cards without replacement.

Given that at least one card is a queen, find the probability that both cards are queens.

**Q4 - Exam-level application**

Five cards are drawn from a standard deck of 52 cards.

Let\:

- $X$ \= number of queens drawn.
- $Y$ \= number of kings drawn.

Find\:

$$
P(X=2\mid Y=1)
$$

Hint: After fixing one king, how many cards remain? How many of those are queens, and how many are neither queens nor kings?

---

## 5\. Your answer format

For each question, write\:

1. Given information.
2. What is being asked?
3. Which formula or counting method applies?
4. Calculation.
5. Final probability.

**Next lesson\:** Binomial distribution - how to recognize questions involving a fixed number of independent trials, such as repeated coin tosses and success/failure experiments.

## Response:
14/11/2026, 18:07:34 · gpt-6

# Daily Statistics Practice - Lesson 5

**Topic: Binomial Distribution**

(Statistics I)

Beginner → exam level

Today we're moving from combinations and conditional probability to the **Binomial Distribution**\.

This is an important prerequisite for understanding joint probability questions in Statistics II.

## 1\. What is a Binomial Distribution?

A Binomial Distribution calculates the probability of getting a particular number of successes in a fixed number of independent trials.

For example\:

- Tossing a coin 5 times and counting the heads.
- Attempting 10 questions and counting correct answers.
- Inspecting 20 products and counting defective products.

Every trial has only two possible outcomes\:

- Success
- Failure

Success doesn't necessarily mean something good. It simply means the outcome we're interested in.

## 2\. Four conditions to recognise a Binomial question

A question follows a Binomial Distribution when\:

1. **Fixed number of trials\:** For example, exactly 5 coin tosses.
2. **Two outcomes\:** Success or failure.
3. **Independent trials\:** One trial doesn't affect another.
4. **Constant probability\:** Probability of success stays the same in every trial.

If all four conditions hold, consider the Binomial Distribution.

## 3\. The Binomial formula

The combination part counts how many ways the successes can occur among the trials.

The full probability formula is\:

$$
P(X=x)={}^{n}C_x p^x(1-p)^{n-x}
$$

Understand each symbol\:

| Symbol | Meaning |
|--------|--------|
| $n$ | Total number of trials |
| $x$ | Required number of successes |
| $p$ | Probability of success |
| $1-p$ | Probability of failure |
| ${}^{n}C_x$ | Number of ways to arrange the successes among trials |

## 4\. Fully worked example

**Question\:** A fair coin is tossed 5 times. Find the probability of getting exactly 2 heads.

**Step 1 - Identify the information.**

- Total tosses: $n=5$
- Required heads: $x=2$
- Probability of head: $p=0.5$
- Probability of tail: $1-p=0.5$

**Step 2 - Write the formula.**

$$
P(X=x)={}^{n}C_xp^x(1-p)^{n-x}
$$

**Step 3 - Substitute the values.**

$$
P(X=2)={}^{5}C_2(0.5)^2(0.5)^{5-2}
$$

**Step 4 - Calculate the combination.**

$$
{}^{5}C_2=\frac{5!}{2!3!}=10
$$

**Step 5 - Calculate the probability.**

$$
=10\times0.25\times0.125
$$

$$
=\boxed{0.3125}
$$

(Final answer: 0.3125)

## 5\. Important exam wording

Pay attention to these phrases\:

| Question wording | What you need |
|--------|--------|
| Exactly 2 successes | $P(X=2)$ |
| Exactly 3 failures | Convert to successes if necessary |
| At least 2 successes | $P(X\geq2)$, add probabilities |
| At most 2 successes | $P(X\leq2)$, add probabilities |
| More than 2 successes | $P(X>2)$ |

**Important\:** The formula gives the probability of exactly $x$ successes. For "at least" and "at most", you generally need to add multiple probabilities.

---

## 6\. Your Binomial practice assessment

Try these four questions independently. Do not use a calculator for the initial formula selection. Show your substitutions and calculations.

**Binomial checkpoint** (/4 answered)

### 7\. Written working

Along with the multiple-choice answers, write the following for Q1 and Q2\:

- $n=$
- $x=$
- $p=$
- $1-p=$
- Formula substitution
- Final answer

For Q3, explain why you need to add two probabilities instead of calculating only $P(X=5)$\.

**Next lesson\:** Poisson Distribution - how to recognise and solve questions involving the number of events occurring within a fixed time, distance or area.

## Response:
15/11/2026, 18:04:32 · gpt-6

# Daily Statistics Practice — Lesson 6

**Topic: Poisson Distribution**

(Statistics I)

Beginner → exam level

Today we'll learn the Poisson Distribution, the next major probability distribution after Binomial.

The most important skill today is recognising when a question requires Poisson rather than Binomial.

## 1\. What is a Poisson Distribution?

The Poisson Distribution calculates the probability of a particular number of events occurring within a fixed interval of time, distance, area or space.

Examples\:

- Number of customers arriving at a shop in one hour.
- Number of emails received in 30 minutes.
- Number of accidents occurring on a road in one day.
- Number of defects found in a production batch or inspection area.

**Key recognition clue\:** The question gives an average event rate, such as 5 calls per hour, and asks about the number of events in an interval.

## 2\. Poisson formula

$$
\boxed{P(X=x)=\frac{e^{-\lambda}\lambda^x}{x!}}
$$

Understand the symbols\:

| Symbol | Meaning |
|--------|--------|
| $X$ | Number of events |
| $x$ | Exact number of events requested |
| $\lambda$ | Average number of events in the interval |
| $e$ | Mathematical constant, approximately 2.71828 |
| $x!$ | Factorial of the number of events |

**Important\:** $\lambda$ must represent the average for the exact interval mentioned in the question.

## 3\. How to recognise Poisson conditions

Consider Poisson when\:

1. You are counting events in a fixed interval.
2. The average event rate is known.
3. Events occur independently.
4. The average rate remains constant over the interval.

### Binomial versus Poisson

| Binomial | Poisson |
|--------|--------|
| Fixed number of trials | Fixed interval |
| Success or failure | Number of events |
| Uses $n,p,x$ | Uses $\lambda,x$ |
| Example: 10 coin tosses | Example: calls per hour |

Don't choose a distribution just because you see a probability question. Look at the situation being described.

## 4\. Fully worked example

**Question\:** A customer support centre receives an average of 3 calls per hour. Assuming a Poisson model, find the probability of receiving exactly 2 calls in one hour.

**Step 1 — Identify the information.**

- Average calls: $\lambda=3$
- Required calls: $x=2$
- Interval: 1 hour

**Step 2 — Write the formula.**

$$
P(X=x)=\frac{e^{-\lambda}\lambda^x}{x!}
$$

**Step 3 — Substitute.**

$$
P(X=2)=\frac{e^{-3}\times3^2}{2!}
$$

**Step 4 — Calculate factorial and power.**

$$
=\frac{e^{-3}\times9}{2}
$$

$$
=4.5e^{-3}
$$

Using $e^{-3}\approx0.049787$\:

$$
=4.5\times0.049787
$$

$$
\boxed{P(X=2)\approx0.2240}
$$

(Final answer: 0.2240)

Interpretation: There is approximately a 22.40% probability of receiving exactly two calls in that hour.

## 5\. Important exam technique: Changing the interval

Suppose a hospital receives an average of 12 patients per hour.

What is the average number of patients in 15 minutes?

Don't directly use $\lambda=12$\. First convert the interval.

$$
\lambda=12\times\frac{15}{60}=3
$$

So the Poisson average for 15 minutes is 3.

**Rule\:** If the rate is uniform, scale the average according to the interval.

---

## 6\. Your Poisson practice assessment

Try these four questions. Do not look for solutions yet. Show the values of $\lambda$ and $x$ before substituting into the formula.

**Poisson checkpoint** (/4 answered)

### 7\. Written working

Along with your selected answers, show\:

| Question | What to calculate |
|--------|--------|
| Q1 | Identify $\lambda$ and $x$ |
| Q2 | Write the complete Poisson substitution |
| Q3 | Convert the 2-hour average to 30 minutes |
| Q4 | Convert 3 hours to 40 minutes, then identify $\lambda$ and $x$ |

**Next lesson: Hypergeometric Distribution.** We'll learn how to calculate probabilities when selecting objects without replacement, including cards, defective products and samples from a population. This will connect directly to your IIT Madras exam question involving queens and kings.

## Response:
16/11/2026, 18:17:24 · gpt-6

# Daily Statistics Practice - Lesson 7

**Topic: Hypergeometric Distribution**

(Statistics I)

Beginner → exam level

Today we'll learn the Hypergeometric Distribution. This is particularly important for questions involving cards, defective products, balls and random samples selected **without replacement**\.

## 1\. What is a Hypergeometric Distribution?

Suppose a factory has 10 products\:

- 3 defective products
- 7 good products

You randomly select 4 products without replacement.

What is the probability that exactly 2 selected products are defective?

This is a Hypergeometric Distribution problem.

**Key recognition clue\:** You are selecting a sample from a finite population, without replacement, and counting how many selected objects belong to a particular category.

## 2\. Hypergeometric formula

$$
\boxed{
P(X=x)=
\frac{\binom Kx\binom{N-K}{n-x}}
{\binom Nn}
}
$$

Understand each symbol\:

| Symbol | Meaning |
|--------|--------|
| $N$ | Total population |
| $K$ | Total objects of the category we are counting |
| $n$ | Number of objects selected |
| $x$ | Required number of category objects in the sample |
| $N-K$ | Number of objects outside that category |

The numerator counts favourable selections. The denominator counts all possible selections.

## 3\. Fully worked example

**Question\:** A factory has 10 products, of which 3 are defective and 7 are good. Four products are randomly selected without replacement. Find the probability that exactly 2 are defective.

**Step 1 - Identify the information.**

$$
N=10,\quad K=3,\quad n=4,\quad x=2
$$

**Step 2 - Count favourable selections.**

We need\:

- 2 defective products from 3.
- 2 good products from 7.

For the good products\:

$$
\binom72=\frac{7!}{2!5!}=21
$$

Therefore\:

$$
\text{Favourable selections}=3\times21=63
$$

**Step 3 - Count all possible selections.**

Select any 4 products from 10\:

$$
\binom{10}{4}
=\frac{10!}{4!6!}=210
$$

**Step 4 - Calculate probability.**

$$
P(X=2)=\frac{63}{210}
$$

$$
\boxed{P(X=2)=0.30}
$$

(Final answer: 0.30)

There is a 30% probability of selecting exactly two defective products.

## 4\. Binomial vs Hypergeometric - Important exam distinction

| Binomial | Hypergeometric |
|--------|--------|
| Fixed number of trials | Fixed sample size |
| Independent trials | Selection without replacement |
| Constant success probability | Success probability changes after selection |
| Uses $n,p,x$ | Uses $N,K,n,x$ |
| Coin tossed repeatedly | Cards drawn from a deck |

**Remember this shortcut\:**

- With replacement or independent trials → consider Binomial.
- Without replacement from a finite population → consider Hypergeometric.

---

## 5\. Your Hypergeometric practice assessment

Try these four questions independently. Don't look for solutions yet.

**Q1 - Basic application**

A bag contains 5 red balls and 7 blue balls. Three balls are selected without replacement.

Find the probability of selecting exactly 2 red balls.

**Q2 - Card probability**

Two cards are selected randomly from a standard deck of 52 cards without replacement.

Find the probability of getting exactly 1 ace.

**Q3 - Complement method**

A factory has 10 products, of which 3 are defective and 7 are good. Four products are selected without replacement.

Find the probability of selecting at least 1 defective product.

*Hint\:* Calculate the probability of selecting zero defective products first.

**Q4 - Exam-level conditional probability**

A box contains 12 products\:

- 4 defective products.
- 8 good products.

Three products are selected without replacement.

Find\:

$$
P(X=2\mid X\geq1)
$$

where $X$ is the number of defective products selected.

*Hint\:* Count all selections with at least one defective product for the denominator. Count selections with exactly two defective products for the numerator.

## 6\. Submit your working

For each question, use this format\:

| Information | Your working |
|--------|--------|
| Total population $N$ | ? |
| Defective/target objects $K$ | ? |
| Sample size $n$ | ? |
| Required count $x$ | ? |
| Formula | ? |
| Final probability | ? |

---

## 7\. What comes next?

(Next learning stage)

**Mixed Statistics I + Statistics II applications**

Once the Hypergeometric practice is complete, we'll combine the distributions you've learned with joint, marginal and conditional PMFs.

Our first mixed problem will involve a Poisson total count and a Binomial allocation, similar to the exam question you uploaded.

The goal is to recognise the distribution from the wording of a question, select the formula, and solve it confidently-not simply memorise formulas.

## Response:
17/11/2026, 18:26:05 · gpt-6

# Daily Statistics Practice — Lesson 8

**Topic: Joint Probability using Poisson + Binomial Distributions**

(Statistics I + Statistics II)

Intermediate · Exam preparation

Today we're starting mixed Statistics I and Statistics II questions. This lesson directly connects to the first exam question you uploaded.

The objective is to understand how two probability distributions can be combined to calculate one joint probability.

## 1\. Understand the situation

Imagine a system receives an average of 20 events per hour.

Each event independently belongs to one of two categories\:

- Category A: probability 0.4
- Category B: probability 0.6

Let\:

- $N$ \= total number of events.
- $X$ \= number of Category A events.
- $N-X$ \= number of Category B events.

Suppose the question asks\:

**What is the probability that 10 total events occur, of which exactly 2 belong to Category A?**

We need two distributions.

| Information | Distribution |
|--------|--------|
| Total number of events | Poisson |
| Number of Category A events, given the total | Binomial |

## 2\. Recognise the two formulas

**First: Poisson Distribution**

The total event count follows a Poisson distribution with average $\lambda=20$\.

$$
P(N=n)=\frac{e^{-\lambda}\lambda^n}{n!}
$$

**Second: Binomial Distribution**

Once the total is known to be 10, we have 10 independent category assignments, each with probability $p=0.4$\.

$$
P(X=x\mid N=n)
=
{n\choose x}p^x(1-p)^{n-x}
$$

The important recognition clue is that the question first describes a random total count, then divides that total into two categories.

## 3\. Fully worked exam example

Find\:

$$
P(N=10,X=2)
$$

**Step 1 — Identify all values.**

$$
\lambda=20,\quad n=10,\quad x=2
$$

$$
p=0.4,\quad 1-p=0.6
$$

**Step 2 — Apply the joint probability rule.**

We use the conditional probability multiplication rule\:

$$
P(N=10,X=2)
=
P(N=10)\times P(X=2\mid N=10)
$$

**Step 3 — Substitute the Poisson formula.**

$$
P(N=10)=\frac{e^{-20}20^{10}}{10!}
$$

**Step 4 — Substitute the Binomial formula.**

$$
P(X=2\mid N=10)
=
{10\choose2}(0.4)^2(0.6)^8
$$

**Step 5 — Multiply both expressions.**

$$
=
\frac{e^{-20}20^{10}}{10!}
\times
\frac{10!}{2!8!}
(0.4)^2(0.6)^8
$$

Notice that $10!$ appears in both numerator and denominator. We cancel it.

$$
\boxed{
P(N=10,X=2)=
\frac{e^{-20}20^{10}(0.4)^2(0.6)^8}
{2!8!}
}
$$

Numerically\:

$$
\boxed{P(N=10,X=2)\approx0.00070338}
$$

(Exam formula derived)

This is the same mathematical expression shown in your uploaded exam question.

## 4\. Why does the factorial become $2!8!$?

This is an important observation.

We initially have\:

$$
{10\choose2}=\frac{10!}{2!(10-2)!}
$$

Since $10-2=8$\:

$$
{10\choose2}=\frac{10!}{2!8!}
$$

The $10!$ cancels against the denominator of the Poisson expression.

That is why the final denominator becomes $2!8!$\.

**Exam recognition shortcut\:**

When you see\:

$$
e^{-\lambda}\lambda^n
$$

think Poisson.

When you also see\:

$$
p^x(1-p)^{n-x}
$$

think Binomial allocation.

When both appear together, investigate a joint probability question.

---

## 5\. Your mixed-distribution practice

Attempt these questions independently. No answers are revealed yet.

**Mixed distribution checkpoint** (/4 answered)

---

**Show your mathematical working**

Especially for Q3, write the Poisson part, Binomial part and multiplication.

[Textarea placeholder: Q1: \.\.\. Q2: \.\.\. Q3: \.\.\. Q4: \.\.\.] (Current value unavailable.)

[Submit for step-by-step checking]

## 6\. What we will learn next

Our next mixed lesson will focus on **marginalisation of joint distributions**\.

We'll investigate an important question\:

If the total number of events is Poisson and the events are divided into Category A and Category B, what is the probability distribution of Category A alone?

This will help you connect Poisson, Binomial, joint PMF and marginal PMF into one problem-solving method.

## Response:
17/11/2026, 18:26:29

I noticed you haven’t viewed this scheduled task in a while. Would you like me to keep it running?

## Response:
18/11/2026, 18:44:24 · gpt-6

# Daily Statistics Practice — Lesson 9

**Topic: Marginal Distribution from Joint Poisson–Binomial Models**

(Statistics I + Statistics II)

Intermediate · IIT Madras exam preparation

Today we'll connect three concepts you have already studied\:

1. Poisson Distribution
2. Binomial Distribution
3. Marginal Probability Distribution

This is an important step towards solving mixed-distribution questions in your Statistics II examination.

## 1\. Understand the problem

Suppose a system receives an average of 20 events per hour.

Each event belongs to one of two categories\:

- Category A: probability 0.4
- Category B: probability 0.6

Define\:

- $N$ \= total number of events.
- $X$ \= number of Category A events.
- $Y$ \= number of Category B events.

We know\:

$$
N\sim Poisson(20)
$$

And, given the total number of events\:

$$
X\mid N=n\sim Binomial(n,0.4)
$$

Now imagine the question asks\:

**What is the probability distribution of X alone?**

We don't care about the total number of events anymore. We only care about Category A.

This is called finding the **marginal distribution**\.

## 2\. How do we calculate marginal distribution?

Remember the fundamental idea\:

- Joint distribution: probability involving two random variables.
- Conditional distribution: probability of one variable given another.
- Marginal distribution: probability of one variable alone.

For discrete random variables, we obtain a marginal distribution by summing the joint probabilities over all possible values of the other variable.

In our example\:

$$
P(X=x)=\sum_{n=x}^{\infty}P(N=n,X=x)
$$

Because the total number of events must be at least as large as the number of Category A events.

## 3\. An important mathematical result

For this particular Poisson–Binomial model, the marginal distribution has a useful closed form\:

$$
\boxed{X\sim Poisson(\lambda p)}
$$

Similarly\:

$$
\boxed{Y\sim Poisson(\lambda(1-p))}
$$

This is known as the Poisson splitting or thinning property.

Let's understand it with your previous example.

- Total average: $\lambda=20$
- Category A probability: $p=0.4$

Therefore, the average number of Category A events is\:

$$
\lambda_X=20\times0.4=8
$$

**How the total event rate is divided**

**Total events**

# 20

**Category A**

# 8

40% of events

**Category B**

# 12

60% of events

## 4\. Fully worked example

**Question\:** Find the marginal probability that exactly 2 events belong to Category A.

We have already established\:

$$
X\sim Poisson(8)
$$

**Step 1 — Identify the values.**

$$
\lambda_X=8,\quad x=2
$$

**Step 2 — Apply the Poisson formula.**

$$
P(X=x)=\frac{e^{-\lambda_X}\lambda_X^x}{x!}
$$

**Step 3 — Substitute.**

$$
P(X=2)=\frac{e^{-8}\times8^2}{2!}
$$

**Step 4 — Simplify.**

$$
=\frac{64e^{-8}}{2}
$$

$$
=32e^{-8}
$$

$$
\boxed{P(X=2)\approx0.010735}
$$

(Final answer: 0.010735)

Notice something important: We didn't need to know the total number of events to calculate the marginal probability of Category A.

---

## 5\. Joint vs conditional vs marginal — exam recognition

| What the question asks | What you should identify |
|--------|--------|
| $P(N=10,X=2)$ | Joint distribution |
| $P(X=2\mid N=10)$ | Conditional Binomial distribution |
| $P(X=2)$ | Marginal Poisson distribution |

This distinction is particularly important in multiple-choice questions.

## 6\. Your practice assessment

Try these five questions. No answers are revealed yet.

**Marginal distribution checkpoint** (/5 answered)

---

**Show your calculations**

[Textarea placeholder: Q1: λX = \.\.\. Q2: \.\.\. Q3: λY = \.\.\. Q4: \.\.\. Q5: \.\.\.] (Current value unavailable.)

[Submit answers for checking]

## 7\. Your learning progress

## Statistics learning roadmap

1. **Completed foundations**
   
   Factorials, combinations, conditional probability, Binomial, Poisson and Hypergeometric.
   
   (Covered)
2. **Mixed probability models**
   
   Joint Poisson–Binomial and marginal Poisson distributions.
   
   (Current stage)
3. **Independence and joint PMFs**
   
   Check whether two random variables are independent and understand their joint distributions.
4. **Exam-style applications**
   
   Mixed Statistics I + II questions with formula selection, calculations and timed assessments.

**Next lesson: Independence of random variables.** We'll learn how to test whether two random variables are independent using the joint PMF and their marginal distributions. This is another important IIT Madras Statistics II examination concept.

## Response:
19/11/2026, 18:09:39 · gpt-6

# Daily Statistics Practice - Lesson 10

**Topic: Independence of Random Variables**

(Statistics II)

Intermediate → IIT Madras exam level

Today we're learning an important Statistics II concept: **How do we determine whether two random variables are independent?**

You have already studied joint and marginal distributions. Today we'll combine those concepts to test independence.

## 1\. What does independence mean?

Suppose\:

- $X$ \= number of defective products.
- $Y$ \= number of good products.

Two random variables are independent if knowing the value of one variable does not change the probability distribution of the other.

In simple words\:

**Knowing X gives us no additional information about Y.**

For discrete random variables, the mathematical condition is\:

$$
\boxed{P(X=x,Y=y)=P(X=x)\times P(Y=y)}
$$

This condition must hold for **every possible pair** of values in their joint support.

## 2\. Understand the joint probability table

Suppose we have the following joint PMF\:

| X \\ Y | Y = 0 | Y = 1 | Marginal X |
|--------|--------|--------|--------|
| X = 0 | 0.30 | 0.20 | 0.50 |
| X = 1 | 0.30 | 0.20 | 0.50 |
| Marginal Y | 0.60 | 0.40 | **1.00** |

The row totals give the marginal distribution of X.

The column totals give the marginal distribution of Y.

**Visualise the independence test**

**Joint probability**

# 0.30

P(X=0, Y=0)

**Product of marginals**

# 0.30

0.50 × 0.60

**Both values match**

(This pair satisfies independence)

## 3\. Fully worked example

**Question\:** Using the joint PMF table above, determine whether X and Y are independent.

**Step 1 - Calculate marginal probabilities.**

For X\:

$$
P(X=0)=0.30+0.20=0.50
$$

$$
P(X=1)=0.30+0.20=0.50
$$

For Y\:

$$
P(Y=0)=0.30+0.30=0.60
$$

$$
P(Y=1)=0.20+0.20=0.40
$$

**Step 2 - Apply the independence condition.**

Check the first combination\:

$$
P(X=0,Y=0)=0.30
$$

Calculate the product of marginal probabilities\:

$$
P(X=0)P(Y=0)
$$

$$
=0.50\times0.60
$$

$$
=0.30
$$

Both values match.

**Step 3 - Check the remaining combinations.**

| Combination | Joint probability | Product of marginals |
|--------|--------|--------|
| X=0, Y=0 | 0.30 | 0.30 |
| X=0, Y=1 | 0.20 | 0.20 |
| X=1, Y=0 | 0.30 | 0.30 |
| X=1, Y=1 | 0.20 | 0.20 |

All four combinations satisfy the condition.

(Final conclusion: Independent)

Therefore, X and Y are independent random variables.

## 4\. Important exam shortcut

You do not always need to check every combination to prove that two variables are dependent.

If even one combination fails\:

$$
P(X=x,Y=y)\neq P(X=x)P(Y=y)
$$

Then X and Y are dependent.

However, to establish independence, you must verify the condition for all combinations in the joint support.

---

## 5\. Your practice assessment

Try these four questions independently. Focus on calculating marginal probabilities before testing independence.

**Q1 - Basic understanding**

Suppose\:

$$
P(X=1)=0.4
$$

$$
P(Y=1)=0.5
$$

If X and Y are independent, calculate\:

$$
P(X=1,Y=1)
$$

**Q2 - Independence test**

Given\:

$$
P(X=0)=0.6
$$

$$
P(Y=1)=0.25
$$

$$
P(X=0,Y=1)=0.15
$$

Does this particular pair satisfy the independence condition?

Can you conclude that the complete random variables are independent from this information alone? Explain.

**Q3 - Joint PMF application**

Consider this table\:

| X \\ Y | Y=0 | Y=1 |
|--------|--------|--------|
| X=0 | 0.40 | 0.10 |
| X=1 | 0.10 | 0.40 |

Determine whether X and Y are independent.

Show\:

1. Marginal distribution of X.
2. Marginal distribution of Y.
3. One independence calculation.
4. Your final conclusion.

**Q4 - IIT Madras exam-style**

A joint PMF is given below\:

| X \\ Y | Y=0 | Y=1 |
|--------|--------|--------|
| X=0 | 0.20 | 0.30 |
| X=1 | 0.20 | 0.30 |

Answer the following\:

a. Calculate $P(X=0)$\.

b. Calculate $P(Y=1)$\.

c. Calculate $P(X=0)P(Y=1)$\.

d. Determine whether X and Y are independent.

e. Explain the mathematical condition used.

---

## 6\. Submit your working

Use this format when attempting the questions\:

```text
Q1:
P(X=1,Y=1) =

Q2:
Product of marginal probabilities =
Joint probability =
Conclusion =

Q3:
Marginal X =
Marginal Y =
Independence test =
Conclusion =

Q4:
a.
b.
c.
d.
e.
```

I will check your answers step by step, identify calculation mistakes, and explain any incorrect formula selection. No answer key is revealed yet.

## 7\. Your Statistics II learning roadmap

## Progress tracker

**Probability foundations** (Covered)

Factorials · Combinations · Conditional probability · Binomial · Poisson · Hypergeometric

---

**Mixed probability models** (Covered)

Joint Poisson-Binomial · Marginal distributions

---

**Independence of random variables** (Current lesson)

---

**Upcoming lessons**

1. Conditional PMF and conditional distributions.
2. Joint, marginal and conditional PMF mixed problems.
3. Exam-level Statistics I + II practice.

**Today's key takeaway\:** Don't memorise the independence formula alone. Learn to calculate the marginals first, then compare the joint probability against the product of the marginals. That is the actual problem-solving skill your examination tests.

## Response:
20/11/2026, 18:41:18 · gpt-6

# Daily Statistics Practice - Lesson 11

**Topic: Conditional Probability Mass Function (Conditional PMF)**

(Statistics II)

Intermediate → IIT Madras exam preparation

Today we're moving to the next step after joint PMF, marginal PMF and independence.

Our objective is to learn how to calculate the probability distribution of one random variable when the value of another random variable is already known.

## 1\. What is a Conditional PMF?

Suppose we have two random variables\:

- $X$ \= number of defective products.
- $Y$ \= number of good products.

Imagine we know that $X=1$\.

Now we want to calculate the probability that $Y=2$\.

We are no longer considering every possible outcome. We are restricting our calculations to outcomes where $X=1$\.

This is called a **Conditional PMF**\.

In this example\:

- Event A: $Y=2$\.
- Event B: $X=1$\.
- Intersection: $X=1$ and $Y=2$\.

## 2\. The Conditional PMF formula

For discrete random variables\:

$$
\boxed{
p_{Y|X}(y|x)=
\frac{p_{X,Y}(x,y)}{p_X(x)}
}
$$

Understand the notation\:

| Symbol | Meaning |
|--------|--------|
| $p_{Y\|X}(y\|x)$ | Conditional probability of Y given X |
| $p_{X,Y}(x,y)$ | Joint PMF |
| $p_X(x)$ | Marginal PMF of X |
| $x,y$ | Particular values of the random variables |

**Important recognition rule\:**

- $P(Y=y\mid X=x)$\: use the row corresponding to X if X is in the rows.
- $P(X=x\mid Y=y)$\: use the column corresponding to Y if Y is in the columns.

## 3\. Fully worked example

Consider this joint PMF table\:

| X \\ Y | Y = 0 | Y = 1 | Y = 2 |
|--------|--------|--------|--------|
| X = 0 | 0.10 | 0.20 | 0.10 |
| X = 1 | 0.20 | 0.10 | 0.30 |

**Question\:** Find the conditional probability distribution of Y given that $X=1$\.

### Step 1 - Calculate the marginal probability of X=1.

Add the second row\:

$$
P(X=1)=0.20+0.10+0.30
$$

$$
\boxed{P(X=1)=0.60}
$$

### Step 2 - Calculate each conditional probability.

For $Y=0$\:

$$
P(Y=0\mid X=1)=\frac{0.20}{0.60}
$$

$$
=\frac13
$$

For $Y=1$\:

$$
P(Y=1\mid X=1)=\frac{0.10}{0.60}
$$

$$
=\frac16
$$

For $Y=2$\:

$$
P(Y=2\mid X=1)=\frac{0.30}{0.60}
$$

$$
=\frac12
$$

### Step 3 - Construct the conditional PMF table.

| Y | Conditional probability given X=1 |
|--------|--------|
| 0 | $1/3$ |
| 1 | $1/6$ |
| 2 | $1/2$ |
| **Total** | **1** |

(Conditional PMF calculated)

### Step 4 - Verify your answer.

A valid conditional PMF must satisfy\:

$$
\sum_y p_{Y|X}(y|1)=1
$$

Let's verify\:

$$
\frac13+\frac16+\frac12
$$

$$
=\frac26+\frac16+\frac36
$$

$$
=\boxed{1}
$$

This verification is an important exam habit.

## 4\. Three common mistakes to avoid

| Mistake | Correct approach |
|--------|--------|
| Dividing by total probability 1 | Divide by the given condition's marginal probability |
| Using the wrong row or column | Identify which variable is given |
| Forgetting to verify the total | Conditional PMF must sum to 1 |

---

## 5\. Your practice assessment

Use the same joint PMF table from the worked example.

**Reference joint PMF**

| **X \\ Y** | **Y=0** | **Y=1** | **Y=2** |
|--------|--------|--------|--------|
| **X=0** | 0.10 | 0.20 | 0.10 |
| **X=1** | 0.20 | 0.10 | 0.30 |

All entries are joint probabilities.

**Q1 - Basic application**

Calculate\:

$$
P(Y=1\mid X=1)
$$

**Q2 - Conditional distribution**

Find the complete conditional PMF of Y given $X=0$\.

Verify that all conditional probabilities add up to 1.

**Q3 - Reverse conditional probability**

Calculate\:

$$
P(X=1\mid Y=0)
$$

Pay attention: this time Y is given, not X.

**Q4 - Exam-level application**

Find the complete conditional PMF of X given $Y=1$\.

Then answer\:

Are X and Y independent?

Hint: Compare the conditional distribution of X given $Y=1$ with the marginal distribution of X.

---

## 6\. Submit your working

Use this structure\:

```text
Q1:
Given:
Joint probability:
Marginal probability:
Final answer:

Q2:
Marginal P(X=0):
P(Y=0 | X=0):
P(Y=1 | X=0):
P(Y=2 | X=0):
Verification:

Q3:
Joint probability:
Marginal P(Y=0):
Final answer:

Q4:
Conditional PMF:
Independence test:
Conclusion:
```

I will check your calculations and explain mistakes step by step. No answer key is revealed yet.

## 7\. Next lesson - Conditional expectation

Once you've practised conditional PMFs, we'll move to **Conditional Expectation**\:

$$
E[Y\mid X=x]
=
\sum_y y\,p_{Y|X}(y|x)
$$

We'll learn how to calculate the expected value of one random variable when another variable is known.

**Your current Statistics II progression**

Joint and marginal PMF (Covered)

Independence of random variables (Covered)

Conditional PMF (Current lesson)

Conditional expectation (Upcoming)

Mixed exam-level applications (Upcoming)

**Today's key takeaway\:** When a question says "given that X equals a particular value", restrict the joint PMF to that row and divide by its marginal probability. This is the foundation of conditional distributions.

## Response:
20/11/2026, 18:42:03

I've paused this task because updates haven't been viewed in a while. You can resume it in the Scheduled tab or by asking ChatGPT.



---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)