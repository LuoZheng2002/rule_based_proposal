# Basic Knowledge and Background Knowledge Representation

We consider if an operation can be made unconditional and context-free. The operation accepts finite number of parameters and gives a result. Under this setup, a fundametal problem is how to add influence from basic knowledge and background knowledge.

One solution is to use relationship between the current operation and the background knowledge. It can be very easy conclusion, for example, with [background knowledge A] in mind, the operation's behavior will change in [some way].

# How to make a Knowledge Graph
What should be a node and what should be a relationship?

"Distance" should be the primary way of creating traversable links between two nodes. This is to restrict the number of expanded nodes, but at the cost of not finding the most relevant nodes on the current task.

The decision from a background knowledge should not be probabilistic. For example, if we want to write a program, the libraries we want to import is based on the task we want to achieve. If the imported libraries turn out to be wrong, there must be a reason for that (probably very complicated?). Then, we can add the condition to the operation of choosing which library to import.

Is it possible to make each operation to explore the neighboring nodes of the current context and then decide what to do?

It might be wasteful because a single operation may be a very small change but takes up a lot of exploration. We may decide how much to explore based on some heuristics.

The exploration should also decide what future nodes to explore, instead of simply following the shortest distance.

Also, what should an operation be?

We can also keep the explored nodes after an operation and update the set to "move towards a direction" by adding in new nodes and excluding the most irrelevant ones at that step.

Then we get a moving fixed size node set. This models the maximum attention of a human brain during one operation.

The operations for mapping the set of a node to an action should also be node elements.

The operations can be in a different space, but are voted by the nodes in the attention. We choose the operation with the best vote as the next operation.

The operation retrieves parameters that it knows as much as possible, leaving unmatched one to the default value, or raises an error if the parameter is required.

There is a challenge regarding our own mental bias about how granular an operation should be, and the balance between caching a known conclusion and deriving it from most primitive evidence. We need to regularize them automatically in the system through hyperparameters and prompts.

We can first do the operations in a coarse level, 

# Input parsing to the node representation

We parse the problem directly to the graph form that is ready to work on. The original text description is discarded, and the parsed problem may lose some information, hopefully not relevant to problem solving. We may paraphrase the parsed problem back to texts later if we want to check comprehension.

(We cannot convert it to something that is not semantically equivalent, for example, creating a plan that is not covered in the original problem statement.)


# Parsed problem format

All helpful information:
1. It is a python program.
2. It needs to implement 4 sequential steps. (Is sequential common in programming?)
3. It can only use built-in libraries. (not as common as using any popular third-party libraries)

Without considering the semantics of the 4 steps, we cannot infer that the 4 steps are sequential. However, by default, we may simply read and implement them in a sequence without considering the relationships between them.

Therefore, the problem is:

"write python program task"
"generates a random number between 1 and 100"
"gets the current date and time"
"writes [both values] to a file called [log.txt] in a format [format]"

"reads the [file] back and prints its contents"

"use built-in libraries only" (maybe a restriction?)

# About flexibility
Something like "built-in libraries" is relatively common and its implication is clear. If we meet variants of it, the implication may also adapt after slight modifications, and we may be able to create a concept that generalizes this with a generalized implication. Then if we see something semantically similar to "built-in libraries", we can try to go upstream to the concept of "restrict libraries" and see if this applies to the current scenario.

# "Use built-in libraries only"
How do we enforce this restriction in problem solving?
It interacts with the "import python library" operation, i.e. there is a relationship between the restriction concept and the operation. Therefore, the operation is able to retrieve this restriction from the attention, and then act accordingly (ensure only built-in libraries are imported).




# Very complex and nuanced scenario

The rule-based AI either still solves them by breaking down the problem, or fails to solve it (which is acceptable)

