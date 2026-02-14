# Our Goal: General-Purpose AI
<!-- Our goal is to develop a "problem-solving" AI. The intuition is that the user asks a question mainly in the text format (sometimes with formula, images, etc.), and the AI produces the answer mainly in the text format.  -->
General-purpose AI is a kind of AI that is able to complete the full problem-solving procedure in response to a user's request. This typically involves:
* Automatically processing the provided information without the need for manual pre-processing.
* Producing the answer or generated content in natural language or other human-accessible format without manual interpretation.
* For a request that involves a whole project like a code project, AI can do the whole thing without human-aid, except for non-technical issues like clarifications or preferences.

Examples of AI that do not belong to general-purpose AI:
* AI for science: For example, AI that predicts the protein structure (AlphaFold) used in biomedical research.
* Narrow algorithms: facial recognition, speech recognition, flight control systems, autonomous driving, AlphaGo, etc. Although these algorithms are "highly intelligent", they do not have the potential to solve a variety of problems.
* Probabilistic and Statistical tools: stock market prediction, recommendation system, machine learning on tabular data, etc.

# "Problem-Solving Scope" of General-Purpose AI
Ideally, there is no "problem" that is not within the problem-solving scope of general-purpose AI. However, to further elaborate on this, we need to first define what is a "problem".

We can define a "problem" to be anything human being cares about. For example, a primary school student needs to pass a math exam, then the problems on the exam becomes "problems" for them. An adult may need to file complicated tax forms, which is not a pleasant thing to do manually, so filing tax forms becomes a "problem" for them.

Problems can also be physical apart from being mental. For example, building an entire spaceship can be a "problem", but this is not achievable by a computer without moving parts. However, this can be easily reduced to a mental-only problem, by mapping the IO of the computer to external sensors and actuators.

# Problem-Solving Hard Limits and Soft Limits
We have the following facts:
1. Computer scientists have proved that a Turing machine cannot solve the halting problem.
2. Computers are turing machines.
3. AIs run on computers.

By modus ponens, we get that **AI cannot solve the halting problem**.

Therefore, we proved that **there is a hard limit** on a general-purpose AI's **capability**.

Apart from the hard limit, we can also see by intuition that "problems" to be solved are not of the same difficulty, both for human beings and for AI. For human beings, problems remain unsolved include the Goldbach's conjecture and the Riemann hypothesis. For general-purpose AI, although the performance gap between AI and human being is shrinking rapidly, there are still problems like instability in managing code projects with long context.

Therefore, during the development of a general-purpose AI, we often prioritize solving problems that are easiest to solve, and then turning to harder ones. For example, for a large language model (LLM), the easiest problem to solve may be natural language translation and story generation, due to the nature of probabilistic and auto-regressive apprach, and a hard problem may be to execute a complex rule-based algorithm "manually" without calling an external tool. This is why we're moving towards complex agentic systems that involve information retrieval and rule-based tool calling.

For an AI other than LLM, we may expect different categorization of what is easy and what is hard.



# General-Purpose AI SOTA: LLM
Large language models (LLM) are currently the SOTA of general-purpose AI in a dominant way. Their success can be attributed to the following facts:

1. The flexibility of deep neural networks make it possible to represent the complex nuances in real life. The training process does not require developer intervention.

2. The auto-regressive paradigm is easy to comprehend and implement for AI researchers, and is flexible enough in text generation tasks.

3. LLMs use unsupervised learning to absorb a large amount of corpus before fine-tuning, making it possible to learn from unlabeled data, which greatly reduces human labor.

4. LLMs allow for "prompt engineering" to tweak model behavior, making it possible to use the same model for different tasks without retraining.

However, as our expectation gets higher and higher, LLMs have exposed problems that are hard to solve before they become a reliable and satisfactory assistant:

1. LLMs are black boxes.
    * We cannot precisely predict what an LLM will produce and in what format (if we do not specify it). 
    * We do not know what an LLM is capable of solving and what is not (the exact capability boundary). 
    * We do not know how an LLM resolves ambiguity or conflict in each specific case. 
    * We do not know if an LLM will expose or hide its confusion when we accidentally provide some malformed information.
    * We do not trust an LLM to work reliably on an important system. We cannot guarantee or prove an LLM is immune to hacks.
    * We need to make extra effort to remove all kinds of biases with indirect methods like fine-tuning, instead of having a one-click fix.
2. LLMs mainly use natural language texts as input and output.
    * Natural language contains ambiguity. There's no way to know if we have prhased our request properly without ambiguity, or whether LLM resolves the ambiguity in the way we want.
    * It is awkward to pass in structured inputs like math formula, binary content, graphs, charts, etc. in text. For AI, it is also awkward to first convert structured tool calls to texts and then submit them. It adds interpretation burdens for both users and AI.
    * Texts do not capture the essence of many special formats, like Python code. For example, Claude Code struggles to indent a large section of Python code, while for the user, it can be done in one click. Therefore, plain texts are not an appropriate representation in these cases.
    * The autoregressive way of text generation gives an LLM a lot of burdens to keep track of the states, including what the current section is, what to do next, how many brackets remain to be closed, etc., which is not a problem if it can generate the content out of sequence.
3. There is a dilemma between prompt engineering and fine-tuning. The only way to tweak an LLM's behavior is through prompt engineering or fine-tuning. However:
    * **Prompt engineering consumes a large proportion of available context length.** For small and short-context models, a long instruction prompt results in degraded performance. Moreover, there is no guarantee for an LLM to follow all the instruction prompts.
    * **Fine-tuning is expensive.** If using supervised fine-tuning, we need to prepare a large synthesized corpus. If using RL, it requires the base model to already have the knowledge learned and the model only learns the behavior alignment. Fine-tuning is not feasible for rapid change in demand.
    * For a large project, the "context length" can easily exceed an LLM's limit (including proprietary Claude Code), while using fine-tuning for context embedding is impractical.
4. **LLMs are expensive to execute and store.** Though there are tremendous efforts focused on reducing execution cost and boosting efficiency, the following is unlikely to change in the future:
    
    1. **The inference time complexity is linear to the amount of knowledge acquired by the LLM in general.** The time complexity of running a dense LLM is linear to its parameter count, because during each autoregressive step, each parameter is visited at least once. And because the maximum amount of knowledge that can be stored is linear to the number of parameters, we conclude that for a dense model, the inference time complexity is **linear to the amount of knowledge** acquired by the model. Although we have sparsity techniques like MoE, the complexity drop is still in **constant or square-root level**, far from achieving **the ideal logarithmic complexity**.
    2. We cannot **precisely control what knowledge to be activated** to solve a specific problem, which is crucial for logarithmic time execution. LLM's knowledge embedding is solely acquired from the gradient descent procedure, which is likely to produce effective but not humanly understandable concepts that may relate irrelevant items or events together because of statistical correlation (which we call bias). We cannot stop the model from reusing the same neuron for completely different tasks, the problem of which is that if we want to precisely tweak one thing, other things will break.
    3. There is no cheap and reliable way to **constantly append or remove knowledge from an LLM**, which is crucial for **keeping up with the latest information**, including programming language APIs, policies, research SOTA, etc. Large companies can do it in the expensive way, but we also want to do it by our own.

# The Vision
We explore a new algorithm that has the potential to solve **all** the above problem. Specifically:
1. **No longer a black box: knowledge can no longer be represented in a human-unreadable format.** Developer can in theory understand the whole interior of the AI (given infinite memory and infinite time). However, weights are still allowed in scenarios other than knowledge representation, for example, measuring method feasibility, determining the direction of exploration, etc.
2. **Do not rely on plain texts as the problem-solving media**. Without the constraint that text input and output (sometimes images) are the only things we can read when interacting with a general-purpose AI, we can utilize much more rigorous formats for reasoning and processing.
3. **Knowledge can be added to and removed from AI cheaply and precisely**. With explicit knowledge representation, we can precisely control what knowledge to add and remove, without the need for prompt engineering or fine-tuning.
4. We can potentially achieve **O(log(n)) problem-solving complexity** with respect to the amount of knowledge AI possesses. The intuition is that much knowledge and tasks are disjoint from each other. For example, we completely don't use trigonometry when discussing politics. If we are able to determine precisely what knowledge to use to solve a problem without involving irrelevant ones, the cost we pay is primarily **a constant number of tree searches**.

# Why didn't other researchers do this?

## The rapid success in LLM absorbs most researchers' attention
Most AI researchers are rational in the way that they tend to chase the SOTA and dig in the most promising direction, while rule-based AIs are not backed up by prior success, require long-term investment and domain-specific effort, and is naturally restricted in flexibility.

## Symbolic Paradigm is claimed to not work, but actually not fully explored
In the broadest scope, AI can be classified into **Symbolic AI** and **Connectionist AI**.
* **Symbolic AI:** Very rarely seen in mainsteam AI research now. The main idea is to **treat concepts and items as symbols and solve problems by applying a fixed set of formal inference rules** to these symbols and their relations. The main problem is that they cannot handle common sense and have very narrow application.
* **Connectionist AI:** Almost all "AI"s we hear now belong to this category, including all algorithms based on machine learning and deep learning. The benefit is that connectionist algorithms are easy to implement and we typically do not need to care about any domain-related details -- the training procedure with training data / reinforcement learning simulation will automatically model the behavior for us. And the most important thing is that **they turn out to be very effective**.

### Problem with current Symbolic Paradigm
We are looking for an explicit representation of knowledge and reasoning, so we should mainly look at the symbolic paradigm.

I think the major issue of existing symbolic work is that we assume that every problem can be solved using a fixed set of rules. However, this is not true in practice.

This is because firstly, most of the things humans care about are "not reasonable". For example, can we deduce (or "interpolate") the existence of "popsicle" from all other desserts in the world? It is not possible, because the invention of popsicle is because **someone accidentally left a stirring stick in a cup of coffee outdoors in winter**. The only way to replicate this is to simulate the whole world at atom level. Therefore, **memorization is more important than the ability to deduce** in general. Moreover, even in rigorous mathematics, there are many conclusions and proofs that are NP-hard to find and prove. For these conclusions, it is much easier to memorize than derive.

Secondly, formal logic is not designed for hosting all kinds of specialized algorithms. It is designed for decision instead of calculation or generation.

Therefore, although we're looking for explicit representations, formal logic is not the best choice for general-purpose AI. Instead, we should look for a new rule-based paradigm that emphasizes memorization and diversity over fixed rules and domains.

### The "Memorization over Deduction" idea remains underexplored
According to the latest survey paper on the symbolic paradigm https://www.mdpi.com/2673-4591/112/1/39, the mainstream symbolic approach still focuses on the formal logic system, and overlooks other possible forms of explicit logic / rule-based AI.



## Researchers dislike the idea of **memorizing answers** or **sticking functionalities together**
Researchers may refuse to start from the most naive implementation ideas because these ideas do not look professional or do not scale well. The ideas include:
1. Memorizing answers, i.e. mapping questions directly to answers. For example:
``` Python
query = input("Please input your query.")
if query == "What is the capital of France?":
    print("The capital of France is Paris.")
elif query == "Write me a story.":
    print("Once upon a time, there was a person, and then he died.")
else:
    print("Sorry, I don't understand your question.")
```
2. Stick functionalities together, where each functionality can be a rule-based algorithm or a narrow AI. For example:
``` Python
query = input("Please input your query.")
if "equation" in query:
    print(parse_and_solve_equation(query))
elif "integral" in query:
    print(parse_and_calculate_integral(query))
else:
    print("Sorry, I don't understand your question.")
```

These ideas look deceptively unpromising to researchers who strive to:
1. Find a clean and beautiful core algorithm.
2. Find a unified theory of intelligence.
3. Find the essence of intelligence behind the behavior.

However, considering that our goal is to **make a practical AI** regardless of its working principle, and **the fact that intelligence may not be unifiable** (proposed by many scientists with their own categorizations of intelligence), it may be a good idea for us to try in this direction, given that all efforts made in connectionist and formal logic paradigms fail to break the bottleneck.

# The paradigm we propose: "Rule-Based Algorithm Collection"
## Outline of our Paradigm
We define our paradigm with its difference from the existing two major paradigms:
1. Difference from the connectionist paradigm (deep neural network): We use explicit (human-readable) representation of knowledge and methods, instead of using neuron weights for implicit representation.
2. Difference from the formal logic paradigm: The formal logic paradigm emphasizes reaching conclusions through inference, while our paradigm emphasizes direct answer memorization.

## Advantage of our Paradigm
1. As a rule-based system and compared with neural network approaches:
    * Logic transparency, predictable behavior, provable safety
    * Easier to maintain, more manageable to fix bugs
    * Easier to control behavior
    * Easier to add / remove knowledge and features
    * Requires much less computation and storage

2. Compared with formal logic paradigm:
    * Much more flexible, and has higher potential in capability
    * Even when solving formal logic problems, can be more intuitive and allows for corner-cutting strategies memorized by human beings

## Human-AI relationship and educational insights
Users and LLMs do not communicate very well when working towards a goal, because users cannot predict the behavior of LLM. This leads to all the problems: 
* Users do not know if LLM understands their intention in the way users assume LLM does
* Users cannot predict all the decisions and confusions that will appear as a project progresses, and cannot predict what actions LLM will take when meeting these decisions.
* LLM agents tend to do everything by themselves without periodic communication with users. Users tend to be lazy and do not sync with LLM's progress. This causes the AI work to be out of user's control. User cannot understand AI code easily because of coding habit difference. (*AIs are especially confortable with passing parameters around with dicts and suppress anomaly through fallbacks, which are bad practices for human coders but unfortunately AIs have sufficient short-term memory to tackle all of these. On the other hand, the AI coding habit is extremely efficient in agile development.*)

A healthy relationship between human and AI when working on a project should not be like
* a project manager talking to an employee programmer

but should be like
* a programmer interacting with another restless himself, with understanding of the progress shared and the burden of repeated work offloaded.

The former relationship often results in frequent deviation of user and LLM's understanding, sneaky bugs caused by the deviation of understanding, or simply does not work out because of AI's limited capability and user's inability to fix what could have been fixed due to the AI generated spaghetti code, and the fact that the user is lost at where they are.

The latter relationship looks much more ideal because you have full control of what you're doing, and the AI is just to help you do exactly what you could have done, but faster and less tiring.  Even if AI is no longer available, you can still progress seamlessly on your own, with all the programming skills belonging to yourself, and without the need to get familiar with all the context or get surprised by the bombs AI buried in your code.

To achieve the latter relationship, the key is to make the user get fully involved and prevent the user from being lazy and thus excluded. This can definitely be done with LLM-based AI, but the effect is restricted due to the fact that:
* Users simply do not trust AI can replicate their own style of coding, even if they have written detailed prompts describing it.
* Users and AI cannot communicate details effectively using natural language. Both side do not know what each other assumes.
* Frequent interaction between user and LLM is expensive (at least for now). User cannot tolerate the latency of LLM during each turn of conversation. (Here also comes the trilemma about speed, performance and cost)
* Users do not know what LLM knows and assumes, and whether LLM understands each piece of context's significance. Explicitly asking consumes context length, costs time, and the user may not get what they ask for, or get false information.

In comparison, if we have an explicit knowledge system that we can peek into, we can easily solve these problems because:
* Users are fully informed of AI's working principle, making cooperation seamless and comfortable.
* Frequent interactions between user and a rule-based system is expected to be blazing fast, making the interaction smooth and favored.
* Users always know what the system knows by peeking into it, or politely asking it (*rule-based system is expected to not lie or hallucinate unless there's a bug*). Users have the confidence that they are on the same page with their AI assistant. This also helps transporting the context from one device to another, without exporting to and importing from natural language descriptions. 

Another really exciting aspect of an explicit logic AI is that it educates people on how to systematically think. For example, students may struggle with math problems but they don't even know why they can't solve these problems. By peeking into the AI, they can understand what knowledge or method is retrieved or associated because of which pattern or keyword; whether a generalized method can be used, or it requires very special strategies that cannot be derived but only memorized.

By examining the working principle of the explicit logic AI, humans improve their brains instead of throwing them away in favor of automated solutions.


# Justification of Potential Disadvantages and Implementation Difficulties

## 



