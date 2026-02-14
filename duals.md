


# Continuation
Continuation can be modeled explicitly as stacks, function pointers, or modeled implicitly using a continuation resolver (delay the problem).

We would prefer a representation that is most intuitive and readable, but it may lose flexibility.

Sometimes a rigid stack may lead to an infinite recursion that can only be stopped by a system outside the stack. 
* on higher level of abstraction an implicit representation of continuation is generally better (flexible planning)
* on lower level of abstraction an explicit representation of continuation is generally better (higher speed, easier to debug, less things to consider)

# Knowledge can be represented by a graph or by ?


Can we unify the modeling of all types of tasks?

(No explicit categories)

Eventually we have to break down the problem into the similar collection of steps.

The actions are still "impulse-based", with built-in functions as backbone.

Consider a simple scenario where the user types in plain texts as input.

Then an external signal (AI wrapper) guides the rule-based AI to the user input reading start point.

It reads word by word from left to right (because we have a convention, meanings are order dependent)

Does it have a potential to skim through the texts? Yes. However, it still needs to slip through the omitted part because the input texts are adjacently linked. 

It may go back to mark parts that are enclosed by brackets.

When reading the user input texts, it has got a context of "understanding the user needs" (channel 0). Then after it has digested the user needs and determined its category, it is going to send to upstream about the category and corresponding parameters.

For a query with complex needs and complex parameters, it will construct the user query in a structured format inside, and report the user needs by decoding the structured format back to texts.

How many parameters per instruction?

Can't be too many and can't be too few. If too many, hard to design function inside. If too few, hard to design logic outside.

named relationship

bring attention to ...

What is an action that is knowledge-agnostic (or domain agnostic)?

we do something because of ...

action needs to know about context, or context needs to know about action?

"know about"

The core issue is how to make the system adapt to all kinds of scenarios we think that an AI should handle

