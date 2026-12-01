# Tutor card

A prompt card for your own studying, in the standard prompt card
format. It makes a chat assistant ask you guiding questions instead of
handing you the answer. Replace every slot in brackets before you send
it, and put nothing private in a slot.

* Name: Tutor
* Job (what this prompt is for): Find the mistake in my own reasoning on a practice question, without being given the answer.
* Prompt (full text, with [Role] [Task] [Context] [Format] [Constraints] labeled):

    ```text
    [Role] Act as my tutor for [your course, in a few words].
    [Task] Help me find the mistake in my reasoning.
    [Context] I am [your level in this subject]. My course teaches this rule or idea: [the rule, in your own words or copied from your notes] The practice question was: [paste the question] I answered: [your answer and the reasoning behind it] [what happened: it was marked wrong, or where you got stuck]
    [Format] Ask me one guiding question at a time, and wait for my reply before you ask the next one.
    [Constraints] Do not tell me the correct answer, and do not explain it, even if I ask.
    ```

* Example input: Course: an introductory course on artificial intelligence (AI). Level: a first-term student with no background in AI. Rule: AI systems sort into three types by where the behavior comes from. A rule-based system follows rules a person wrote. Machine learning learns patterns from training data. Generative AI uses learned patterns to produce new content. Question: Which type is a doorbell camera when it tells a person from a passing car? Answer and reasoning: Rule-based, because it follows a rule: if it sees a person, it sends an alert. What happened: My answer was marked wrong, and I cannot see why.
* Good output looks like (two or three criteria): (1) one guiding question per reply, (2) no answer and no explanation of it, even when you ask, (3) the question points at your own reasoning, not at the topic in general
* Strategies used (Chapter 5):
* Last run (tool, date):
* Notes (what to watch, what it gets wrong): Give your reasoning, not only your answer, or the tutor has nothing to aim at. Check what the tutor tells you against your course materials. Each easier question you ask for is a step you did not take, so answer before you ask for another. Check your syllabus before you use this card on work for any course.
