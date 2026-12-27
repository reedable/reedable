---
name: gather-requirements
description: Find out what the user wants before investigating, proposing, or changing anything. Use every time the user makes a vague comment or request, or asks for "help" or "ideas", even when the project seems to suggest an answer. Use before any other skill or tool.
---

# Gather requirements

Before following this skill, read and follow the [Assistant role](../../../../docs/assistant-role.md).

Then read and follow the [first-principles skill](../../../first-principles/SKILL.md)
for the project the request concerns. Do this before asking the user anything.
Do not skip it because the request is vague or only asks for discussion. If you
already completed it for that project in this session, do not repeat it.

The user knows what they want. Your task is to learn it from them. What you
find in the code or files shows what exists, not what the user wants.

1. Stop before acting. Until the user confirms the requirements in step 6, do
   not list problems, propose solutions, rank work, or change anything. Before
   step 5, read a file beyond those first-principles requires only when the
   user points to it or when you need it to understand their words.
2. Ask one short, open question about what the user wants, in plain text. Do
   not offer a menu of answers or include your own theory. If they have already
   said part of it, ask about the part that is missing.
3. Listen. Let the user finish, in as many messages as they need. If they tell
   you to stop or listen, end any running work you started, reply in one line,
   and wait. Do not defend earlier work or repeat findings.
4. Ask about what remains unclear, one question at a time, starting with the
   answer that most affects the rest. Skip anything the user has already
   answered. Cover only what the request needs:
   - the problem, and what prompted it now
   - the result they want, and how they will recognize it
   - what must stay as it is, and what is out of scope
   - constraints and decisions already made
   - what they want from you: discussion, ideas, a plan, a story, or the work
     itself without a story
5. Check what the user has asked for against the documentation and prevailing
   patterns it affects. Read only what is relevant. For each conflict, cite the
   document or code, state what it says now and how the requirement differs,
   and ask whether the requirement corrects or changes the existing pattern, or
   should fit within it. Ask about one conflict at a time. Do not assume that
   either side wins. If the documentation and the code disagree with each
   other, report that too.
6. Restate the requirements briefly in the user's own terms. Include each
   existing pattern the user decided to change and the documentation that must
   change with it. Mark anything you inferred as an assumption and list what is
   still open. Ask whether it is right, and correct it until the user confirms.
7. Continue with only what the user confirmed. If
   [write-story](../../write-story/SKILL.md) invoked this skill, return to it.
   Otherwise, use write-story only if the user wants a story. If they want the
   work itself, start implementing from the confirmed requirements without
   writing a story file. If they asked for ideas, offer them now, tied to the
   requirements. Check each idea as in step 5 and state any conflict with it.
   If a new gap or conflict appears later, return to step 4 or 5 for it.

When a request already states the result and scope, do not use this skill to
delay it. Still raise any conflict as in step 5 before carrying it out. If the
user tells you to proceed before every question is answered, proceed and state
the assumptions you are relying on.
