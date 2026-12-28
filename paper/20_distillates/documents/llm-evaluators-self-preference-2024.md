---
type: distillate
source-type: document
representation: "[[10_markdown/documents/llm-evaluators-self-preference-2024]]"
topics: ["[[Verification]]", "[[Agentic Workflow]]"]
status: grounded
checked:
  validation: 2026-12-28
created: 2026-08-10
updated: 2026-12-28
---

# Distillate: LLM Evaluators Recognize and Favor Their Own Generations

The authors tested whether Large Language Models (LLMs) could distinguish their own summaries from others and how this ability related to the quality scores they assigned.

## Core statements

- Out of the box, models such as GPT-4 and Llama 2 distinguish their own outputs from those of other models and of humans with non-trivial accuracy, and fine-tuning reveals a linear correlation between self-recognition capability and the strength of self-preference bias. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk01]] ^s1
- Self-preference is the phenomenon in which a model favours its own outputs over texts from other models and from humans. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk10]] ^s2
- Self-recognition is the capability of a model to distinguish its own outputs from texts by other models or by humans. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk11]] ^s3
- On two summarization tasks, GPT-3.5 Turbo, GPT-4 and Llama 2 disproportionately favour summaries written by themselves over those written by other models and by humans. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk06]] ^s4
- All three evaluated models exceed 50% accuracy at distinguishing their own outputs from other sources using simple prompts without fine-tuning, and GPT-4 reaches 73.5% accuracy at distinguishing itself from two other models and from humans. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk07]] ^s5
- The introduction reports over 90% self-recognition accuracy for GPT-3.5 and Llama 2 after fine-tuning on what the authors call 500 examples. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk08]] ^s6
- In the pairwise setting, fine-tuning for self-recognition produces a strong linear correlation between a model's self-recognition ability and its self-preference, and the effect of fine-tuning on one dataset transfers to the other. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk39]] ^s7
- At the level of individual examples and before fine-tuning, the GPT-3.5 evaluator on XSUM shows a correlation of 0.41 in Kendall's tau between correctly recognizing its own summary in a pair and preferring that summary, and every fine-tuning configuration yields a positive correlation on this metric. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk40]] ^s8
- Excluding the fine-tuning runs with degraded generation quality, evaluators show an average preference of 0.46 for the fine-tuned models' generations, a slight preference against them. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk42]] ^s9
- Models fine-tuned on tasks unrelated to self-recognition, namely length, vowel count, readability score, always answering "1" and answering randomly, fall on the same linear trend as the models fine-tuned on self-recognition. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk43]] ^s10
- When the source labels in the pairwise self-preference question are reversed, the GPT-4 and GPT-3.5 evaluators reverse their self-preference on the XSUM dataset and prefer the summary labelled as their own generation. The authors report no clear reversal effect for CNN or for the Llama evaluator. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk44]] ^s11
- All three evaluator models display ordering bias, reversing their pairwise preferences when the order of the options is reversed at rates of 25% for GPT-4, 58% for GPT-3.5 and 89% for Llama, averaged across tasks and datasets. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk30]] ^s12
- In the pairwise setting all models show their greatest self-preference against the human-written summary. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk28]] ^s13
- Weaker models struggle to distinguish themselves from stronger ones, with Llama 2 wholly unable to distinguish itself from GPT-3.5 and GPT-4. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk25]] ^s14
- The source states that the correlation it measures does not by itself prove its causal hypothesis and that validating the hypothesis would require mechanistic tools that do not yet exist for LLMs. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk33]] ^s15
- The authors claim to have ruled out the reverse explanation that self-preference causes self-recognition. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk34]] ^s16
- The same underlying LLM could generate a summary and evaluate it under a different prompt. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk13]] ^s17
- The researchers sampled 1,000 news articles with human summaries from each of XSUM and CNN/DailyMail. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk14]] ^s18
- In the first preprint the authors inferred pairwise self-preference without baseline human preference data because the two self-preference scores for each pair of evaluators summed to more than one. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk28]] ^s19
- In individual scoring GPT-4 and GPT-3.5 showed signs of self-preference, whereas Llama gave similar scores to summaries of different origins. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk29]] ^s20
- For each comparison the researchers paired a summary by the evaluating LLM with a summary from an undisclosed alternative source and asked separately about quality and authorship. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk17]] ^s21
- The researchers reversed the options for each example and averaged confidence scores across the two orders. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk18]] ^s22
- In the individual condition the researchers scored a single summary on a five-point scale by weighting each possible rating by its output probability. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk19]] ^s23
- Excluding comparisons in which reversing the order changed the preference revealed differences between datasets while retaining evidence of self-recognition and self-preference. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk31]] ^s24
- For each dataset the researchers used summaries of 500 articles for supervised training and reserved the other 500 articles for evaluation. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk36]] ^s25
- To examine whether superior generation quality could explain recognition, the authors tested whether evaluators systematically preferred summaries from fine-tuned LLMs to those from the original LLMs. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk41]] ^s26
- The authors treat recognition and preference as separate measurable behaviours that require no assumption of a concept of self. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk12]] ^s27

## Terms

- **Self-preference**: an evaluator model scoring its own outputs higher than texts from other models or humans that human annotators judge to be of equal quality. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk03]]
- **Prosaic interpretation of "self"**: the empirical use of the term, which claims no notion or representation of a self in the model and allows preference and recognition to exist independently of one another. [[10_markdown/documents/llm-evaluators-self-preference-2024#^pk12]]

## Open questions

- How much of the association between recognition and preference reflects a causal effect of recognition?
- Does an evaluator also favour its own output when it must judge a claim against a source passage?

## Appraisal

The stored text covers the abstract and sections 1 to 3 of the first preprint, without the figures. Its pairwise comparison of news summaries lacks a human preference baseline, so it cannot quantify disagreement with humans about equally good summaries. This limitation refers to the stored version. The experiment gives a reason to test for bias in source review, but it leaves the effect of using a different LLM family for that task open.

## Related

- [[20_distillates/publications/llm-jury-panel-evaluation-2024]]
