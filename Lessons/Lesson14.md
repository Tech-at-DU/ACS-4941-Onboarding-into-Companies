# Lesson 14: Onboarding Into a Company, Demo Day & Wrap-Up

**Week 8 · Wednesday, December 9, 2026 · 10:00 AM – 12:45 PM**

> **Get set up now:** download the **[Hoardly Ledger](../Resources/Hoardly_Ledger.zip)** and unzip it. Don't run anything yet; figuring out how is part of the first activity. You'll need Python 3.9+ and nothing else.

## Minute-by-Minute

| **Elapsed** | **Time** | **Activity** |
| --- | --- | --- |
| 0:00 | 0:10 | Final standup |
| 0:10 | 0:15 | First-week judgment calls |
| 0:25 | 0:35 | Day one at Hoardly: codebase scavenger hunt & first PR |
| 1:00 | 0:15 | 30-60-90 plan peer review |
| 1:15 | 0:10 | BREAK |
| 1:25 | 0:30 | Demo day |
| 1:55 | 0:15 | Retrospective: what worked in your search |
| 2:10 | 0:25 | Your next 30 days |
| 2:35 | 0:10 | Course feedback & close |
| TOTAL | 2:45 | |

## Why you should know this

Getting hired is the start, not the finish. New engineers who ramp up quickly earn trust, get better projects, and are in a stronger position when budgets get cut. Most courses stop at the offer. This one ends with what it actually takes to succeed once you're in, and with a plan to keep your search going after the term ends.

## Learning Objectives

1. Describe what typically happens in a new engineer's first 90 days and how to ramp up effectively
1. Navigate an unfamiliar codebase efficiently, using AI tools responsibly
1. Explain common workplace norms: PR etiquette, asking questions, 1:1s, performance reviews, and AI tool policies
1. Present a deployed project and defend its decisions
1. Create a plan to keep your job search moving after the course

## Final Standup (10 min)

Bring the totals from your tracker for the whole term: messages sent, informational interviews, applications, and interviews. You'll use them again in the retrospective.

What I did this term · What I'll do next · What I need help with.

## First-Week Judgment Calls (15 min)

You accepted the Hoardly offer from Session 13, and today is your first week. For each situation, write one sentence about what you'd do (about 1 minute), then compare answers as a class (about 1 minute).

1. **Day 2.** The setup instructions fail at step 3. You've been stuck for 40 minutes, and everyone looks busy.
1. **Day 3.** A teammate says, "Just paste the error into ChatGPT." The error log includes a customer's name and email.
1. **Day 5.** Your first PR gets 14 review comments. A few are blunt.
1. **Week 2.** An AI tool wrote most of a function in your PR. The tests pass. Do you mention it?
1. **Week 2.** Your first 1:1 with your manager is in 10 minutes, and you have nothing to bring.
1. **Week 3.** You fixed a flaky test nobody asked you to fix. Where should that go, besides the PR?

**The habits behind these answers:**

- **Asking questions:** try for 30–60 minutes, then ask, and include what you've already tried. Ask in public channels when you can, since others probably have the same question. Keep a doc of answers so you never ask twice.
- **AI tools:** find out the policy in week 1. Which tools are approved? What code or data can you share with them? Should AI-assisted work be labeled in PRs? Never assume your personal habits are allowed. Treat AI output like code from a fast but unreliable teammate: useful, but always reviewed.
- **PRs:** keep them small, and write a description covering what changed, why, and how you tested it. Review comments are about the code, not about you.
- **Your manager:** bring an agenda to every 1:1 (progress, blockers, feedback, growth). Early on, ask, "What does success look like for me at 30, 60, and 90 days?"
- **Brag document:** a running list of what you shipped, fixed, and learned. You'll need it for performance reviews, raises, and your next resume.

## Day One at Hoardly: Codebase Scavenger Hunt & First PR (35 min)

Your onboarding buddy hands you the **[Hoardly Ledger](../Resources/Hoardly_Ledger.zip)**, the service that records every payment and refund. Work on your own.

**The hunt (20 min).** Write down each answer **and the file where you found it**:

1. **How do you run it locally?** Get the server running and open `/health`. Find the real steps; don't just guess.
1. **Where does a refund request enter the code, and where does it touch the database?** List the files in order.
1. **What are the team's conventions** for tests and PR descriptions? Look at recent merged PRs.
1. **What's the AI tool policy?** Could you paste an error log with customer data into Hoardly Assist?
1. **Find one small improvement** you could make as a first contribution.

You may use an AI tool to help you navigate, but check every answer in the actual code. Note any time the AI pointed you the wrong way.

**Write your first PR description (8 min).** Pick your improvement from question 5. Write the PR description you'd submit, following the team's format. Assume your fix works, so describe how you'd test it.

**Debrief (7 min):**

- What was your first contribution? Did anyone pick a change they should ask about first?
- Where did an AI tool help, and where did it send someone the wrong way?
- Read one PR description out loud. Would a reviewer know what changed, why, and how it was tested?

## 30-60-90 Plan Peer Review (15 min)

Swap your [30-60-90 Day Onboarding Plan](../Assignments/Onboarding_Plan.md) with a classmate. The instructor joins as the third reviewer.

1. **Read (5 min)** your partner's plan and mark it up:
   - [ ] **Specific:** each bullet is an action you could check off. Circle anything as vague as "learn the codebase."
   - [ ] **Realistic:** could a new hire really do this by day 30, 60, or 90?
   - [ ] **AI tool policy:** includes questions to ask *and* how they'll follow the answers
   - [ ] **1:1 questions and brag document:** three questions, and a plan for when the brag document gets updated
   - [ ] **Tailored:** it's clearly about this role and company, not any job
1. **Trade feedback (8 min):** about 4 minutes each. Start with the strongest bullet, then the vaguest one and how to fix it.
1. **Note your changes (2 min)** at the top of your plan.

These checks match the [grading](../Assignments/Onboarding_Plan.md#grading). Submit your final plan by 11:59 PM tonight.

## Demo Day (30 min)

Each student (10 minutes each) presents their [proof-of-work project](../Assignments/Portfolio_Proof_of_Work.md#demo-day-session-14):

- **2 minutes:** live demo from the public URL
- **3 minutes:** walk through one decision from your `DECISIONS.md`: what you chose, the alternatives, and why
- **5 minutes:** questions from classmates and the instructor, the kind an interviewer would ask

**Before you present:** open your live URL in a tab and test the exact flow you'll demo. Keep a screenshot or short video ready in case the live site fails. If it does, say so calmly and switch to the backup. Interviewers notice how you handle it.

**If you're watching,** ask at least one question during the demos. Some starting points:

- "What would break first if 1,000 people used this tomorrow?"
- "What would you change if you started over?"
- "Which part did AI help with, and how did you check it?"
- "Walk me through what happens when I click that."

Also write down one thing the presenter did well:

- [ ] The demo worked from the public URL, or they recovered smoothly
- [ ] The decision had real alternatives and a clear reason
- [ ] They answered questions directly, and said "I don't know, but here's how I'd find out" when needed

These are what's [graded](../Assignments/Portfolio_Proof_of_Work.md#grading) for demo day.

## Retrospective: What Worked in Your Search (15 min)

**Do the math (4 min).** Using your tracker totals from standup, work out:

| From | To | Your rate |
| --- | --- | --- |
| Messages sent | Replies | |
| Informational interviews | Referrals or interview leads | |
| Applications | Interviews | |

Which channel turned into interviews most often? Which took the most time for the least result?

**Discuss (11 min):**

- Compare rates. Did warm outreach beat cold applications for most people?
- What was the most useful thing you did this term?
- Where did AI help your search? Where did it hurt or waste time?
- What one piece of advice would you give next term's students? (The instructor will collect these.)

## Your Next 30 Days (25 min)

The term ends, but most job searches don't.

**Write your plan (15 min).** Base your targets on the rates from the retrospective. Put more time into what worked.

| Area | Your plan |
| --- | --- |
| **Weekly targets** | Outreach messages, informational interviews, applications, practice problems |
| **Three follow-ups** | Names, and the date you'll contact each one |
| **One skill gap** | From your mock loop feedback, and how you'll close it in 30 days |
| **Proof of work** | One improvement you'll ship to your project, such as a feature, more tests, or a README fix |
| **Check-in with ACS staff** | A date |

**Set up accountability (5 min).** Pair with a classmate. Agree on a weekly check-in, either a 15-minute call or a message thread, and **put the first one on your calendar before you leave**.

**Share (5 min).** Each student says one commitment for this week out loud.

## Course Feedback & Close (10 min)

- Course feedback survey (5 min, in class)
- Final reminders:
  - 30-60-90 plan due **tonight at 11:59 PM**
  - **All late and make-up work is due Friday, 12/11 at 11:59 PM**
- Keep in touch, and when you're hired, come back as an alum and help the next group

## Additional Resources

1. [Hoardly Ledger](../Resources/Hoardly_Ledger.zip): practice codebase for the scavenger hunt
1. [30-60-90 Day Onboarding Plan](../Assignments/Onboarding_Plan.md) and the [30-60-90 Plan Workbook](../Resources/Onboarding_Plan_Workbook.md)
1. [AI at work](../Resources/AI_In_The_Job_Search.md#9-ai-at-work-after-youre-hired)
1. [Proof-of-Work Portfolio: Demo Day](../Assignments/Portfolio_Proof_of_Work.md#demo-day-session-14)
