* Read the paper "symbolic literature review".
* Get the idea that there are no perceivable research on rule-based AIs that are not "symbolic" (logical-inference based)
* But we want to do a rule-based AI that is as general-purpose as possible by combining existing algorithms

* Connectionlist's philosophy is that intelligence is "emergent" (will appear after interacting with the environment for a long time)
* Symbolic approach's philosophy is that intelligence is rational and formal, and everything can be solved through deduction and applying rules.

* Our philosophy is that intelligence we want is specific to human beings. There is no intelligence outside the human context. Whether a behavior is intelligent is solely judged by human beings with their intuition. Therefore, the "intelligence" we want from AI is to align its behavior with ours and solve our problem.

* We also believe that for all knowledge and intelligence we care about, "exceptions" dominates "patterns". "patterns" only work locally, and on a higher level, we cannot count on patterns.

* The ice-cream metaphor: if we mask one concept from the same group of knowledge, it is nearly impossible to recover the concept. We may think things in a category are similar, but in fact they are very distinct.

* We also need to think about how to handle "flexibility" in a rule-based system. (There are many ways of expressing the same thing...)

* In summary, the paper does not give extra information than what I know about the current progress in rule-based general-purpose AIs.





* coarse parser
* 


* For the neural symbolic AI, there are also not much that deviates from my initial understanding

* I've read the paper "taxonomy of user needs". It contains categories of questions that users ask.

We can filter out conversations that are not related to problem solving, like social interaction.

* Copy and paste the categories here:

1. Information Seeking
    * Retrieval: direct fact question, concept search, ...
    * Discovery: similarity search, rate items, perspective seeking

2. Information Processing and Synthesis
    * Clarification: explanation request, exemplar request
    * Distillation: summarize request, key information identification, information structuring
    * Analysis: comparative analysis, qualitative data analysis, quantitative data analysis...
3. Procedural Guidance & Execution
    * Guidance: how-to instructions, method recommendation
    * Execution error solution, autonomous task completion, logical reasoning, calculation
4. Content Creation & Transformation
    * Generation: creative content generation
    * Modification: editing, translating, paraphrasing, reformatting
5. Social Interaction (not priority)
    * Sociability
    * Shared Understanding
6. Meta-Conversation (not priority)
    * System Management: stylistic constraint, conversation history query, etc.
    * Conversation Management: background information, user-provided content
    * Communicative Status: uninterpretable, abandoned, self-talk

* Can we divide the functionality of the rule-based AI based on the question form (information seeking or information processing or generation or execution)?

For simple information seeking, we can use a seeking engine.

What about seeking the information and then process it (like sorting the information in alphabetical order)?




* Apart from the "taxonomy of user needs" paper, I cannot find other papers related to this topic.

* However, I found a dataset composed of 1M samples of conversations between users and LLMs: 
https://huggingface.co/datasets/lmsys/lmsys-chat-1m

We may split the dataset into two halves, one half used for peeking for the rule-based AI design, and the other half for testing our AI design's coverage.

# Dataset statistics collection
* We can categorize the dataset samples by the categories in the taxonomy paper, and count the number of samples in each category.

* We need to get even more datasets first.
It turns out that there is no more dataset.

* We may utilize sentence embeddings.

* We may prefill the knowledge from LLM and the rule-based model needs to have a self-adjustable graph structure


* We need to choose 100 distinct random user queries from the dataset to analyze how a rule-based AI is supposed to solve the problem.

(To verify if the current rule-based architecture can theoretically solve the problems.)


* Can we parse some natural language to structured representation without losing any information (aware by the knowledge base) that is helpful for solving a problem?

* We can construct information model of different abstraction level, as inspired by the "wooden floor company" case

The necessary condition of building a rule-based AI is to judge whether a user query is ethical.

There are nuanced cases where we cannot easily decide whether a query is ethical.

Therefore, we have to model the user queries so that they fall into a concrete category. However, this does not 