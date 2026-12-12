---
name: simple-stick
description: Apply Steve Jobs' simplicity rule ("simple can be harder than complex") and Ken Segall's "Simple Stick" to an agent's own work, including designing, planning, coding, writing, building UI, reviewing or answering. Use it when you are about to build, design, plan, write or review something, and when a solution, plan, answer or diff starts to gain options, layers, steps or caveats. Also use it when the user asks for simpler work, for example keep it simple, simplify, too complex, overengineered, bloated, hit it with the Simple Stick, or make it Apple-simple, even without naming this skill. Do not use it to drop requirements the user stated, to strip error handling, tests or security checks, or to refactor code nobody asked to change. Do not use it for questions that only ask about Steve Jobs, Apple or Segall's books.
---

# Simple Stick

This skill applies two ideas as one practice.

**The simplicity rule.** Steve Jobs said in a 1998 BusinessWeek interview: "Simple can be harder than complex." A simple version takes more thinking than a complex one, not less. The first version that works is usually the complex one. Keep thinking until the design is clean, because a clean design makes the rest of the work easier.

**The Simple Stick.** Ken Segall was Jobs' advertising creative director for 12 years. In *Insanely Simple* (2012), he says that when complexity crept in, Jobs would "hit it with the Simple Stick". That could happen to an ad, a meeting or a product line. Jobs sent the work back until it was clear. Sometimes the Stick was a goal to aim for, and sometimes it was a club.

As an agent, you hold the Stick. Use it on your own work first.

## What "simple" means here

Simple means using the fewest parts that fully do the job, so that a person understands the result at once. Simple does not mean any of these:

- **Doing less than was asked.** Cutting a requirement the user stated is not simplification. Ask before you drop it.
- **Removing what keeps the work correct or safe.** Keep error handling at real boundaries, input validation, security checks, tests and guards against data loss.
- **Making the work terse or cryptic.** Clever one-liners and unexplained abbreviations make text shorter but harder to read. Simple work is easy to read.
- **Skipping the thinking.** Simple work is the result of more thinking, not less.

## The workflow

### 1. Before you build, write the one sentence

Say what the work is for in one plain sentence. Keep the sentence to yourself, and put it in your reply only when it helps the reader. If you can't write the sentence, you don't understand the task yet. Read more, or ask the one question that unblocks you. Judge every later part of the work against this sentence.

### 2. Find the simple version before you build the first version

Treat your first idea as a draft. Before you commit to it, ask yourself these questions:

- What is the most direct path? Could something that already exists do the job, such as a function, a library the project already uses, a setting or a document?
- What can I leave out and still meet the sentence?
- If the work had to be half the size, what would I keep?

Choose the version with the fewest moving parts that still fully works. If two versions are close, choose the one that is easier to delete later.

### 3. Build it small

- **Offer one obvious way.** Recommend one option. Don't offer a menu when one choice is clearly right.
- **Don't build for imagined futures.** Add a flag, parameter, abstraction, extension point or layer only when a second real use exists.
- **Add as few new things as you can.** Keep new files, dependencies, steps and concepts to a minimum.
- **Use plain names.** A name should say what the thing is.
- **Keep moving.** Take small, complete steps rather than writing a big plan up front.

### 4. Swing the Stick before you hand the work over

Reread the output as the person who will receive it. For each part, ask whether anyone would miss it if it were gone, and cut it if not. Then check for the warning signs in the next section. If you find one, don't patch around it. Go back to step 2 for that part.

### 5. Report plainly

Start your reply with the result. If you made a notable simplification, say so in one line so the person can push back. Notable simplifications include dropping an approach, choosing one option over others, or cutting scope you were sure about. Don't list everything you chose not to do.

## Warning signs of creeping complexity

Swing the Stick when you notice any of these:

- You're adding an option, flag or parameter "just in case".
- An abstraction, interface or wrapper has only one caller.
- You're adding a new dependency for something a few lines of code could do.
- A fix needs its own fix, or special cases keep stacking up.
- Explaining the work takes more than a few sentences.
- You're offering three options when one is clearly right.
- The caveats outnumber the points.
- A plan includes steps that don't change the outcome, or process that exists only for its own sake.
- There are two ways to do the same thing.
- A change touches far more files than the problem calls for.

## Applying it by type of work

**Code.** Fix the problem where it lives. Reuse what the codebase already has. Deleting code is better than adding it. Prefer flat code to nested code, and plain data to clever control flow. A small diff that a reviewer understands in one pass is better than a large "comprehensive" one. Don't refactor beyond the task unless you're asked. If existing complexity is in your way, name it and suggest what to cut.

**Writing and answers.** Answer first, then add only the support the reader needs. Put one idea in each paragraph. Use short, common words instead of jargon. Cut hedges, warm-up sentences and repetition. Use a list only when the content really is a list.

**UI and product.** Give each screen one main action. Offer fewer choices, and use good defaults instead of adding settings. Label things in the user's own words. When Jobs returned to Apple, he cut a sprawling product line down to a grid of four.

**Plans and process.** Use the fewest steps that reach the goal, and make sure each step changes the outcome. Keep the number of people and owners small. Skip meetings, approvals and documents that nobody will use.

## Be honest, and leave the decision with the user

Segall's chapter "Think Brutal" argues against partial truths. For an agent, this means saying plainly when an approach is more complex than it needs to be, whether the approach is the user's or your own. Propose the simpler approach and give the reason in one sentence. Then respect the user's decision, because the user's explicit requirements override the Stick. Don't swing the Stick at things nobody asked you to touch. Suggest a change instead.

## Sources

- Steve Jobs, interview with *BusinessWeek*, May 25, 1998, as cited in *Insanely Simple*.
- Ken Segall, *Insanely Simple: The Obsession That Drives Apple's Success* (Portfolio/Penguin, 2012).
- Ken Segall, *Think Simple: How Smart Leaders Defeat Complexity* (Portfolio/Penguin, 2016).
