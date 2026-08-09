# TakeMeter Planning Document

## 1. Community Choice
**Community:** `r/cricket` (Reddit)
**Reasoning:** Online sports discourse is highly varied. Match threads contain a perfect mix of statistical deep-dives, emotional outbursts over dropped catches, and highly controversial opinions. This provides a rich, complex text environment where distinguishing between genuine analysis and baseless hype is both challenging and valuable.

## 2. Label Taxonomy
1. **`analysis`**: The post makes a structured argument backed by statistics, historical comparison, or tactical observation. Evidence is specific and verifiable.
   * *Example 1:* "The release point variation was the key here; he dropped it by 5cm compared to his first spell, which is why the ball drifted away from the left-hander rather than turning in."
   * *Example 2:* "If you look at his strike rate in the middle overs over the last two years, it's hovering around 72. That's simply not high enough for modern ODI standards."
2. **`hot_take`**: A bold, confident opinion stated without supporting evidence. The claim might be true, but the post asserts rather than argues.
   * *Example 1:* "Sachin's ODI 200 was just on a flat track against a weak attack, completely overrated."
   * *Example 2:* "This is the worst captaincy I have ever seen in the history of franchise cricket."
3. **`match_reaction`**: An immediate emotional response to a specific event. Little to no argument; the post is expressing a feeling in the moment.
   * *Example 1:* "WHAT A CATCH! UNBELIEVABLE FROM JADEJA!"
   * *Example 2:* "I can't watch this anymore, my heart rate is through the roof."

## 3. Hard Edge Cases
**The Ambiguous Case:** Posts that contain a bold claim but include one isolated statistic.
**Decision Rule:** If the statistic is the core of the reasoning and used contextually, it is `analysis`. If the statistic is merely decorative and used to mask an absolute statement, it will be labeled `hot_take`.

## 4. Data Collection Plan
I will manually collect examples from `r/cricket` Match Threads. I aim to collect roughly 250 examples. I will run a deduplication script to drop verbatim copies. If any label falls below 20% distribution, I will specifically target threads known for that specific type of discourse.

## 5. Evaluation Metrics
I will use **Macro F1 Score** alongside overall accuracy to ensure the model doesn't just over-predict the majority class.

## 6. Definition of Success
The classifier will be considered "good enough" for deployment if it achieves a **Macro F1 Score of > 0.80**.

## AI Tool Plan
* **Label Stress-Testing:** I will provide an LLM with my definitions and ask it to generate 10 ambiguous cricket comments to test if my edge-case decision rules hold up.
* **Failure Analysis:** After fine-tuning, I will feed the model's wrong predictions into an LLM to help identify systemic patterns.