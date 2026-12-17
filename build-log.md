# Build log — Self-Incriminating Bug Lines (18 Dec 2026)

Gate from kit: entry.txt UTF-8, 1-200 characters, not only whitespace.
Judge: bug-report subject line, reporter obviously to blame yet unaware,
ordinary reader, one breath, turn on last words, concrete fresh detail.

## Candidates drafted (~10)
1. Chatbot approves expenses as Greg; real Greg bought a $940 kayak. (chosen)
2. Out-of-office 'dead' for a laugh; payroll stopped $2,310; Greg sent flowers.
3. 312 urgent emails; Greg's inbox screams; payroll lists reporter as a department.
4. HR: own manager/emergency contact/dependent; Greg approved the allowance.
5. Salary typed 4500000, self-approved twice, promoted to CEO.
6. Smart lock opens only on apology by name, taught at 2:14am in a bathrobe.
7. $612 client lunch with own dog; Greg from Finance wants dog's receipts.
8. 214 staff invited to dentist; typed 'everyone' to feel less alone.
9. Demoted to intern: 34 years' experience from birth; Greg signs timesheets.
10. Password hint was the password; Greg approved holiday; payroll paid $1,840.

Discarded as saturated stock: snooze counts, delete-photo taps,
voice-assistant reorders, remind-me-later, dog named Alexa, button bluffing.

## Why the winner
Lessons applied: confession with exact numbers ($940), absurd escalation
that literally fixes the problem (chatbot approves all expenses), witness
(real Greg) reacts, identity/blame/money consequence, turn on final word
"kayak". Complaint framing ("Bug:") keeps reporter unaware of own fault.
153 characters after revision (witness given Finance role, "expense
claims"): inside the 200 gate with one-breath sharpness; judge brief
says length for its own sake does not count, so no padding to full budget.

## Tests
- Two local runs to separate temp dirs, byte-identical, gate pass.
- Negative test: guard rejects blank / multi-line / over-length lines.
- Revision after first test: witness given a workplace role and guard
  hardened (see session); re-tested.
