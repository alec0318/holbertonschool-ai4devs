# Reflection on AI-Assisted Debugging

## Introduction
In this project I wrote four small buggy programs in Python, JavaScript and Rust, each with a different kind of bug: an off-by-one error, a logic error, a syntax error and a runtime exception. I asked an AI assistant (Codex) to diagnose each one, recorded its answers, and then tested every fix myself. The goal was to find out how far an AI can be trusted in a real debugging workflow and where a developer still has to step in.

## AI Strengths
Codex diagnosed all four bugs correctly on the first attempt, each with one clear fix. The easiest were the syntax error in `bug3.rs`, where the compiler already names the missing semicolon, and the off-by-one in `bug1.py`, where it correctly noted that `range` excludes its stop value. The slightly harder ones were `bug4.py`, which requires knowing that `csv.DictReader` returns strings, and `bug2.js`, which runs without errors and only shows its problem in the output. Each explanation named the line and the root cause, not just new code.

## AI Weaknesses
The AI's weaknesses were less about its fixes and more about its claims. Each response claimed the fix was verified, but I could not see how, so I treated that as unproven. A clearer example came while preparing the snippets. The Rust file was described as containing a syntax error, yet it compiled and printed the right answer. No one had actually compiled it, and the description was confident and wrong. A real syntax error had to be added afterward. The lesson is that an AI can describe a bug that does not exist, or fix one in a way that sounds right, unless someone runs the code.

## Human Role
Here the AI was handed the file and the symptom, so finding the bug was the easy part. My contribution was deciding what to test and treating "it works" as something to prove. I ran each fix against the expected output and added edge cases: `sum_up_to(0)`, a cart subtotal of exactly 100 versus 99, uppercase letters and strings with no vowels, and a second CSV file. I also had to read the checker's messages and work out that files were untracked or in the wrong folder, context the AI could not see. In real debugging, human intuition matters even more earlier on: forming a theory about where the behavior goes wrong and pointing the AI at the right area before asking for a fix.

## Conclusion
AI is very good at diagnosis once a problem is isolated, and it explains its reasoning well enough to learn from. It is weaker at knowing the wider context and constraints around the code, and it can sound certain when it has not checked anything. I would use it as a fast, knowledgeable second opinion, and treat every suggestion as a hypothesis to test. Small reproducible snippets with clear expected outputs make that process much more reliable.
