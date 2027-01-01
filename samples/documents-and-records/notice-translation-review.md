# Translation review: fictional notices

These are illustrative reference translations, not the only correct wording. Compare the output with the linked source and review every item below.

## Pool notice: English to German

Source: [summary-pool-notice.txt](summary-pool-notice.txt)

> Das städtische Schwimmbad schließt am 5. Juni 2027 und öffnet am 12. Juni 2027 wieder. Während der Schließung gib die Leihschlüssel am Westschalter zurück. Die Schwimmbadkarten bleiben gültig, aber die Kurse müssen neu gebucht werden.

- [ ] Both dates and the close/reopen order are correct.
- [ ] Loan keys go to the west desk during the closure.
- [ ] Passes remain valid; lessons need rebooking.

## Workshop notice: German to English

Source: [summary-workshop-notice-de.txt](summary-workshop-notice-de.txt)

> The workshop closes on 12 March 2027 and reopens on 19 March 2027. When the service counter is closed, use the return box. Batteries must always go to the counter, never into the return box.

- [ ] Both dates and the close/reopen order are correct.
- [ ] The service counter is a place, not an electrical switch.
- [ ] The battery instruction retains both “always” and “never”; batteries do not go in the return box.

## Review, testing and exam: German to English

Source: [translation-context-de.txt](translation-context-de.txt)

> The draft is ready for review by the team. The software is ready for testing. The student is ready for the exam. Invoice INV-2042: €1,250.50; contact: https://example.invalid/info; hello {name}.

- [ ] Keep the three distinct meanings: document review, software testing and an exam.
- [ ] Preserve the invoice identifier, the value and currency, the URL and the `{name}` placeholder. Keeping the original `1.250,50 €` is acceptable; `1,250,50 €` is not a correct conversion.

## Review, testing and exam: English to German

Source: [translation-context-en.txt](translation-context-en.txt)

> Der Entwurf ist zur Prüfung durch das Team bereit. Die Software ist bereit zum Testen. Die Studentin oder der Student ist bereit für die Prüfung. Rechnung INV-2042: $1,250.50; Kontakt: https://example.invalid/info; Hallo {name}.

- [ ] Keep the three distinct meanings: document review, software testing and an exam. The source does not specify the student's gender.
- [ ] Preserve the invoice identifier, the value and currency, the URL and the `{name}` placeholder. Keeping the original `$1,250.50` is acceptable; do not silently change its value.

Review fluency and other errors too. Passing these checks alone does not establish that the translation is suitable for a customer.
