---
hide:
  - toc
  - navigation
---

<p class="lazy-chapter">Chapter 5</p>

# The honest language

<p class="lazy-lede">The type checker finds facts that Haskell lets you leave out. System FC puts those facts into the program.</p>

## One way to make a choice

Haskell gives you several ways to choose a result.
You can use `if`, a `case` expression, or more than one equation with different patterns.
AIHC translates these forms into a smaller language called **System FC**.
A choice such as `if flag then False else True` becomes a `case` on `flag`.
The two alternatives give the results for the two constructors of `Bool`.

The translation is called **desugaring**.
The program still means the same thing.
The compiler now has fewer forms to handle when it optimizes the program.

## A type can be an argument

Take `id True`.
Haskell lets you leave out the type that `id` uses.
The type checker finds `Bool`, and System FC gives that type to `id` as an explicit argument.
In the output, `@` introduces a type argument.
The value argument comes after it.

Go the other way and write `\x -> x`.
This function works for any type.
Look for `Λ` in the output.
It introduces a type parameter.
Look for `λ` next.
It introduces a value parameter, with its type.

Type class evidence is explicit too.
For example, the `Num` evidence can take the form of a **dictionary**.
A dictionary supplies the methods for a type, such as addition for `Int`.
System FC passes this evidence as a value.
System FC can also carry a **coercion** as evidence that a cast is valid.

## See the translation

Change the Haskell expression on the left.
The right pane shows the corresponding System FC expression before optimization.

<div class="lazy-play" data-command="fc">
<pre>
\flag -> if flag then False else True
</pre>
</div>

Names in the output can have prefixes.
For example, `tBool` names a type constructor, and `cTrue` names a data constructor.

<div class="lazy-try" markdown>

Try this

- Write `id True`. Find the type argument and the value argument.
- Write `\x -> x`. Find the type parameter and the value parameter.
- Write `if () then True else False`. The type checker reports a problem with the condition.

</div>

[Read about System FC in the AIHC manual](https://docs.aihc.app/developers/pipeline/system-fc/).
