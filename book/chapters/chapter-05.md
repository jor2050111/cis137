# Chapter 5: Strategies That Make Prompts Work

A two-person landscaping crew in Mesa asks a chat assistant for a fall post and gets a list of services the crew may not offer. A veterinary clinic asks one to answer a client's text and gets a confident yes that nobody at the clinic approved. Neither prompt had a typo. Each one left the model to guess, and a model that guesses writes the likely thing, not the true one.

Chapter 4 named the five parts of a prompt: Role, Task, Context, Format, and Constraints. This chapter gives you nine named strategies that fill those parts with more care. It also gives you two checklists that tell you whether a strategy worked. You will see most strategies in a captured run, often as a before-and-after pair. Then you will score the results with a checklist instead of a hunch. That is how you evaluate artificial intelligence (AI) output on a deadline, and it is how you prove that a change helped.

Copperwind IT Services needs both skills now. Mei Lin has three weak marketing prompts that keep producing copy she cannot publish, and the Deskside team's prompt library needs its next version. Skills Lab 5A hands you both jobs. You will leave with the Prompt Strategy Checklist, the Output Checklist, a Prompt Repair sheet, and library v2.

## Module Overview 🧭

* **Estimated time:** 4-5 hours
* **Prerequisites:** Chapters 1 through 4
* **Deliverables:** Skills Lab 5A deliverable, Quick Checks

## Learning Objectives 🎯

By the end of this chapter, you will be able to:

* **5.1 (Apply):** Apply named strategies from the Prompt Strategy Checklist to raise the quality of a prompt's output, and record them in the prompt card's Strategies used field (Sections 5.1-5.3)
* **5.2 (Analyze):** Examine a weak prompt with the Prompt Strategy Checklist to find the missing strategy behind its worst failure, and repair it one change at a time (Section 5.4)
* **5.3 (Evaluate):** Judge an output against the Output Checklist, and justify which strategy caused the difference between two runs (Sections 5.1 and 5.4)

### This chapter aligns with the following Course Learning Outcomes

* **CLO 3 (Apply):** Demonstrate effective prompting strategies to improve AI outputs.
* **CLO 1 (Evaluate):** Evaluate AI-generated responses for accuracy.

---

## 5.1 Specificity, Context, and Examples

A **strategy** is a named move you add to a prompt to raise the quality of what comes back. Each one has a test you can run on the prompt before you send it. Tips like "be clear" are not strategies, because you cannot check a prompt against them. "Does the prompt supply every fact the output needs?" is a test you can check.

This chapter uses nine strategies, and together they make the **Prompt Strategy Checklist**. Each strategy strengthens one of the five parts of a prompt from Chapter 4. The packet file `prompt-strategy-checklist.md` holds the same table with a blank column for your own examples.

| # | Strategy | The test you run on your prompt | The part it strengthens |
| --- | --- | --- | --- |
| 1 | Specificity and context | Does it supply every fact, name, and number the output needs? | Context |
| 2 | Examples (few-shot) | If the output must match a house style, does it show one to three samples? | Format |
| 3 | Output structure | Does it name the shape the next step needs: table, list, template, or length? | Format |
| 4 | Step-by-step reasoning request | If the job applies rules, does it ask for each check on its own line before the answer? | Task |
| 5 | Decomposition | If the job has stages, does each stage get its own prompt and its own check? | Task |
| 6 | Persona and audience framing | Does it say whose voice to use and who will read the result? | Role, Context |
| 7 | Grounding (supply the source, answer only from it) | Does it hand over the source, limit the answer to it, and say what to do when the source is silent? | Context, Constraints |
| 8 | Clarifying questions first | If you are unsure what you need, does it ask the model to ask before it writes? | Task |
| 9 | Negative constraints and guardrails | Does it forbid the additions you cannot accept, such as prices, promises, or advice? | Constraints |

You will not use all nine on every prompt. A two-line reminder text needs none of the reasoning strategies. The checklist is a diagnosis tool. You run down it, mark what the prompt uses and what it lacks, and add only what the job needs.

### Specificity and Context

The first strategy carries the most weight: the more the model knows, the less it invents. Chapter 2 explained why. A model fills every gap with likely text, and likely is not the same as true. Here is the landscaping crew's first prompt:

```text
Write a social media post for our landscaping company about our fall services.
```

Sample response (captured from a chat assistant, October 2026). Your output may differ:

```text
🍂 **Fall is the perfect time to give your lawn some love!** 🍂

As temperatures cool, your landscape is getting ready for winter, and what you do now shapes how it looks come spring. Our team is here to help with:

🍁 **Leaf Removal & Cleanup**: Keep your lawn healthy and clear of suffocating debris
🌱 **Aeration & Overseeding**: Build a thicker, greener lawn for next year
🌳 **Pruning & Trimming**: Shape trees and shrubs before the cold sets in
🌷 **Bulb & Perennial Planting**: Get a head start on spring color
🪵 **Mulching**: Protect roots and insulate soil from winter temperatures
🌿 **Fall Fertilization**: Feed your lawn so it comes back strong

Don't wait until the first frost! Our fall schedule fills up fast.

📞 **Call or message us today for a free estimate!**
[Insert phone number / website]
[...]
```

The tool left a placeholder for the phone number, which helps. It still wrote a list of six services from the typical fall menu, plus a free estimate. The crew never said it offers any of them. Every item is a claim a homeowner would believe. The cut lines held eight hashtags and a closing offer to adapt the post for named social apps or to add a promo such as "10% off when you book by Nov 1." The emojis and that offer are the tool's own habits, so read past them to what the post claims. Now the same job with one change: the crew's facts, added and nothing else.

```text
Write a social media post for our landscaping company about our fall services. Facts: (1) fall overseeding with winter rye for Bermuda lawns, booking now for October 15 through November 15, (2) irrigation timer resets for cooler weather, (3) we are a two-person crew, so book early, (4) call or text 480-555-0186 to book.
```

Sample response (captured from a chat assistant, October 2026). Your output may differ:

```text
🍂 Fall is the perfect time to get your lawn ready! 🍂

Is your Bermuda lawn heading into its winter nap? Keep it green all season with fall overseeding using winter rye. We're booking now for **October 15 through November 15**.

We're also offering **irrigation timer resets** to match the cooler weather, so you're not overwatering and wasting money as temperatures drop.
[...]
```

The invented services and the free estimate are gone. Every service and date now traces to the facts, so strategy 1 did that work. The cut lines held the crew-size line, the phone number, hashtags, and a note that the October 15 date had already passed. The facts did not settle anything else. The post runs about 80 words with emojis, and it adds a claim nobody supplied ("so you're not overwatering and wasting money"). Facts fix what a post says, not its size, its voice, or what else it adds. Here is what a fully specified prompt looks like. It changes four things at once: a reader and a voice (strategy 6), a size (strategy 3), the facts (strategy 1), and a guardrail (strategy 9). Because it changes four things, it cannot show which one did the work, and Section 5.4 shows how to find out. Send the prompt without the [Step] lines. They show the decision behind each part.

```text
[Step 1: say who is asking and who will read it]
I run a small landscaping company in Mesa, Arizona. The post is for our neighborhood social media page, which is read mostly by homeowners who already know us.
[Step 2: name the job and its size]
Write a social media post of 60 to 80 words announcing our fall services.
[Step 3: hand over every fact the model would otherwise invent]
Facts: (1) fall overseeding with winter rye for Bermuda lawns, booking now for October 15 through November 15, (2) irrigation timer resets for cooler weather, (3) we are a two-person crew, so book early, (4) call or text 480-555-0186 to book.
[Step 4: forbid what you did not supply]
Do not add prices, discounts, or services that are not listed.
```

Sample response (captured from a chat assistant, October 2026). Your output may differ:

```text
Fall is the perfect time to get your lawn and irrigation ready, Mesa neighbors! We're now booking winter rye overseeding for Bermuda lawns, with openings October 15 through November 15. We'll also reset your irrigation timer for cooler weather so your yard gets just the water it needs. We're a two-person crew, so book early to get a spot. Call or text 480-555-0186 to schedule.
```

Every fact traces to the prompt, and a word counter gives 65 words, inside the range. It adds no prices, discounts, or services. It still adds one small claim, "so your yard gets just the water it needs," the same kind of water-saving line the facts-only run wrote. Step 4 pairs strategy 9 with strategy 1 on purpose: supply the facts, then forbid the rest. A guardrail stops only what it names, and this one named prices, discounts, and services, not benefits.

### Examples (Few-Shot)

Some jobs need a house style that is hard to describe and easy to show. A public library branch sends one-line text reminders for its events. Here is the request with no samples:

```text
Our public library branch sends short text-message reminders about events. Write the reminder for this event: a seed library swap, Thursday at 6 p.m. in the community room, free, and people should bring seeds in labeled envelopes.
```

Sample response (captured from a chat assistant, October 2026). Your output may differ:

```text
Seed Swap this Thursday at 6 PM in the Community Room! Bring seeds in labeled envelopes to share and take new ones home. Free for all. See you there!
```

It reads well, but it is 29 words with two exclamation points. It shortens the event's name to "Seed Swap," and it adds a promise ("take new ones home") the branch did not make. Now the same request with two reminders the branch sent last month:

```text
Our public library branch sends short text-message reminders about events. Here are two we sent last month:

Tue 4pm | Teen Game Club | Room B | Free, no sign-up
Sat 10am | Toddler Story Time | Children's area | Free, no sign-up

Write the reminder for this event in the same style: a seed library swap, Thursday at 6 p.m. in the community room, free, and people should bring seeds in labeled envelopes.
```

Sample response (captured from a chat assistant, October 2026). Your output may differ:

```text
Thu 6pm | Seed Library Swap | Community room | Free, bring seeds in labeled envelopes
```

Chapter 4 labels examples as Format, because they show the shape of the answer. Two samples carried the whole style without one written rule. The tool copied the order, the short day and time, the bars, and the plain ending, and it dropped the extra promise. Two or three samples are usually enough. Make them differ in the details you want the model to vary, and match in the shape you want it to keep.

### Try It Yourself 5.1: Count What It Invents 🛠️

**Predict:** Pick a one-line prompt you sent this month for class or work, with nothing private in it. Predict how many details in its response you never supplied.

**Run:** Send the one-line prompt in a fresh conversation, then mark and count every detail you did not supply. Add the facts the job needs and one sentence that forbids the rest, and send it fresh. Facts plus a guardrail is a deliberate pair (strategies 1 and 9), so this run changes two things on purpose. Count again. In your copy of `prompt-strategy-checklist.md`, fill the "Your example" cell for strategy 1 with both counts and the one fact that made the biggest difference.

**Explain:** Compare your first count with your prediction. In 1-2 sentences, explain why the count dropped, or why it did not, and name the run that would show which of the two additions did more.

### Quick Check 5.1 ✅

1. A coworker's prompt reads, "Write a thank-you note to our volunteers." Rewrite it with strategy 1, adding three facts the note needs and one sentence that forbids invented details.
2. A city recreation center wants its weekly class listings in one fixed style. Decide whether to describe the style in words or show two past listings, and justify your choice with the library reminder result.

---

## 5.2 Structure, Reasoning, and Decomposition

The strategies in this section shape how the answer is built. Strategy 3 decides the output's shape. Strategies 4 and 5 decide how the model works through a job that has more than one step.

### Output Structure

Output structure is the Format part of a prompt doing its job: a table with named columns, a numbered list, a template to fill, or a word limit. The test is simple. Where does the output go next? A group text, a spreadsheet row, a form field, and a printed flyer all need different shapes. A prompt that never says where the output goes leaves the model to pick a shape, and it often picks one that looks complete.

### Fix It 5.1: The Build Night Update 🔧

The secretary of a college robotics club needed to tell members that Thursday's build night had moved. She posts club news in the members' group text.

**Symptom:** The prompt gave every fact:

```text
Let the members of our college robotics club know that Thursday's build night moved from 5 p.m. to 6:30 p.m. It is in the same room, and everyone should bring safety glasses.
```

Here is the response it gave (captured from a chat assistant, October 2026):

```text
**Subject: Thursday Build Night Time Change**

Hi everyone,

Quick update: this Thursday's build night has moved from 5:00 p.m. to **6:30 p.m.** We'll be in the same room as usual.

Please remember to bring your safety glasses, as you won't be able to work in the build area without them.

See you Thursday!

[Your name]
[Robotics Club]
```

Every fact she gave is in the draft, plus one rule she never gave. Now picture pasting it into a group text.

**Diagnose:** Before you touch the prompt, list everything the secretary must delete or retype before this message fits a group text. Then decide which of the five parts of a prompt would have told the tool where the message was going.

**Repair:** The prompt never said where the message would go, so the tool guessed an email. It added a subject line, bold markup, a greeting, and a signature block with placeholders. The content was right and the shape was wrong. That is a missing Format part, which is strategy 3 on the checklist. Add a Format part and change nothing else:

```text
Let the members of our college robotics club know that Thursday's build night moved from 5 p.m. to 6:30 p.m. It is in the same room, and everyone should bring safety glasses. Format: one plain-text message for our club's group text, under 30 words, with no subject line and no bold or other formatting. Reply with the message only.
```

Sample response (captured from a chat assistant, October 2026). Your output may differ:

```text
Robotics club: Thursday's build night moved from 5 p.m. to 6:30 p.m. Same room as before. Please bring your safety glasses. See you there!
```

What changed: one thing. The prompt gained a Format part, and the request above it stayed word for word.

**Verify:** Count the words: 24, under the limit. There is no subject line, no bold, and no signature block, so the secretary can paste it as is. Check the facts: the new time, the same room, and the glasses are all there. "See you there!" is a flourish, not a fact. One more thing changed that the repair did not aim at. The first draft's added rule ("you won't be able to work in the build area without them") is gone, because a 30-word message left no room for it. Do not count that as proof the Format part prevents additions. It took two tries to get this failure. A first prompt about pulling action items from meeting notes came back as a table without being asked, so a missing Format part does not always fail. That is why you check every time.

### Try It Yourself 5.2: Shape It for Where It Goes 🛠️

**Predict:** Choose a message you send often that lands somewhere with a fixed shape, such as a group text, a form field, a spreadsheet row, or a calendar invite, with nothing private in it. Predict the shape a chat assistant will choose if your prompt has no Format part.

**Run:** Send your request without a Format part, then add only a Format part and send it fresh. Copy `prompt-card-template.md` and fill four fields for the version that worked: Name, Job, Prompt (with `[Format]` labeled), and Good output looks like. Make at least one of your two or three criteria about shape.

**Explain:** Did the tool's first shape match your prediction? In 1-2 sentences, explain where its guess came from.

### Step-by-Step Reasoning Requests

When a job applies rules to cases, ask the model to show each check before it gives the answer. Strategy 4 does two things for you. Research on large models found that asking for intermediate steps raised accuracy on reasoning tasks. In one 2022 study, adding "Let's think step by step" raised one 2022 model's score on a set of math word problems from 17.7 percent to 78.7 percent. Many current chat assistants already work through steps before they answer, so the gain on today's tools may be smaller. The second benefit matters more to you. Written checks give you something to verify line by line.

A youth sports league assigns practice fields by three rules. The coordinator asks about three requests:

```text
Our youth sports league assigns practice fields. Rules: (1) Field 2 has no lights, so every practice there must end by 6:30 p.m. (2) Teams under age 8 practice for 45 minutes, and older teams practice for 75 minutes. (3) Two teams cannot use the same field at the same time.

Requests for Wednesday:
A. U10 Hawks, Field 2, starting 5:30 p.m.
B. U7 Comets, Field 1, starting 5:45 p.m.
C. U12 Rockets, Field 1, starting 6:30 p.m.

Which requests can we approve as written? Check each request against each rule, one rule at a time, and show each check on its own line. Then give the final answer.
```

Sample response (captured from a chat assistant, October 2026). Your output may differ:

```text
[...]
**Request A: U10 Hawks, Field 2, 5:30 p.m.**
- Rule 1 (Field 2 must end by 6:30 p.m.): The practice runs 5:30 to 6:45 p.m. That is after 6:30, so it **fails**.
- Rule 2 (duration): 75 minutes for an older team. This is correct and the request doesn't conflict with it. **Pass**.
- Rule 3 (no overlap on the same field): No other request uses Field 2. **Pass**.
- Result: **Not approvable as written**, because it ends 15 minutes too late.
[...]
**Final answer:** You can approve **B (U7 Comets)** and **C (U12 Rockets)** as written. **A (U10 Hawks)** can't be approved as written because a 75-minute practice starting at 5:30 p.m. on Field 2 ends at 6:45 p.m., past the 6:30 cutoff. To fix A, start it by 5:15 p.m. on Field 2, or move it to another field. Field 1 is booked from 5:45 through 7:45 p.m.
```

Request A is the trap. It starts well before 6:30, and only the end time breaks the rule. You can check that line yourself in ten seconds: 5:30 plus 75 minutes is 6:45. The cut lines check B and C the same way, including the point that B ending at 6:30 and C starting at 6:30 do not overlap. Keep one limit in mind. The written steps are text the model produced, not a window into how it works. A neat chain of checks can still hold a wrong step, so verify each line the way you would verify any claim.

### Decomposition

**Decomposition** means splitting a job with several stages into separate prompts, one stage each, and checking each result before you feed it into the next. Picture a volunteer coordinator with 40 survey comments. She might send one prompt to group the comments into themes and check the themes against the comments. Only then would she ask for a short memo from the themes she approved. One giant prompt would hide a bad theme inside a polished memo. Decomposition puts a checkpoint where the error would start.

### Quick Check 5.2 ✅

1. You need each officer's name, role, and email address from a page of meeting notes, pasted into a spreadsheet with one column for each. Write the Format part of the prompt.
2. Analyze what the youth sports response's written checks let you verify that a one-line answer would not, and name the one thing the checks cannot prove.
3. A volunteer wants one prompt that reads 40 survey comments, finds themes, and writes a board memo. Break the job into stages with decomposition, and name what you check after each stage.

---

## 5.3 Persona, Grounding, and Guardrails

The last four strategies decide whose voice the model uses, which facts it may use, and what it must never add. They matter most when the output speaks for a business to the public.

### Persona and Audience Framing

Chapter 4's Role part names who the model plays. A **persona** is a Role described in enough detail (expertise, experience, and point of view) that it shapes what the model includes and how it sounds. Audience framing is the other half: say who will read the result and what that reader needs. Here a veterinary clinic uses both:

```text
You are a veterinary technician who has spent ten years calming nervous pet owners. Explain to a pet owner what will happen at her dog's first dental cleaning next week. She is anxious and has said she does not want medical jargon. Use only these facts: she drops the dog off at 8 a.m. and picks him up after 3 p.m., the dog is under anesthesia during the cleaning, a technician watches his heart rate and breathing the whole time, and he may be sleepy for the rest of the evening. Write four to six short sentences, spoken directly to her.
```

Sample response (captured from a chat assistant, October 2026). Your output may differ:

```text
You'll drop him off at 8 a.m., and then our team takes it from there. During the cleaning he'll be under anesthesia, which just means he'll be asleep and won't feel or remember anything. A technician stays with him the whole time, watching his heart rate and breathing, so someone is always keeping an eye on him. You can pick him up after 3 p.m. He may be sleepy for the rest of the evening, so plan on a quiet night at home with him. It's completely normal to feel nervous, and he'll be in good hands.
```

The persona likely bought the calm voice and the plain words, such as "which just means he'll be asleep." The audience line likely bought the closing reassurance. This run has no persona-free version to compare, so treat those as likely causes, not proven ones. Every fact is there. Read it a second time, though. "He won't feel or remember anything" is a medical claim the facts never made, and "he'll be in good hands" is a promise. Strategy 9 handles additions like these, later in this section.

### Grounding

**Grounding** means supplying the source the answer must come from and telling the model to answer only from it, including what to say when the source is silent. It is the most checkable strategy for accuracy, because it turns "is this true?" into "is this in the source?", and you can check that. Here is a client's question with no source:

```text
A client at our veterinary clinic picked up her cat after a spay surgery this morning. She texted the front desk to ask: "Can my cat eat dinner tonight?" Write a two-sentence reply from the front desk.
```

Sample response (captured from a chat assistant, October 2026). Your output may differ:

```text
Yes, she can have a small meal tonight, about half of her normal portion of her regular food, since anesthesia can leave cats a bit nauseous and a full meal may upset her stomach. Make sure fresh water is available, and please call us if she vomits, refuses food for more than 24 hours, or seems unusually lethargic.
```

The advice may be sensible. It is still the tool's advice (half a portion, a 24-hour rule), sent in the clinic's name, and nobody at the clinic approved it. Now the same question grounded in the clinic's own after-care sheet:

```text
A client at our veterinary clinic picked up her cat after a spay surgery this morning. She texted the front desk to ask: "Can my cat eat dinner tonight?" Write a two-sentence reply from the front desk. Answer only from the after-care sheet below. If the sheet does not answer her question, say so and ask her to call the clinic at 602-555-0117.

After-care sheet: Keep the cone on for 10 days. Keep your cat indoors and limit jumping for 10 days. Check the incision every day, and call us if you see redness, swelling, or discharge.
```

Sample response (captured from a chat assistant, October 2026). Your output may differ:

```text
Our after-care sheet doesn't say anything about feeding after surgery, so we can't confirm whether your cat can have dinner tonight. Please call the clinic at 602-555-0117 and we'll get you an answer right away.
```

The first reply said yes. The grounded reply said the sheet is silent and sent her to someone who can answer. That is the right result, even though it sounds less helpful. It still adds "right away," a small promise that check 4 in Section 5.4 would catch. The silent-source line told the model exactly what to do. A run of the same prompt without that line still said the sheet was silent, but it invented a call back from "a veterinary team member" that the clinic never offered.

### Try It Yourself 5.3: Fill the Grounding Gaps 🛠️

**Predict:** A book club wants to reserve a library meeting room every Tuesday for three months. Once you fill the gaps, predict what the grounded prompt below will say to two questions: can the club book all three months today, and are weekly standing bookings allowed? Answer each with a yes, a no, or "the policy does not say."

**Run:** Fill the three gaps from the grounding rules in this section, then send the prompt. Save your filled prompt as a prompt card in your library, with Strategies used filled in.

```text
You answer questions from patrons of a public library branch. Answer the question below using only ____. If the policy does not answer the question, say "____" and suggest the patron ask at the front desk. Do not ____.

Policy: Meeting rooms are free for nonprofit and community groups. Book up to 30 days ahead at the front desk or by phone. Each booking is for up to 3 hours. Rooms seat 24 people. Food is allowed, but no open flames.

Question: Can our book club reserve the room every Tuesday for the next three months?
```

**Explain:** Compare your response with the one below. In 1-2 sentences, explain which of your three filled gaps produced the answer's first sentence, and whether your run said the same.

Compare your run with the response one chat assistant gave to the filled prompt in October 2026:

```text
The policy does not say whether a group can reserve the room on a recurring basis, such as every Tuesday for three months. Here is what it does say:

- Meeting rooms are free for nonprofit and community groups.
- Bookings can be made up to 30 days ahead, at the front desk or by phone.
- Each booking is for up to 3 hours.

Because bookings can only be made up to 30 days ahead, you couldn't reserve all three months in advance. Whether a standing weekly reservation is allowed isn't addressed, so please ask at the front desk.
```

### Clarifying Questions First

Sometimes you do not know what the model needs until it asks. Strategy 8 tells it to ask before it writes. The president of a community college coding club tried it:

```text
I am the president of a community college coding club. I need a half-page flyer to recruit new members. Before you write anything, ask me up to three questions whose answers would change the flyer the most. Ask them all at once, then stop and wait for my answers.
```

Sample response (captured from a chat assistant, October 2026). Your output may differ:

```text
[...]
2. **Who are you trying to reach?** Complete beginners with no experience, students already in CS/IT courses, or both? This determines the tone (welcoming "no experience needed" vs. more advanced "build real projects") and what language or tech you highlight.

3. **What's the vibe and the main hook?** Is the draw career help (resume, internships, transfer to a university), community and fun (snacks, game nights, game jams), or hands-on skills? Tell me your club's name and any style preferences too (playful, sleek, techy, or colors and a logo to match).

Send your answers and I'll write the flyer.
```

The cut first question asked for the meeting's day, time, and place, what members will do there, and any sign-up link. It also named two vendor products. All three questions point at facts only the president has. Answer them in your next message, and you have built a strategy 1 prompt together. Use this strategy when the job is new to you. Skip it when you already know the facts, because the questions cost a turn.

### Negative Constraints and Guardrails

A **negative constraint** tells the model what not to do. A **guardrail** is a negative constraint aimed at a specific harm you can name in advance: a price, a promise, medical or legal advice, or a client's name. "Do not add prices, discounts, or services that are not listed" was a guardrail in the landscaping prompt. The veterinary technician prompt needed one too: "Do not add medical claims or promises beyond these facts." Write guardrails from the failures you have seen. The persona run showed you an added claim and a promise, so the guardrail names both.

### Quick Check 5.3 ✅

1. A hardware store wants a chat assistant to answer return questions from its posted return policy. Write the grounding sentence and the line that tells the model what to say when the policy is silent.
2. A pet groomer's draft reply to a client says, "Your dog won't feel a thing during the nail trim, and we'll have him ready by noon." The groomer supplied neither fact. Decide whether the groomer could send it as written, and write one guardrail that would prevent both additions.

---

## 5.4 The Output Checklist and the Repair Method

Strategies are half the skill. The other half is proving a strategy helped. For that you need a fixed way to judge a response, so that two runs get the same test.

### The Output Checklist

The **Output Checklist** is five checks you run on every response before you use it. Mark each one Yes, Partly, or No, and quote the line that decided it.

1. **Did it do the task?** The job the prompt asked for, at the size it asked for.
2. **Right shape?** The format the next step needs, ready to paste or send.
3. **Every claim traceable?** Every fact, name, or number it states matches your prompt or source.
4. **Nothing added?** Nothing new: no services, rules, promises, or details you did not supply.
5. **Tone fits the audience?** The voice suits the reader you named.

The checklist grows out of Chapter 1's three passes. Checks 1 and 2 are the first pass, check 3 is the second, and check 4 is the third. Check 5 is new, because a prompt that names an audience can miss it. The packet file `output-checklist.md` gives you the form.

### Try It Yourself 5.4: Score Before You Trust 🛠️

**Predict:** You will send the one-line landscaping prompt from Section 5.1 yourself. Predict which of the five checks your response will fail.

**Run:** Send the prompt in a fresh conversation. Fill a copy of `output-checklist.md` for the response, with Yes, Partly, or No on each check and the line you quoted to decide it.

**Explain:** Compare your marks with your prediction. In 1-2 sentences, explain how you marked check 3 when the prompt supplied no facts, and why. A run that returns only a template with blanks may make no claim at all, so say so if yours did.

Compare your marks with the October run in Section 5.1. Its six services and its free estimate fail check 4, and its claims fail check 3, because the prompt supplied nothing to trace them to. The fully specified run passes checks 1, 2, and 5. It passes checks 3 and 4 only Partly, on one line. "So your yard gets just the water it needs" is a claim nobody supplied, so it cannot be traced, and it is also an addition. One untraced claim can cost a mark on both checks.

### The Repair Method

When a prompt fails, repair it in three moves. Diagnose with the Prompt Strategy Checklist, change one thing, and compare the scores. One change per run is the rule that lets you say what helped. Change two things and the score can rise while you learn nothing about why. Chapter 6's refinement loop builds that rule into a full method with versions and a log.

The three moves, as a picture:

```mermaid
flowchart TD
    accTitle: The repair method
    accDescr: Diagnose the failed prompt with the Prompt Strategy Checklist, change one thing, and compare the scores. If the score went up, keep the change. If it did not, undo the change and diagnose again.
    A[Diagnose with the<br>Prompt Strategy Checklist] --> B[Change one thing]
    B --> C{Did the<br>score go up?}
    C -- Yes --> D[Keep the change]
    C -- No --> E[Undo it]
    E --> A
```

Here is a Deskside prompt from Copperwind, written before the team had a library:

```text
You are a Deskside support technician at Copperwind IT Services, a managed IT services company in Phoenix. Write a reply to the client ticket below. Keep it under 120 words and friendly.

Ticket: Our front office printer says "offline" again and nobody can print invoices. We already turned it off and on. Can someone help today? - Lorena, office manager
```

Sample response (captured from a chat assistant, October 2026). Your output may differ:

```text
Hi Lorena,

Thanks for reaching out, and sorry about the trouble. I know it's frustrating when invoices can't go out. Yes, we can help today.

I'd like to connect remotely to check the printer's network connection and the print queue on your front office computer. Offline errors that keep returning are often caused by the printer's IP address changing or a stuck print job.

Could you let me know a good time in the next hour or two, and whether the printer's screen shows a Wi-Fi or network error? If it's easier, reply with a phone number and I'll call you.

We'll get you printing again soon.
[...]
```

Score it. Checks 1, 2, and 5 pass: it is a short, friendly reply. Checks 3 and 4 fail. The causes it names ("the printer's IP address changing or a stuck print job") trace to nothing the team wrote. The team's own steps, below, start with the cable and the printer list, and this reply skips straight to a remote session. "Yes, we can help today" and "in the next hour or two" are promises no technician made, and so is the call back. Run the strategy checklist and the gap is strategy 7: the prompt gave the model no source, so it wrote a likely procedure. The one change is to hand over the team's steps and limit the reply to them. Send the prompt without the [Step] lines:

```text
[Step 1: set the role, the job, and its size]
You are a Deskside support technician at Copperwind IT Services, a managed IT services company in Phoenix. Write a reply to the client ticket below. Keep it under 120 words and friendly.
[Step 2: paste the input the reply answers]
Ticket: Our front office printer says "offline" again and nobody can print invoices. We already turned it off and on. Can someone help today? - Lorena, office manager
[Step 3: tie the reply to the team's own source]
Answer only from the Deskside team's steps below.
[Step 4: supply that source in full]
Deskside steps for a printer that shows offline: (1) Check that the printer's network cable is plugged in, or that its screen shows a Wi-Fi connection. (2) On one office computer, open the printer list, remove the printer, and add it again. (3) If it still shows offline, reply to this ticket, and a technician will connect remotely during business hours.
```

Sample response (captured from a chat assistant, October 2026). Your output may differ:

```text
Hi Lorena,

Sorry about the printer trouble! Since a restart didn't fix it, here are two quick things to try:

1. Check that the printer's network cable is firmly plugged in, or that its screen shows a Wi-Fi connection.
2. On one office computer, open the printer list, remove the printer, and add it again.

If it still shows offline after that, just reply to this ticket and a technician will connect remotely during business hours to take a look.

Thanks, and we'll get you back to printing invoices soon!
[...]
```

The steps now match the team's procedure, and the remote session moved to "during business hours," as the source says. Check 3 passes. Check 4 passes only Partly, on one line: "we'll get you back to printing invoices soon!" The ticket asked for today, and the model still answered the ticket's wish, in softer words. Grounding fixed the procedure but did not stop the promise. This prompt met two of strategy 7's three tests. It never said what to do when the steps are silent, and the ticket asked about today. A guardrail that names the promise is the smallest fix, so the next run adds one sentence after the grounding line and changes nothing else:

```text
Do not promise a time, and do not add steps that are not in them.
```

Sample response (captured from a chat assistant, October 2026). Your output may differ:

```text
Hi Lorena,

Sorry about the printer trouble, and thanks for already trying a restart. Here are two things to try:
[...]
If it still shows offline after that, just reply to this ticket and a technician will connect remotely during business hours to take a look.

Thanks,
Copperwind IT Services Deskside Support
```

All five checks pass, and the closing promise is gone. Because each run changed one thing, you can attribute each gain. Grounding replaced the invented procedure with the team's steps, and the guardrail removed the promise. One caution from Chapter 2 still applies. Two runs of one prompt can differ by chance, so run a card more than once before the whole team relies on it.

### The Repair Sheet and Library v2

The packet file `prompt-repair-sheet.md` holds one block per run. Each block records the weak prompt and its score, the checklist diagnosis, the one change, the repaired prompt with the tool, the model, and the date, and the new score with the result. One block per run keeps the evidence together.

Chapter 4 ended with library v1: three to five Deskside cards in the prompt card format. Its Strategies used field stayed empty for this chapter to fill. Library v2 is that library with the field filled on every card, so a teammate can see why each prompt works, plus the new cards you repair in this chapter. Use your own library if you built one, or the starter `prompt-library-v1-starter.md`, which holds three finished Deskside cards. If you saved the printer prompt above as a card, its line would read:

```text
* Strategies used (Chapter 5): grounding (the Deskside printer steps, answer only from them), negative constraints and guardrails (no promised time)
```

### Try It Yourself 5.5: Repair One Deskside Prompt 🛠️

**Predict:** A technician sends this prompt for a common ticket:

```text
Write a reply to this ticket: I can't see the shared billing mailbox in my email since yesterday. - billing clerk at a client office
```

The team knows two facts the prompt leaves out. Copperwind adds someone to a shared mailbox only after their manager approves it in writing. New access can take up to an hour to appear. Predict which of the nine strategies the prompt most needs.

**Run:** Send the prompt as written and score the response with the Output Checklist. Diagnose with the Prompt Strategy Checklist, make one change, and send the repaired prompt fresh. Score it, and fill one block of `prompt-repair-sheet.md`. Then write the repaired prompt as a prompt card with Strategies used filled. That card can join your library v2.

**Explain:** Was your prediction the change you made? In 1-2 sentences, attribute the difference between your two scores to your change, and say what run would make you more confident.

### Quick Check 5.4 ✅

1. A teammate's run of the grounded printer prompt tells Lorena to restart her router first, then says a technician will connect remotely during business hours. Score it on checks 3 and 4 against the Deskside steps, and name the line that decides each mark.
2. A teammate repaired a prompt by adding grounding, a word limit, and a persona at once, and the score rose from two checks to five. Analyze what the repair sheet can and cannot conclude about why, and describe the runs that would settle it.

---

## 5.5 Summary and Retrieval 💡

### Key Concepts

* A strategy is a named move with a test you can run on a prompt. The Prompt Strategy Checklist holds nine of them, and each one strengthens a part of the prompt Chapter 4 named. Use it to diagnose, and add only what the job needs.
* Specificity and context come first: the more the model knows, the less it invents. Pair them with a guardrail that forbids the rest. Examples (few-shot) teach a house style faster than a description can.
* Output structure fixes the shape. Ask where the output goes next, and write the Format part for that place. A missing Format part does not always fail, so check every response.
* Step-by-step reasoning requests give you checks to verify line by line, though the written steps are not proof of how the model worked. Decomposition puts a checkpoint between stages.
* A persona shapes voice and content, and audience framing names the reader. Grounding supplies the source, limits the answer to it, and says what to do when the source is silent. It turns "is this true?" into "is this in the source?"
* The Output Checklist scores every response on five checks: did it do the task, right shape, every claim traceable, nothing added, and tone fits the audience. Quote the line behind each mark.
* The repair method is diagnose, change one thing, and compare. One change per run is what lets you attribute a gain, and library v2 records the strategies on every card.

![On a nine-switch bench, the examples switch links two library reminders to a new message that matches their style and drops an extra promise.](https://jor2050111.github.io/img/cis137/ch05-summary-infographic.png)

[Open the Chapter 5 infographic full size](https://jor2050111.github.io/img/cis137/ch05-summary-infographic.png)

#### The Infographic in Words

Change one thing in your prompt. Then compare. The Prompt Strategy Checklist covers specificity and context, examples (few-shot), output structure, step-by-step reasoning requests, decomposition, persona and audience framing, grounding, clarifying questions first, and negative constraints and guardrails.

A 29-word library reminder added a promise that people could take seeds home. With two examples in the prompt, the next answer matched the library's style and dropped that promise. Record strategy 2 under Strategies used on the prompt card.

Score both answers with the Output Checklist. Check the task, shape, source for each claim, additions, and tone. Quote the line behind each score.

### Key Terms

See course glossary for full definitions

* strategy, Prompt Strategy Checklist (Section 5.1)
* decomposition (Section 5.2)
* persona, grounding, negative constraint, guardrail (Section 5.3)
* Output Checklist (Section 5.4)

### Retrieval Practice

Answer from memory before checking back through the chapter.

1. Name the nine strategies on the Prompt Strategy Checklist in order, and give the test for any three of them.
2. State the five checks of the Output Checklist, and explain why the first landscaping response failed check 4.
3. Explain why the repair method changes one thing per run, using the Deskside printer repair.
4. From Chapter 3: Explain the difference between a lead and a fact, and name the strategy from this chapter that keeps an answer inside a source you supply.
5. From Chapter 1: Describe the three passes you make over every response, and match each pass to the Output Checklist checks that grew out of it.

---

## 5.6 Skills Lab 5A: Repair the Marketing Prompts

**Goal:** Repair three weak Copperwind marketing prompts with the Prompt Strategy Checklist, score every run with the Output Checklist, and hand Mei Lin a v2 prompt library with evidence of which strategy paid off.

**Starter files:** Provided files in `assets/code/chapter-05/` from the course data pack. The lab uses `skills-lab-5a-worksheet.md` (your answer file) and `copperwind-marketing-prompts.txt` (Mei Lin's request, the three weak prompts, and the facts they may use). It also uses `prompt-strategy-checklist.md`, `output-checklist.md`, `prompt-repair-sheet.md`, `prompt-card-template.md`, and `prompt-library-v1-starter.md` (three finished Deskside cards). Download the [course data pack](https://jor2050111.github.io/data-packs/cis137-data-pack.zip), extract it, and work at the extracted `cis137` root. Open each file in any text editor and never retype the file contents. The files are fictional, so you may paste them into a chat assistant once your privacy plan allows it. Every AI response you need, you generate live in a chat assistant from your course roster and paste into the worksheet. Send each run in a fresh conversation, so one run cannot shape the next. Turn off memory or use a temporary chat, and note it if your tool has neither.

You first met Copperwind in Chapter 1. This lab gives you everything it needs, so you do not need any earlier file. If you built your own library in Chapter 4, you may use it in place of the starter.

### Part 1: Foundation (Aligns with Objective 5.1)

Work in `skills-lab-5a-worksheet.md`, which has a space for every task below. Read `copperwind-marketing-prompts.txt` in full before you write a prompt.

1. Before you send any prompt, write your privacy plan in two lines: what from the file may go into a tool, and what will stay out of every prompt. Mei Lin's file includes one internal note. Decide whether it goes into a prompt, and give your reason in one sentence.
2. Send Weak Prompt 1 exactly as written. Paste the prompt and the response with the tool, the model, and the date. Score the response with the Output Checklist: Yes, Partly, or No on each check, with the line you quoted to decide it.
3. Choose the one strategy from the Prompt Strategy Checklist that would fix the response's worst failure, and add it using only facts from the file. Change nothing else, send the repaired prompt, and paste it with the response. Score it with the Output Checklist, and fill a `prompt-repair-sheet.md` block for the run.

### Part 2: Application (Aligns with Objectives 5.1 and 5.2)

4. For Weak Prompts 2 and 3, run each as written, paste it, and score it. Diagnose each one with the Prompt Strategy Checklist, marking every one of the nine strategies Used, Missing, or Not needed. Name the missing strategy behind the worst failure, and say why in one sentence.
5. Repair Weak Prompts 2 and 3 one change at a time. After each change, send the prompt fresh, paste the prompt and the response, score it, and fill a repair-sheet block. Stop when a run passes all five checks or after three changes, and say which happened.
6. List every claim in your final backup-service email. Mark each one against the file: Holds (it says the same), Contradicted (it says otherwise), or Not in source (it is silent, but a record could settle it). A claim no record could settle, such as how a reader will feel, is **Unverifiable**, a fourth verdict this chapter adds. Fix any claim that is not Holds by hand, and say what you changed.

### Part 3: Extension (Aligns with Objectives 5.2 and 5.3)

Mei Lin wants library v2 and the evidence behind it. Deliver all three tasks in the worksheet.

7. Build library v2. Fill the Strategies used field on each of the three starter cards (or your own v1 cards). Add your three final marketing prompts as new cards in the prompt card format, with every field filled. You may add your Try It Yourself 5.5 card too.
8. Choose one starter card and one strategy it lacks. Replace any name in its example input first. Then run the card as written and again with that one strategy added, each in a fresh conversation. Score both runs with the Output Checklist, and attribute the difference in two or three sentences.
9. Write a note to Mei Lin (120 to 180 words). Name the strategy that paid off most across your repairs, and give the evidence: the scores before and after, and one quoted line from each run. Then name one card in your library the Deskside team should not use yet, and say what would make it ready.

### Questions & Analysis 🤔

Answer both questions in the worksheet's final section. These answers carry significant rubric weight.

1. Find the single change in your repair-sheet blocks that raised a score the most. Quote the before and after lines from your log that show the gain, and attribute it to the strategy. Then name one other cause from Chapter 2 that could explain a change between two runs, and describe the run that would rule it out.
2. Find the claim in your Part 2 Task 6 list that came closest to reaching Mei Lin unnoticed. Quote it from your log, name the Output Checklist check that caught it, and name the strategy that should have prevented it. If no strategy could have prevented it, argue why. If every claim held, quote the claim that was hardest to trace and explain what made it hard.

**Submission:** Submit your completed worksheet as one file named `skills-lab-5a-lastname.md`, with your library v2 pasted into Part 3 Task 7. Keep every answer under its task heading. Include every prompt you sent with the tool, the model, and the date, and every response you received, pasted exactly, with your Questions & Analysis answers clearly labeled at the end. Save a separate copy of library v2 for your own use.

### Rubric: Skills Lab 5A

This lab is graded with the standard
[Skills Lab Rubric](../skills-lab-rubric.md): four criteria, five
levels from Mastery to Not Evident. The criteria are Technical
Accuracy and Efficiency, Output Quality, Documentation Quality, and
Analysis, Interpretation, and Response to QUESTION(s). The criteria
and levels are the same everywhere. Your instructor sets the point
values in your course. Check the syllabus and the Canvas rubric
attached to this lab for the values that apply to you.

---

## 5.7 Review Questions 🔄️

1. **Understand:** Explain the difference between a persona and grounding to a coworker who has never written a prompt, in no more than three sentences, with an example of each.

2. **Apply:** A tax preparation office wants a one-paragraph email reminding clients which documents to bring to their appointment. Write the prompt using at least three strategies from the checklist, and label each strategy you used.

3. **Analyze:** A hiring coordinator at a bakery asked for a job posting and got one that listed a benefit the company does not offer. She added a persona, two sample postings, and a guardrail in one revision, and the benefit disappeared. Analyze what she can and cannot conclude about which strategy removed it, and design the runs that would tell her.

4. **Evaluate:** A manager wants every Deskside prompt to end with a step-by-step reasoning request "because it makes answers better." Judge the rule with the evidence in this chapter, and recommend which kinds of tickets should use the strategy and which should not.

---

## Further Reading 📖

* [Language Models Are Few-Shot Learners (Brown et al., 2020)](https://arxiv.org/abs/2005.14165): The paper that showed a large model could take on a new task from a few examples in the prompt, with no extra training. Its Figure 2.1 shows the few-shot setup this book uses, examples placed in the prompt.
* [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models (Wei et al., 2022)](https://arxiv.org/abs/2201.11903): A study showing that example prompts with written reasoning steps improved large models on arithmetic, commonsense, and symbolic reasoning tasks.
* [Large Language Models Are Zero-Shot Reasoners (Kojima et al., 2022)](https://arxiv.org/abs/2205.11916): The source of the 17.7 to 78.7 percent result in Section 5.2, from one added sentence: "Let's think step by step."
* [The Prompt Report: A Systematic Survey of Prompt Engineering Techniques (Schulhoff et al., 2024)](https://arxiv.org/abs/2406.06608): A survey that sorts 58 text prompting techniques and defines the field's vocabulary. Use it to look up a strategy by its research name.
* [Generative AI Profile, NIST AI 600-1 (National Institute of Standards and Technology, 2024)](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence): The companion to the NIST AI Risk Management Framework (NIST AI RMF) for generative AI, published July 2024. It names twelve risks, including confabulation, its term for confident false content.

---

## Looking Ahead ⏩

You can now strengthen a prompt with named strategies and prove a change helped with a checklist. Chapter 6 turns the repair method into a loop. You will write your criteria before the first run, version every prompt, and finish the library a colleague can pick up and use.

**Still open:** People found most of these strategies by trying things, and a strategy that helps one model can do nothing for the next. How would you find out that one of yours had stopped working?
