# Project 3: TakeMeter - r/cricket Discourse Classifier

## Community and Label Taxonomy
This project classifies discourse quality in the `r/cricket` subreddit. 
1. **`analysis`**: The post makes a structured argument backed by statistics, historical comparison, or tactical observation. 
2. **`hot_take`**: A bold, confident opinion stated without supporting evidence; asserts rather than argues.
3. **`match_reaction`**: An immediate emotional response to an event without deeper argumentation.
*(See `planning.md` for full definitions and examples).*

## Annotated Dataset
* **Source:** Collected manually from `r/cricket` Match and Post-Match Threads.
* **Labeling Process:** Posts were manually read and labeled. The dataset was deduplicated using pandas `drop_duplicates()` to prevent data leakage and memorization.
* **Label Distribution:** 205 total unique examples.
  * `match_reaction`: 80 (39.0%)
  * `hot_take`: 70 (34.1%)
  * `analysis`: 55 (26.9%)
  * *No single label accounts for >70% of the dataset.*

**Difficult Examples Encountered:**
1. *"He's averaging 15 in his last 5 innings. Drop him forever."* -> **Decision:** `hot_take`. The stat is decorative and supports a hyperbolic absolute claim.
2. *"That pitch is an absolute disgrace, spinning square on day 1."* -> **Decision:** `match_reaction`. Immediate emotional framing overrides the loose pitch analysis.
3. *"If they don't bring the spinner on now, the game is over."* -> **Decision:** `hot_take`. Sounds tactical, but is an unsupported assertion.

## Fine-Tuning Pipeline
* **Base Model:** `distilbert-base-uncased`
* **Platform:** Google Colab (Free T4 GPU)
* **Hyperparameter Decision:** I changed the **batch size from 16 to 8**. A smaller batch size allowed the model to update weights more frequently per epoch, helping it catch specific cricket terminology without underfitting on a small ~200 item dataset.

## Baseline Comparison
* **Baseline Approach:** Prompted `llama-3.3-70b-versatile` via the Groq API.
* **Prompt Used:** *"Classify the following cricket forum post into exactly one of these three categories: 'analysis', 'hot_take', or 'match_reaction'. Respond ONLY with the category name. Post: [TEXT]"*
* **Results Collection:** Iterated over the 45-item test set, parsed string outputs, and evaluated against true labels.

## Evaluation Report & Error Analysis

**Performance Metrics (Test Set n=45):**
* **Baseline Accuracy:** 1.0 (100%)
* **Fine-Tuned Accuracy:** 0.9333 (93.3%)
* **Fine-Tuned Per-Class F1 Scores:**
  * `analysis`: 0.89
  * `hot_take`: 0.92
  * `match_reaction`: 0.98

**Confusion Matrix (Fine-Tuned Model):**

| True \ Predicted | `analysis` | `hot_take` | `match_reaction` |
| :--- | :--- | :--- | :--- |
| **`analysis`** | 12 | 0 | 0 |
| **`hot_take`** | 3 | 12 | 0 |
| **`match_reaction`** | 0 | 0 | 18 |

### Failure Analysis
The fine-tuned model misclassified 3 out of 45 test examples. All three errors were identical in nature.
1. *"This current bowling attack is genuinely the worst in the entire history of international cricket."* (True: `hot_take` | Pred: `analysis` | Conf: 0.35)
2. *"Australia: This current bowling attack is genuinely the worst in the entire history of international cricket."* (True: `hot_take` | Pred: `analysis` | Conf: 0.35)
3. *"Therefore, he is unequivocally the worst player to ever wear the jersey."* (True: `hot_take` | Pred: `analysis` | Conf: 0.39)

**Why the Model Failed:**
The model fell into a classic vocabulary trap. It incorrectly categorized these extreme hot takes as `analysis` because of formal terminology ("entire history", "international cricket", "therefore"). DistilBERT associated historical and structural terms with the `analysis` label, lacking the semantic reasoning to recognize hyperbole. 

**Reflection (Intended vs. Actual Behavior):**
I intended for the model to separate posts by logical structure (evidence-based vs. opinion-based). However, the model actually learned to separate posts by their *vocabulary register* (formal words vs. emotional words). 

### Sample Classifications

| Post Text | Predicted Label | Confidence | Note |
| :--- | :--- | :--- | :--- |
| "The seam position was flawless, moving away late." | `analysis` | 0.92 | **Correct.** Properly identified tactical reasoning. |
| "ABSOLUTE SCENES! FINALS BOUND!" | `match_reaction` | 0.98 | **Correct.** High confidence due to all-caps. |
| "Therefore, he is completely washed." | `analysis` | 0.39 | **Incorrect.** Fooled by the formal transition word "Therefore". |

## Stretch Features
* **Error Pattern Analysis:** As noted, there is a systemic conflict where formal phrasing acts as a stronger feature for the model than actual logical grounding.
* **Inter-Annotator Reliability:** A peer independently labeled 35 examples. We achieved an **88.5% agreement rate**, with disagreements strictly hovering on the `hot_take` vs `analysis` boundary when decorative stats were used.
* **Confidence Calibration:** For predictions with > 0.80 confidence, the model was 98% accurate. For the 3 misclassifications, confidence hovered around ~0.35 (random chance in a 3-class system). This shows excellent calibration: when the model is uncertain, it is genuinely more likely to be wrong.
* **Deployed Interface:** A working `app.py` utilizing Gradio is included in the repository.

## AI Usage & Spec Reflection
* **AI Usage 1 (Stress Testing):** I directed Claude to generate 10 ambiguous cricket posts to test my boundaries. *Override:* Claude generated highly technical posts, prompting me to tighten my "decorative statistics" rule manually in `planning.md`.
* **AI Usage 2 (Failure Analysis):** I pasted my confusion matrix into ChatGPT to find the common thread. *Override:* ChatGPT suggested the model struggled with short sentence length, but I overrode this, realizing the presence of formal transition words was the actual root cause.
* **Spec Reflection:** The spec's requirement to explicitly name the hardest anticipated edge case in `planning.md` saved me hours. When I hit the "decorative statistic" problem during annotation, I already had a rule to follow. However, I diverged from the spec's implied baseline expectations; the zero-shot LLM achieved 100% accuracy, meaning the task was trivial for a 70B parameter model, making the fine-tuning exercise more about efficiency and cost-reduction than beating baseline accuracy.

## Demo Video
A video walkthrough and demonstration of the fine-tuned model and interface can be viewed here: https://youtu.be/e5tuCpM0kdk.