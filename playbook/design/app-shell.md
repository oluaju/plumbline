# App shell: phone frame, navigation, density and states

For phone apps and web apps that should feel like real apps: the frame every screen sits in, the navigation, how much goes on a screen, and the states that let a whole journey be walked. Read it at `roles/design.md` step 5 for any app screen, and run its review (section 5) before the gate.

## 1. One shell, reused on every screen

**The rule:** every screen sits in the same frame, with the same safe areas and insets. Screens never look like boxes floating on grey.

- **Safe areas.** Keep content clear of the notch, the rounded corners and the home indicator. On the web, opt in with `<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">`, then pad with `env(safe-area-inset-top)` and its siblings. Once you opt in you own every edge, not only the bottom.
- **One set of inset tokens,** used by every fixed or edge part. No part types `env(...)` directly.
- **Full-height parts choose a viewport unit on purpose:** `100svh` fits with the browser bars showing (the safe default), `100dvh` follows the bars as they move.
- **Layout follows the window, not the device.** Width classes: compact under 600 px, medium 600 to 839, expanded 840 and up. A phone on its side is compact height.
- **Mockups:** draw the phone screen at its real size (390 x 844 is a good default) with a real status bar and home indicator, and the same frame on every screen of the flow.

```css
:root {
  --inset-top: env(safe-area-inset-top, 0px);
  --inset-bottom: env(safe-area-inset-bottom, 0px);
  --inset-x: max(16px, env(safe-area-inset-left, 0px));
  --bar-h: 64px;
}
.app { box-sizing: border-box; min-height: 100svh; padding: var(--inset-top) var(--inset-x) calc(var(--bar-h) + var(--inset-bottom)); }
```

## 2. Bottom navigation

**The rule:** one pattern, chosen once, with the same places in the same order on every screen.

- **Three to five top places** of equal weight. More than five means the structure needs work, not a bigger bar.
- **Always labelled.** Icons alone are guessed wrong.
- **Places, not actions.** "Home", "Search", "Profile" are places; "New post" is an action and belongs on the screen.
- **Pick one style and keep it:** a full-width bar, an icon rail (medium width and up), or a floating bar. Do not invent a new one for a new screen.
- **Long pages:** the bar stays put while scrolling (hiding it on scroll moves things on their own and hides the way out). The last line of content scrolls fully above the bar.
- **Focus is never hidden by the bar.** Set `scroll-padding-bottom` to the bar's height plus the inset, so a focused field never sits under it.
- **One current place,** marked in more than colour (`aria-current="page"` and a visible mark).
- **Targets 44 px or more,** with space between them.
- **Medium width and up:** the bar becomes a side rail; the places, labels and order stay the same.

```css
html { scroll-padding-bottom: calc(var(--bar-h) + var(--inset-bottom) + 16px); }
.tabbar { box-sizing: border-box; position: fixed; inset: auto 0 0 0; padding-bottom: var(--inset-bottom); height: calc(var(--bar-h) + var(--inset-bottom)); }
```

## 3. Scroll and content density

**The rule:** density stays calm as content grows. Spreading content thin costs as much as cramming it.

- **Scroll one way.** Up and down only, at 320 px wide, except parts that truly need two directions (a data table), and the page around them still reflows.
- **One scroll region per screen.** No scrolling box inside a scrolling page, except a sideways strip or a wide table that clearly shows it continues.
- **Columns by width class:** one column at compact width, two at medium, up to three or four at expanded. Never squeeze a desktop grid onto a phone.
- **Set limits and keep them:** the page's two stacking gaps (`consistency.md` section 2), a fixed list row height, a maximum line length.
- **Related facts stay in one view.** Do not split what people compare across screens or tabs.
- **Big visuals only when they carry information.** A huge illustration that pushes the first useful thing below the fold costs a scroll on every visit.
- **Long lists:** group with headings, show counts, and offer search or filter past about 20 items. Design and check any list that can grow at 100 rows.

**Data screens.** For screens people read to compare or check figures: tables, lists of records, dashboards, charts. Skip this on other pages.

- **Facts go in columns.** One fact to a column with a heading, one line to a row, nothing wrapped. Do not join facts with dots or commas.
- **Too wide for the screen?** The table scrolls sideways in its own box with the first column fixed. Never drop a column without saying so.
- **Show both directions** of a risk or a change where both matter: what a rise does as well as a fall.
- **Charts** have axes that can be read, with units, and no blank space left unexplained. A gap in the data says it is a gap.
- **Charts at phone width** fit the screen, or scroll sideways in their own box with a visible sign that they go on, such as a bar cut off at the edge. Nothing is cut off without that sign.
- **Controls stay in place** when the data under them changes.

**Dashboards.** A dashboard is a screen someone opens to learn where things stand and what to do next. The data screen rules above hold, and so do these:

- **Open with the answer.** Above the first chart, one plain sentence says where things stand and what needs attention. When nothing does, the sentence says so.
- **Every alert has its cause and one action** that leads to the fix, listed worst first. Good news is never listed under "needs attention".
- **Every big number says what it is out of and its period,** and carries a comparison (a target, last period or an average) when a real one exists. Never invent a comparison to fill the space. Two measures with different bases do not share one card as if they were the same.
- **Exceptions first, then the full list.** Show the items that need attention, then one link to the full list that shows its count. The count says what is not shown, so nothing is dropped without saying so.
- **One source, one today.** Each number comes from one source, and every card and screen uses the same "today" and time zone. The same total, percentage or status reads the same everywhere. If two figures really count different things, their labels say so.
- **Status colours mark status only,** never a category, and always with a word or shape as well (`consistency.md` section 4). Categories use other colours.

## 4. Flow states from the same parts

**The rule:** every screen has its empty, loading, error and success versions, built from the same parts as the normal screen, so a whole journey can be walked from first open to done.

| State | When | What it shows |
|---|---|---|
| Empty | loading finished and there is nothing | what this area is for, and one action to fill it |
| Loading | waiting | the real layout as a static skeleton (`interaction.md` section 4) |
| Error | something failed | what failed in plain words, whether the person's work is kept, and one way to try again |
| Success | something finished | a short, still confirmation in place ("Saved"), then back to work |

- **Empty never shows while loading or after an error.** Three different states, three different messages. The same holds for a single figure: none, zero, not loaded yet and could not be read each look different. A failed read never shows as zero or as all clear.
- **Errors sit near where they happened,** keep what the person typed, use no codes, no blame, no "Oops", and never rely on colour alone.
- **The same parts:** the skeleton uses the real card shapes; the empty state sits in the same card; the error uses the page's one notice style.
- **Walk the journey.** For each flow in the brief (sign up, first use, the main task), list every screen and its four states in a table, and draw or build each one. A state with no screen is a gap the gate fails.

## 5. Prototype review pass

Run before anything leaves the machine, at 375 and 390 wide (and 1440 for web apps). Each line is yes or no, and an agent can check it from the code, the page or a screenshot.

1. Every screen sits in the same shell, with no screen drawn as a separate box with its own scroll.
2. Every fixed or edge part takes its insets from the shared tokens.
3. Scrolled to the end, the last line of content is fully above the bottom bar.
4. Tabbing through the page, no focused element is hidden behind the bar.
5. The bar has the same labelled places in the same order on every screen, with one current place.
6. Every target is 44 px or more.
7. At 320 wide, the page scrolls only up and down (tables excepted).
8. Stacked items use only the two gap tokens named in the brief (sections, cards); nothing has drifted.
9. Each screen in the flow has its empty, loading, error and success versions, built from the same parts.
10. Loading keeps every part in its place: nothing moves when content arrives.
11. Every error says what failed and what is kept, in plain words, with one way to try again.
12. No generic copy (`tools/scan.py` shows no placeholder or hype flags left unexplained) and no template tells (`CHECKS.md` section 3).
13. Nothing moves on its own except a loading indicator while something is loading (which stops under reduced motion): no count-ups, no loops or shimmer past five seconds, no bar that hides on scroll.

## Sources

Read on 6 Dec 2026 and summarised here in our own words.
- MDN, `env()` and safe areas: https://developer.mozilla.org/en-US/docs/Web/CSS/env
- Apple Human Interface Guidelines, Layout and Tab bars: https://developer.apple.com/design/human-interface-guidelines/layout, https://developer.apple.com/design/human-interface-guidelines/tab-bars
- web.dev, large, small and dynamic viewport units: https://web.dev/blog/viewport-units
- Android Developers, window size classes and navigation bar: https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes, https://developer.android.com/develop/ui/compose/components/navigation-bar
- Material 3, navigation bar and rail: https://m3.material.io/components/navigation-bar/guidelines, https://m3.material.io/components/navigation-rail/guidelines
- Nielsen Norman Group: mobile navigation patterns, content dispersion, empty states, skeleton screens, error messages: https://www.nngroup.com/articles/
- WCAG 2.2: 2.4.11 Focus Not Obscured, 2.5.8 Target Size, 1.4.10 Reflow: https://www.w3.org/WAI/WCAG22/Understanding/
- Shopify Polaris, empty state: https://shopify.dev/docs/api/app-home/patterns/compositions/empty-state
- GOV.UK Design System, validation and problem pages: https://design-system.service.gov.uk/patterns/
