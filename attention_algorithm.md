# Idea
* A rule-based algorithm should be composed of data and operation.

* For a large project, we can only focus on a few things at a time, per operation. To solve a larger problem, we need to "shift" our attention to other things to see if everything stays consistent, or make progress.

* The attention algorithm should be independent of any specific knowledge or way of solving problems. The atomic operations it provide should cover most problem-solving scenarios. Specific way of solving problems should be programmable with the graph system provided by the attention algorithm.

# Operation
* What might be the types of operations in a rule-based AI?

For a programming language, it has basic operations like +, -, *, etc.

These are likely to be wrapped into more complicated functions.

We can have as many of these functions as we want, but they might not be able to generalize to cover a majority of problems.

They are "built-in" functions and will not be dynamically added to a rule-based AI, unless for performance consideration. The core (distro) should have a collection of built-in functions that can cover most needs.

Mind state, thought process, draft

* What effect does a simple atomic operation have?

* Is it possible to "determine" operations by context (object-centric attention drift)?

object nodes linked to method nodes

* What determines the next operation?
- What we did in previous operations (including parameters passed in? only a part, otherwise the attention will inflate by time)
- What object nodes we visited
- drift direction?

e.g. What's the capital of the largest country in the world?

 -> capital - of - largest - country - world

We parse the sentence as a graph (essentially a line)
We activate the reading start node (or start function / state?)
Then it begins to drift from "What's" to "the"
(for the drifting policy, how do we drift if there are multiple nodes under attention?)
The easiest solution is that we have a "main node" under attention for each operation, and drifts based on the current operation. The current operation is determined by mainly the node, and the surrounding nodes. Some of the nodes may act as a flag to switch among which "functionality" to call.

However, an atomic operation may be too trivial to make a logical step to work.

Therefore, we may need multiple atomic operations to act on the same location before the "main node" drifts to the next location.

If we want complex operations to be programmable ...

Issues to solve:
1. The complex operation should be human-readable.
2. The programmable complex operation should have a chance to alter its behavior. (needs an example to consider)
3. We should have a fall-back mechanism that uses built-in complex operations that can build programmable complex operations by consuming new knowledge from external sources
4. The programmable complex operations should be comprehensible to the AI using built-in complex operations.

A built-in complex operation must correspond to a node.


