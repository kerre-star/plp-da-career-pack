# Interview Preparation: Junior Data Analyst
Examples come from my own projects: the **PesaPap capstone** (10,000 users, 92,359 clean transactions) and the **PesaPap onboarding experiment** (3,000-user A/B test). Both use synthetic data.

## Technical questions

### 1. What is a LEFT JOIN, and when would you use it?
A LEFT JOIN returns every row from the left table and the matching rows from the right table; where there is no match, the right-hand columns are NULL. I use it when the left table is the population I care about and I must not lose rows.
```sql
-- users who never transacted
SELECT u.user_id
FROM users AS u
LEFT JOIN transactions AS t ON t.user_id = u.user_id
WHERE t.user_id IS NULL;
```
In my capstone I used a LEFT JOIN from users to transactions to build one row per user, so the 2,241 users with no transactions stayed in the activation rate. An INNER JOIN would have dropped them and overstated activation. Gotcha: a filter on the right table in `WHERE` turns a LEFT JOIN into an INNER JOIN, so put such conditions in the `ON` clause.

### 2. How do you handle missing data?
First I find out *why* it is missing and how much is missing, then choose the least damaging option:
- **Drop** rows only when the value is essential and the share is small.
- **Impute** (median for skewed numbers, mode for categories) when the field matters and the pattern is random.
- **Flag** it as its own category when the missingness is informative or when imputing would invent facts.
In the capstone, 3% of users had no county and 5% no age band. I labelled them `Unknown` instead of guessing, kept them in all other analysis, and logged the decision. I did not impute transaction amounts because a wrong amount would distort GMV.

### 3. Mean versus median: when do you use each?
The mean uses every value but is pulled by outliers; the median is the middle value and resists them. For skewed data such as payment amounts I report the median as the "typical" value and the mean for totals. In my capstone the mean ticket was KES 1,222 but the median was KES 784, because a few large payments pull the mean up. Reporting only the mean would overstate what a typical customer spends.

### 4. What does a p-value mean?
It is the probability of seeing a result at least as extreme as the one observed **if the null hypothesis were true**. A small p-value (below the chosen threshold, usually 0.05) means the data are unlikely under "no effect", so we reject the null. It is **not** the probability that the null is true, and it does not measure effect size or importance.
Example: in the onboarding experiment, B converted at 13.8% vs 10.5% for A, with p = 0.005. If the two screens really performed the same, a gap this large would appear by chance about 0.5% of the time. I also reported the 95% CI (+1.0 to +5.7 pp) because it shows how big the effect could be, not only whether it exists.

### 5. How would you investigate a sudden drop in sales?
1. **Confirm it is real:** check for data problems first (a broken pipeline, missing days, duplicate or late-loaded data, a tracking change).
2. **Size and timing:** when did it start, how large is it, and is it seasonal (compare to the same period last year and to the weekly pattern)?
3. **Segment:** break it down by product, region, channel, customer type and price to see whether it is broad or concentrated.
4. **Split the metric:** sales = traffic or customers × conversion × average order value. Which part fell?
5. **List causes and test them:** internal (price change, stock-outs, promotion ended, outage, release, staffing) and external (competitor, holiday, economy). Compare each against the timing and segment pattern.
6. **Report:** state the most likely cause, the evidence, the size of the impact and a recommended action, with the uncertainty.
This is the same habit as a quality control investigation: confirm the measurement first, locate where it changed, then find the cause.

## Behavioural questions (STAR)

### Story 1: Acting on an out-of-spec result (Teamwork and ownership)
- **Situation:** At West Kenya Sugar (Naitiri Unit) I was the lab sampler, taking in-process samples at several points on the line and testing pH, Brix and purity while production was running.
- **Task:** Results had to reach production fast enough for them to adjust, because a late result meant a batch could run off-spec for hours.
- **Action:** I logged results straight into LIMS instead of waiting for end-of-shift reports, and when a reading was outside specification I escalated it to the shift supervisor immediately instead of waiting for the next round of testing.
- **Result:** Production could correct in real time, and the supervisor got a clear, traceable record of what was found and when. *(Add one number you remember, e.g. how many samples per shift or how often readings were flagged.)*
- **Link to analytics:** the same instinct (validate early, escalate with evidence, keep a traceable record) is what I applied to data quality in my capstone.

### Story 2: Finding a problem in the data under time pressure (Problem-solving and communication)
- **Situation:** In my Week 5 analysis of the PesaPap fintech data, the growth team needed a KPI scorecard and an experiment recommendation by the deadline.
- **Task:** Deliver trustworthy numbers on time.
- **Action:** While validating the data I found that 31% of the 12,000 transactions (about KES 5M) were dated before the user signed up, which is impossible. I could not tell which date was wrong, so I excluded them from all KPIs through one documented SQL view, kept the raw data untouched, and wrote the justification and the impact (GMV about 31% lower than a naive sum) in the report, flagging that engineering should confirm the cause.
- **Result:** The scorecard and the A/B test (+3.3 pp conversion lift, p = 0.005) were based on valid data, and the reader could see exactly what was excluded and why. I now run the six-dimension quality audit at the start of every project, as I did in my capstone.
