# Paper title:
* The rule-based only challenge: how far can a general-purpose AI go without fuzziness?

# Justification
We need to justify why "rule-based only" when neural-symbolic paradigm may greatly improve a system's flexibility. 
* We want to explore a clear limitation boundary, and justify why the boundary exists. We don't want to attribute the credit to the connectionist part of the system if a purely rule-based system can solve the same problem.
* We suspect that "not explicit completely is completely not explicit". Adding any amount of fuzziness to the whole system may instantly break many valuable properties that only a purely rule-based system can possess.
* Many papers nowadays state that adding rule-based add-ons to a fuzzy system does not improve its performance, instead, a purely fuzzy system works better by the test result. Example includes "Just RL" for LLM training, Claude Code's abandoning RAG but using long-context LLM only. We suspect this is a local-optimum trap that discourages us from trying practical, proactive and explicit strategies, and that the reason for rule-based ideas to not contribute is not because rule-based itself is a bad idea, but because a mixture of fuzziness + rule-based is a bad idea. Therefore, we wish to break out of this local-optimum trap by trying the total opposite in one go.

# Context Hierarchy design
0. Distro version (with most fundamental fact packs, language packs and behavior packs)
1. Account (preferences, plugins)
2. Project (project-specific contexts)
3. Session (like LLM chat session)

most volatile context needs to be most modular (scan the whole context in linear time for each step), and least volatile context (account) needs to be most entrenched (be registered by many relevant concepts)

# What can we do with knowledge base, formal system and knowledge graph?


# What problem should we solve, given a rule-based system's poor ability in sentimental tasks?
Most of the time we would like to retrieve simple conceptual knowledge. For example, git operations, how to retrieve time, generate a random number, how to use a library function like sorting, etc. These tasks are purely information retrieval tasks that can be implemented by a database and an efficient search algorithm.

A more advanced use case is to retrieve an algorithm based on the need.

For the AI implementation strategy, retrieve more than derive; memorize more than reason.

Think of specific examples of the problems to be solved.

predict next word vs. predict next template / step

represent knowledge within the AI itself? we want it to be modular and can be loaded and transferred





# How to describe our intelligence?
Both neural-net based AI and symbolic AI have their disadvantage, and they are in the total opposite sides.

The problem with neural-net based AI is that many of the works can be done using a rigorous algorithm, while AI may make mistakes on these works;
we cannot specify the special need using rigorous approach when interacting with AI; we feel unsecure because of the black box; AI's behavior is not predictable and we cannot align our thought and progress with it.

The problem with symbolic AI is that it cannot handle common-sense knowledge and long-tail knowledge. It can only do inference but many works require following specific steps that are not related to inference.




# How to follow steps?

How to manage a work that requires multiple steps? How do we represent intermediate states? How large should an atomic state be?

For a corrupted action, it is best to use a separate recover system that looks into the code as if it is written by someone else.


# our proposal
Model the AI as a collection of conceptual knowledge and executable knowledge. (It should assist us rather than replace us; it should align with our reasoning and its behavior should be predictable)

The way to tackle the problem of evolving knowledge is to use a static base that rarely change (different version of the base), and make detailed knowledge to be add-ons. The base should be able to import and export knowledge. It is not through normal installing, but needs to serialize the knowledge and add piece by piece. 

For very volatile "knowledge" like chat conversation and project context, 


# We want the AI to be as general-purpose as possible

* We can start with git commands (there is a broad need for information retrieval)


# Can many project tasks be reduced to following hints?

* For paper revision, we can add synonym hints (hover on a word and it will show alternative expressions)

* For calling LLMs using huggingface and vllm, it can give templates instead of helping you write the code directly.

* We want to match what LLMs can do, and we can distill knowledge from LLMs.

# We want to know how to classify the problems 

* To do this, we need to first read papers about the categories and distribution of user questions.

* Then we can do divide and conquer on problems of different types.
