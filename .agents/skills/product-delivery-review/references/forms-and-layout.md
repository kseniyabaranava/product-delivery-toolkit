# Form, error, and design verification

Use for a form, onboarding step, or implemented screen that needs review against an accepted design. Record the approved mockup version, target viewport, state and test data. Report an ambiguity when the mockup omits meaningful behavior or a state.

## Form and recovery

- **Use the data contract.** For each field identify type, format, allowed values and length. Cover required or optional empty values, representative valid and invalid values, and meaningful boundaries. Record how the app handles whitespace, pasted data and toggle-dependent fields when applicable. [Rusau on forms and boundary examples](https://www.youtube.com/watch?v=ZCdw3Js887E&t=325s)
- **Distinguish validation and feedback.** Verify that a field error explains the issue and the action to recover. On an authorized test fixture, verify the server rejects an invalid submission independently of browser validation. Check whether valid input is preserved, keyboard focus can reach the error, and correction clears the error and enables the intended action. [Client and server validation](https://www.youtube.com/watch?v=ZCdw3Js887E&t=142s) · [WCAG error identification](https://www.w3.org/TR/WCAG22/#error-identification)
- **Check the end of the interaction.** Run the same task through ready, submitting, successful, invalid and recoverable failure states where those are defined. For repeat submit or a delayed response, verify effects and status messages under the agreed contract. Record whether the correct artifact exists or the user completed the actual task.

## Compare the implementation with the mockup

Compare the same screen, viewport, state, locale and representative content. Check geometry, hierarchy, labels, contrast and wrapping, plus focus and responsive behavior where relevant. Use Elements and computed styles to isolate the cause of an observed difference. For differences that only affect narrow screens, long labels or one state, name that exact condition in the report. [Rusau on HTML/CSS and inspector use](https://www.youtube.com/watch?v=IOk-S5h8rpc&t=945s) · [Rusau on DevTools](https://www.youtube.com/watch?v=a3vRm9neKhs)

**Example handoff.** On a narrow viewport the import form loses its error for a missing SKU column after a retry. Record the affected state, rejected request, approved error placement, observed focus and whether the correct report remained unchanged. Ask for clarification if the design does not specify the state. Provide a sanitized reproduction and a targeted retest.
