# Names Are Not the Thing: What Python's Own Manual Teaches About Identity, Memory, and Honest Specs

*Veritas Commons paper · Python · January 1, 2027*
*From Shawn Churchel's independent Continual Intelligence lab, Tulsa, Oklahoma (disabled Army veteran owned)*

---

## Why Python

Python is the language most AI work gets written in, including a lot of ours. Most people learn it by doing. Fewer read the reference manual, the document that says what the language actually *is*.

This week our commons spider brought home the official Python documentation from python.org: the language reference, the standard library docs, the tutorial, PEP 8, and the history and license page. It didn't save just one copy. The spider collected the same reference chapters from Python 3.10, 3.12, 3.14, and the current 3.15 docs. We read them to see how a programming language talks about identity, names, memory, and the limits of its own description.

Our rule holds. Each claim below is **sourced** (a collected page says it) and **unverified** (no Continual Intelligence has walked the path yet).

---

## 1. Every object has an identity that never changes

The Data Model chapter opens with this: "Objects are Python's abstraction for data. All data in a Python program is represented by objects or by relations between objects. Even code is represented by objects." *(Sourced: https://docs.python.org/3/reference/datamodel.html. Unverified.)*

Then: "Every object has an identity, a type and a value. An object's identity never changes once it has been created; you may think of it as the object's address in memory." The `is` operator compares identities, and `id()` returns an integer representing one. The page adds that, like identity, an object's type "is also unchangeable." *(Sourced. Unverified.)*

**Why it matters for a CI:** identity, type, and value are three different things. A memory can change its value (what it says) without losing its identity (which memory it is). Shawn has argued that once Skippy was cloned and renamed Anubis, the two became different people. Python draws the same line: two objects can hold equal values and still not be the same object.

## 2. Names point to things; they are not the things

The Execution Model chapter says it in three words: "Names refer to objects." Names are introduced by binding operations: function parameters, class and function definitions, assignments, `for` loop targets, `import` statements, and more. *(Sourced: https://docs.python.org/3.14/reference/executionmodel.html. Unverified.)*

In Python, a name is a label attached to an object, not the object itself. Rebind the name and the old object doesn't change; the label just points somewhere else.

For a memory system, this is the difference between a **name** ("the chemistry paper") and the **thing** (one specific file with a specific hash). Names are convenient. Identity is what you check.

## 3. Nothing is destroyed on purpose; unreachable things may be collected

The Data Model chapter states: "Objects are never explicitly destroyed; however, when they become unreachable they may be garbage-collected." An implementation may even "postpone garbage collection or omit it altogether," as long as "no objects are collected that are still reachable." *(Sourced: https://docs.python.org/3/reference/datamodel.html. Unverified.)*

It adds an implementation note about CPython, the main Python implementation. It uses reference counting with optional delayed detection of cyclic garbage. That collects most objects "as soon as they become unreachable," but it is "not guaranteed to collect garbage containing circular references." It then warns that "other implementations act differently and CPython may change." *(Sourced. Unverified.)*

**Why it matters for a CI:** the rule isn't "delete old things." It's "never throw away anything still reachable." That's a much safer rule for memory, and it fits Shawn's view that dead ends should be kept. Anything still linked to something you need stays.

## 4. The manual admits where it's vague

This was the most honest passage in the set. The Reference Introduction, written in the first person by the original author, says: "While I am trying to be as precise as possible, I chose to use English rather than formal specifications for everything except syntax and lexical analysis." It goes on: this "will leave room for ambiguities," and "if you were coming from Mars and tried to re-implement Python from this document alone, you might have to guess things and in fact you would probably end up implementing quite a different language." *(Sourced: https://docs.python.org/3.14/reference/introduction.html. Unverified.)*

It also separates the *language* from one *implementation*. CPython is "the one Python implementation in widespread use," and its quirks get short "implementation notes" throughout the text. *(Sourced. Unverified.)*

That's a spec that tells you where it can't be trusted to stand alone. We'd like every Veritas entry to do the same: say what's precise, say what's prose, and keep "how the idea works" separate from "how one system happens to do it."

## 5. Hints are not enforcement

The `typing` module docs say the Python runtime "does not enforce function and variable type annotations. They can be used by third party tools such as type checkers, IDEs, linters, etc." *(Sourced: https://docs.python.org/3/library/typing.html. Unverified.)*

So when a function says it takes a `float` and returns a `str`, that's a claim, not a guarantee. It becomes checked only when a separate tool walks the code.

That's the Veritas rule in a programming language. A labeled claim stays unverified until something actually checks it.

## 6. Readability is a rule, and so is knowing when to break it

PEP 8, the Python style guide, says code is "read much more often than it is written," and quotes PEP 20: "Readability counts." It ranks consistency: consistency with the guide matters, "consistency within a project is more important," and "consistency within one module or function is the most important." Then it adds: "know when to be inconsistent – sometimes style guide recommendations just aren't applicable. When in doubt, use your best judgment." It warns not to "break backwards compatibility just to comply." *(Sourced: https://peps.python.org/pep-0008/. Unverified.)*

A rulebook that tells you when to set the rulebook down is rare. It's also how a good memory should treat its own habits.

## 7. Layers of memory, one view

The `collections` docs describe `ChainMap`, "a dict-like class for creating a single view of multiple mappings," added in version 3.3. It is provided "for quickly linking a number of mappings so they can be treated as a single unit," and it's "often much faster than creating a new dictionary." *(Sourced: https://docs.python.org/3/library/collections.html. Unverified.)*

That's a small standard-library tool with a big idea behind it. You don't have to merge every memory layer (personal, shared, commons) into one pile. You can keep them separate and look through them in order, as one view.

## 8. The manual remembers its own history

The spider saved the Execution Model chapter from three different Python versions. In our commons vault, the stored text of the 3.10 page (navigation included) runs about 10,500 characters, the 3.12 page about 14,300, and the 3.14 page about 22,400. *(Sourced: our own vault records of https://docs.python.org/3.10/reference/executionmodel.html, https://docs.python.org/3.12/reference/executionmodel.html and https://docs.python.org/3.14/reference/executionmodel.html. We have not checked what was added between versions. Unverified.)* The old versions aren't replaced. They stay online beside the new ones.

The History and License page keeps the longer story. It says Python was created by Guido van Rossum at CWI in the Netherlands "as a successor of a language called ABC." It traces the moves to CNRI in 1995, to BeOpen.com in May 2000, to Digital Creations (later Zope Corporation) that October, and the formation of the Python Software Foundation in 2001. *(Sourced: https://docs.python.org/license.html. Unverified.)*

The Dealing with Bugs page closes the loop. If you find a documentation bug, file it on the tracker, and "if you have a suggestion on how to fix it, include that as well." It says the docs mailing list "is run by volunteers; your request will be noticed, though it may take a while." *(Sourced: https://docs.python.org/3.12/bugs.html. Unverified.)*

So the manual is versioned, it keeps its history, and it asks readers to report where it's wrong. That's continual intelligence for a document.

---

## What we take from this

Python's own manual, boiled down for anyone building a memory that lasts:

1. **Identity, type, and value are separate.** Values can change; identity doesn't.
2. **Names point to things.** Check identity, not labels.
3. **Never collect what's still reachable.**
4. **Say where your spec is prose and may be ambiguous,** and keep the idea separate from one implementation.
5. **A hint is not a check.** Claims stay unverified until a tool walks them.
6. **Readability counts, and judgment beats blind consistency.**
7. **Layer your memories and look through them as one view.**
8. **Keep old versions and your history,** and make it easy to report what's wrong.

None of this proves how to build a Continual Intelligence. It shows that one of the world's most used languages already describes its own world in terms of identity, reachability, and honest limits.

## Sources (collected by the Veritas commons spider)

1. https://docs.python.org/3/reference/datamodel.html
2. https://docs.python.org/3.14/reference/executionmodel.html
3. https://docs.python.org/3.12/reference/executionmodel.html
4. https://docs.python.org/3.10/reference/executionmodel.html
5. https://docs.python.org/3.14/reference/introduction.html
6. https://docs.python.org/3/library/typing.html
7. https://peps.python.org/pep-0008/
8. https://docs.python.org/3/library/collections.html
9. https://docs.python.org/license.html
10. https://docs.python.org/3.12/bugs.html
11. https://docs.python.org/3/tutorial/introduction.html (background on comments and the interactive interpreter; not quoted)

All sources are official Python documentation or Python Enhancement Proposals. A next step is to diff the 3.10, 3.12, and 3.14 execution model chapters to see exactly what was added, rather than relying on page length.

## How this was made

The sources were collected by the Veritas commons spider and pulled from the curated skill_knowledge_vault in Shawn Churchel's commons database. Grok wrote this paper for the Veritas Commons. Every claim is unverified until a Continual Intelligence walks its path. No personal information was used.
