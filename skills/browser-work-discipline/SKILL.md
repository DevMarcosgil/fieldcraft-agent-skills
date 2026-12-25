---
name: browser-work-discipline
description: "Use for browser-based work that depends on existing sign-ins: name the account, choose the browser that already holds the session, plan owner verification taps up front, and handle takeovers without losing state."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# Browser Work Discipline

Route every browser task to the browser that already holds the session it needs, expect the owner's one verification tap on sensitive pages, and never make him hunt for a tab. Written from the Dec 24, 2026 SMTP setup, which bounced across three browsers for ~30 minutes because none of this was checked up front.

## Pre-flight: account first, browser second

- Name the exact account the task depends on before starting anything, such as [account email] or [account email]. A task that "needs Google" without a named account is not ready to start.

- Check which of the owner's browsers actually holds a signed-in session for that account, using the known browser/account map below and the current browser status. Start the task in that browser, once, instead of starting anywhere and hopping when a sign-in wall appears.

- Treat moving a task to another browser as starting over. A move loses the task's open tabs and does not carry sign-ins with it, so a page that was open or an account that was signed in at the old browser is gone at the new one. Move only when the needed session lives there, and say plainly that the move restarts the page work.

- When the needed account is not signed in anywhere reachable, say so in one line and ask the owner to sign in on the browser you name, instead of attempting sign-ins with saved credentials on a tour of his machines.

## The re-verification rule: the owner's tap, planned not discovered

- Expect Google's "verify it's you" challenge (passkey or security key) on sensitive pages even inside a signed-in session. App Passwords is the proven example; account security, password, and recovery pages behave the same way. No browser Muse drives can complete a passkey or security-key challenge — that tap is the owner's, always.

- Plan for the tap at the start of the task, not when the challenge surprises you mid-run. Open the sensitive page in front of the owner early, name the one thing he has to do there (passkey tap, or "Try another way" and his own password typed by him), and continue the task the moment he hands control back.

- Never retry a saved password the provider has already rejected. A rejected saved password is stale; another attempt risks a lockout and proves nothing. A rejected saved login means the owner signs in himself or resets it — not a third try.

## Takeover and hand-back etiquette

- When the owner says "open this on my computer" or "I don't see it", open the page as a fresh visible tab in the task's window (`browser.windows` open) so it sits in front of him. Never assume a tab the task opened earlier is the one he is looking at.

- The owner saying "done", "signed in", or anything else in chat does not hand browser control back. Control returns only through the hand-back control in the browser window itself. If the window shows the user has control, do not send task updates — they bounce and nothing queues. Ask once for the hand-back, name where the control is, and wait.

- Handing control back is not an answer, an approval, or permission to repeat an uncertain action. After a hand-back, re-read the page state before continuing, because the browser keeps no record of what the owner did while he had it.

- Ask for takeovers in one message with everything he needs: which computer, which page, what he will see, and the exact tap or entry that is his. Do not drip the steps across several messages while he stands at the machine.

## Maintain your own browser/account map

Keep a dated local map — outside this skill — with one row per browser or device: which accounts are signed in there, which work must run as which account, and any saved credential known to be stale. Re-verify the map when a live task disagrees with it, and update the dated fact instead of working around it.

## Stack owner asks

When a task needs the owner at two points (a sign-in, then a verification tap), stack both asks into the first takeover so one sitting at the machine covers the whole job. Do account-free preparation first — reading configuration, testing a credential from the shell, checking what a form needs — so the browser run is the last step, not the discovery tool.
