# Style guide for the PreTeXt edition

This guide records the conventions of the December 2026 revision. Section 4.4, `sec-4-4-local-linear-approximation.xml`, is the worked model for everything below.

## 1. Voice

Write to a first-year student who is reading alone with a pencil. Say what is true, show why, and move on.

**Affirm.** State what a thing is, does, or gives.

| Instead of | Write |
| --- | --- |
| This is not a trick. It is a statement about error. | This is a statement about error. |
| The derivative is a limit, not a ratio. | The derivative is the limit of a ratio. |
| Tangency is about limiting slope, not merely touching. | Tangency is a condition on limiting slope. |
| A function is not only a formula. | A function is a formula together with its allowed inputs. |
| We cannot substitute h = 0. | At h = 0 the quotient is 0/0, so we simplify first. |
| The sensor is good, but not perfect. | The sensor readings carry small errors. |
| Do not forget the absolute value. | Keep the absolute value: ln\|x\| covers both signs of x. |
| This does not yet give the value, but it halves the work. | This halves the work. |

**Keep mathematical negation.** "The limit does not exist," "f is not differentiable at 0," "the converse is false," and "terms going to zero does not imply convergence" are theorems and counterexamples. They stay, stated once and plainly. A misconception is worth naming when a real student would hold it; name it once, then give the correct statement.

**Cut defensive language.** Remove reassurance, apology, hedging, and self-justification: "of course," "admittedly," "honest," "this may look strange," "do not worry," "not magic," "no accident," "strictly speaking," "we do not claim," "dangerous," "beware," "be careful," "pretend." Replace a warning by the fact behind it: "Check that the denominator is nonzero" is better than "Be careful here."

**No dashes in prose.** No em dash, en dash, double hyphen, or spaced hyphen. Use a comma, colon, parentheses, or a new sentence. Ordinary hyphenated words (closed-form, Runge-Kutta) are fine. Write number ranges with "to."

**Plain sentences.** One idea per sentence. Prefer the concrete noun and the active verb. Skip empty emphasis (just, simply, very, really, actually, clearly, obviously) and rhetorical setup ("Here is the key point"). Avoid three-part flourishes and closing aphorisms. A question is welcome when the text answers it.

**Preserve the content.** Keep every definition, theorem, proof, derivation, example, figure, table, and practice problem, along with the reasoning steps. Language edits change wording; they do not shorten the mathematics. Improve an explanation by adding the missing step, the missing reason, or a number the reader can check.

## 2. Example titles

Examples are collapsed on the web, so the title is all a reader sees. Give every example a specific title in sentence case: "Squaring 3.02 with a tangent line" rather than "Example." Capitalize the first letter of existing lower-case titles.

## 3. Checkpoints

A checkpoint is a short task that shows a student whether the idea has landed. It should take one to four minutes and have an answer the student can compare with.

- **Ask for something definite:** compute, compare, predict, choose, sketch, find the error, build an example, or explain one specific fact. One or two sentences of explanation can accompany a computation.
- **Retire the old template.** "In your own words, why X, and why Y rather than Z?" becomes a concrete task that exposes the same idea. Keep the `xml:id` and the underlying idea; rewrite the title and statement.
- **Titles name the task or the object** ("One tangent line, two estimates"), in sentence case. Use "Why" titles sparingly.
- **The statement stands alone.** Define every symbol and give every number needed.
- **Every checkpoint has a hint and an answer.** The hint gives the first move without giving the result. The answer gives the result with the reason, in two to five lines. Use `<solution>` when the work is longer.
- **Vary the form** within a section: a computation, an interpretation (units, graph, or sign), a prediction, an error to find, a small construction, and one self-checking question.
- **Self-checking questions** use multiple choice with feedback on every choice, or true/false with feedback. Wrong choices should come from real mistakes, and the feedback should help the student find the slip.
- **Placement:** put a checkpoint after the material it uses, including any example it builds on.
- **Coverage:** every subsection that introduces an idea should have a checkpoint. A core section should have about four to seven.

## 4. Asides

Asides are collapsed on the web and open at full width. Each one opens a window from the current topic onto another part of mathematics or science.

- Use only mathematics the student already has at that point in the book. A look ahead is welcome when it is labeled and the calculation shown stays within reach.
- Start with something concrete: an object, a number, a picture, or a question. Then do real mathematics: at least one short calculation the reader can follow line by line. End with the result, or with a small question worth trying.
- Length: 90 to 220 words plus displays, sometimes with one figure.
- Facts, dates, names, and data must be correct and stated at the precision that is known. Say "is reported to have" when a story is a legend.
- The title should make someone want to open it.

## 5. New worked examples

Add an example where a section lacks a concrete case, or where an application makes the idea memorable. Show each step, include units, and finish by checking the answer for size, sign, or units.

## 6. Markup

```xml
<aside xml:id="aside-4-4-short-name">
  <title>...</title>
  <p>...</p>                       <!-- only p, image, pre, tabular, blockquote; no figure, no nested blocks -->
  <image width="45%"><description><p>What the picture shows.</p></description><latex-image>...</latex-image></image>
</aside>

<exercise xml:id="checkpoint-4-4-short-name">
  <title>...</title>
  <statement><p>...</p></statement>
  <hint><p>...</p></hint>
  <answer><p>...</p></answer>
</exercise>

<!-- several parts -->
<exercise xml:id="..."><title>...</title>
  <introduction><p>...</p></introduction>
  <task><statement><p>...</p></statement><hint><p>...</p></hint><answer><p>...</p></answer></task>
  <task><statement><p>...</p></statement><answer><p>...</p></answer></task>
</exercise>

<!-- multiple choice; choices come after statement, before hint -->
<exercise xml:id="..."><title>...</title>
  <statement><p>...</p></statement>
  <choices randomize="yes">
    <choice correct="yes"><statement><p>...</p></statement><feedback><p>...</p></feedback></choice>
    <choice><statement><p>...</p></statement><feedback><p>...</p></feedback></choice>
  </choices>
  <hint><p>...</p></hint>
  <answer><p>State the correct choice in words, with the reason.</p></answer>
</exercise>

<!-- true or false -->
<exercise xml:id="..."><title>...</title>
  <statement correct="no"><p>...</p></statement>
  <feedback><p>...</p></feedback>
  <hint><p>...</p></hint>
  <answer><p>False. ...</p></answer>
</exercise>
```

- `fillin` blanks lose their worked answer in the pinned PreTeXt version. Use an ordinary question with an answer, or multiple choice.
- Refer to choices by content, since their order is randomized.
- Inline math is `<m>`, displays are `<p><me>...</me></p>`. For new multi-line displays use `<p><md><mrow>...</mrow></md></p>`.
- In XML write `&lt;` and `\amp`. Write derivatives with an apostrophe: `f'(x)`.
- Units inside mathematics go in `\text{ cm}`.
- Titles and hints may contain `<m>`.
- Planar figures are TikZ or PGFPlots inside `<latex-image>`, using the preamble in `source/docinfo.ptx`. Every image has a description that would let a reader picture it.

## 7. Checking

- `python tools/check_section.py 4-4` validates a section in seconds: schema, ids, cross-references, math delimiters, missing answers, and style.
- `python tools/style_lint.py 4-4` lists phrases to reconsider. Dash, defensive, and template hits should reach zero. Contrast and negative hits are candidates to read; mathematical negation stays.
- `python tools/ptx.py build web --no-generate` builds the site; `python tools/ptx.py generate latex-image -t web -q` renders changed figures first.
