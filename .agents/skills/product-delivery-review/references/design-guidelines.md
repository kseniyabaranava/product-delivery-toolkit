# UX/UI design references

Use a platform guide for expected interaction and a design system for component patterns. Start with the project's approved design, user task, platform and accessibility needs.

- [Design Books](https://design-books.com/) is a reading catalog. For interaction start with Don Norman's *The Design of Everyday Things*. For usability use Steve Krug's *Don't Make Me Think*. For reusable patterns use Alla Kholmatova's *Design Systems*.
- [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/) for Apple interfaces. Check platform navigation, type scaling, controls and interaction.
- [Material Design 3](https://m3.material.io/) for Material-based products. Check component states, hierarchy, tokens and responsive behavior.
- [GOV.UK Design System](https://design-system.service.gov.uk/) for well-documented web forms, validation and error recovery patterns. Adapt patterns to the product's audience.
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) for applicable web accessibility criteria. Inspect keyboard navigation, visible focus, contrast and whether information survives without color.

For each key flow, review first use, empty state, loading, success and failure with recovery. Compare the rendered result at representative viewports. For dashboards, check labels, units, gaps, non-color cues, and the visibility of the active data source. Record the approved reference, concrete defect, and how to verify the fix.

## Put the reading into practice

- **Recognize the action and understand what changed.** Norman's revised edition preface and chapter outline point to discoverability, feedback and error recovery in chapters 4–5. In a review, ask someone to identify the available action before clicking, then describe what happened and whether there is anything left to do. Test a failure where a user would reasonably click again. Check that the product explains the pending operation or supports a safe retry. [Norman's preface](https://jnd.org/preface-design-of-everyday-things-revised-edition/)
- **Observe hesitation.** Krug's chapter 1 excerpt frames usability as reducing the interpretation a visitor has to do. Give the user a goal in their own words. Record where they hesitate, confuse two controls or ask whether the action worked. Retest the revised labels on the same task and capture the outcome. [Krug's chapter 1 preview](https://www.oreilly.com/library/view/dont-make-me/0321344758/ch01.html)
- **Write a principle that settles a real decision.** Kholmatova's chapter 2 covers principles grounded in the product, practical enough to apply, and clear about trade-offs. Write the principle as a choice the team can make, add a reference example, and say which priority wins when the choice is difficult. For a report, if a compact chart obscures units or dates, shorten the display window or provide a wider view. Verify the approved choice with realistic content and record it alongside the design. [Kholmatova, Design Systems, chapter 2](https://www.smashingmagazine.com/provide/design-systems-chapter-2.pdf)

## UX discovery and interaction review

1. **Understand the task.** Identify the user, starting context, expected outcome and how to observe it. Record evidence and assumptions separately. If the task is unclear, compare two plausible flows on the same user scenario before polishing either. [Design Council](https://www.designcouncil.org.uk/resources/framework-for-innovation)
2. **Walk through the actual flow.** At each step ask what the user sees, what action is available and what confirms the result. Inspect progress, empty states, retries and recovery. Prefer recognition through visible options and plain language. Prevent avoidable errors and preserve entered values when recovery is possible. [NN/G heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) · [GOV.UK error summary](https://design-system.service.gov.uk/components/error-summary/)
3. **Observe a first-time attempt when feasible.** Give the user a task in their own terms, without supplying control names. Note the first hesitation, wrong turn or request for help. Record whether the task actually reached the intended outcome. Distinguish observed behavior from an expert prediction.

## Visual design review

- **Hierarchy and scale.** Check whether the first thing the user notices answers the most important question on the screen. Compare the weight of the primary action, current status, headings and supporting content.
- **Composition.** Compare alignment, grouping and whitespace at narrow and wide sizes. Related controls and labels should read as one unit. Inspect long labels, dense data and translations where relevant.
- **Typography, color and imagery.** Give each text style a clear role. Check wrapping and truncation with realistic content. Use color deliberately and pair it with text, shape or position when it encodes meaning. Ensure imagery has a purpose and verify cropping.
- **Component consistency.** Choose the applicable platform reference and reuse established components. Inspect focus, hover, selected, disabled, busy and error states where relevant. Check changes against the latest approved visual reference.
- **Accessibility evidence.** For web flows, manually check keyboard navigation, focus visibility and order, accessible names, contrast, zoom or reflow, and target sizes as applicable. Record automated results separately from manual checks and specify the relevant WCAG criteria. [NN/G visual design principles](https://www.nngroup.com/articles/principles-visual-design/) · [W3C WCAG 2.2 guidance](https://www.w3.org/WAI/WCAG22/Understanding/)

## Check the active surface

| Surface | Try | Pass signal |
| --- | --- | --- |
| First-run form | Start from an empty account or safe fixture. Submit with a missing required field and recover. | The instructions identify the next action. Validation points to the specific field and preserves valid input. |
| Report table | Refresh with a known dataset, long labels and empty cells. Compare to the approved layout. | Headers, column order, units and user-controlled widths survive refresh according to the agreed contract. |
| Chart | Apply the same range to complete data and to data with gaps. Inspect axis limits, dates, smoothing and source labels. | The chart shows the intended window, zero remains distinguishable from a gap and smoothing respects meaningful bounds. The table offers the values in a readable form. |
| Native Apple app | Run through the main task at a larger text size and in light and dark appearances. Include an accessibility pass appropriate to the app. | Navigation and status remain understandable. Text and controls stay usable without relying on fixed type sizes or color alone. [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/) |

## What a review returns

For each finding record screen and state, user task, observed issue, consequence, proposed change and one way to verify it. Distinguish task blockers, accessibility defects and visual refinements. Record which screens and viewport sizes were rendered and which checks remain unverified.

Synthetic example: an import shows a green badge and a progress indicator. Add a visible distinction between "upload received", "import running" and "report ready". Verify keyboard access, progress announcements as applicable, and recovery from an error. On the report inspect units, readable dates, gaps and the active data source. Compare before and after a refresh, including user-edited layout where supported.
