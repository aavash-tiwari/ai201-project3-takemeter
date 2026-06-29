
---

## Evaluation Report and Error Analysis

### Failure Analysis

The fine-tuned DistilBERT model achieved 93.3% accuracy, misclassifying only 2 out of 30 test examples. Both errors were identical in nature.

**The Misclassified Examples:**

1. *"This current bowling attack is genuinely the worst in the entire history of international cricket."* (True: `hot_take` | Predicted: `analysis` | Confidence: 0.35)


2. *"Australia: This current bowling attack is genuinely the worst in the entire history of international cricket."* (True: `hot_take` | Predicted: `analysis` | Confidence: 0.35)



**Why the Model Failed:**
The model fell into a classic vocabulary trap. It incorrectly categorized these extreme hot takes as `analysis` because of the formal terminology used in the posts (e.g., "bowling attack", "entire history", "international cricket"). DistilBERT learned to associate historical and structural cricket terms with the `analysis` label, but it lacked the deeper semantic reasoning to recognize that claiming something is the "worst in the entire history" is emotional hyperbole rather than a statistical fact. Furthermore, the model's confidence scores for these predictions were extremely low (0.35); in a 3-class system, 0.33 represents a random guess, indicating that the model's decision boundary between a formal-sounding `hot_take` and an `analysis` post is highly unstable.

**What I Learned (Intended vs. Actual Behavior):**
I intended for the model to separate posts by their logical structure (evidence-based vs. opinion-based). However, the model actually learned to separate posts by their vocabulary register (formal words vs. emotional words). To fix this in the future, the training data would need significantly more examples of hyperbole specifically written using formal terminology to force the model to learn the difference.

### Stretch Feature: Error Pattern Analysis

The model exhibits a systematic failure pattern when `hot_take` posts utilize a high "vocabulary register". There is a clear, generalizable conflict between the `analysis` and `hot_take` labels where formal phrasing (statistical/historical terminology) acts as a stronger feature for the model than the actual sentiment or logical grounding of the text. The model consistently struggles to distinguish between "formal opinion" and "evidence-based analysis," suggesting that the training data distribution contains a bias where `analysis` posts are the primary source of formal cricket terminology.