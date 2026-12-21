# Research and attribution

This collection grew out of [Jyn's essay on open-source design work](https://jyn.dev/open-source-is-about-interface-design/). A recurring question is how much a contributor must know to make a safe change. Jyn's [session-history example](https://jyn.dev/open-source-is-about-interface-design/#llms-are-not-lazy) informs [Problem Framing](../skills/problem-framing/SKILL.md). The [colliding backups account](https://github.com/jyn514/dotfiles/blob/dev/skills/holistic-writing/references/reading-examples.md#an-investigation-handoff) informs [Explaining Software](../skills/explaining-software/SKILL.md).

The skills use constructed examples and simplified adaptations to teach a decision. A real issue can motivate an example without establishing a universal rule. The links below identify the source of a case or the work behind a distinction. External publications and upstream projects remain under their own terms. The [MIT license](../LICENSE) covers this project's original material.

## Engineering judgment

- [Robert Haas on contributing to PostgreSQL](https://rhaas.blogspot.com/2024/05/hacking-on-postgresql-is-really-hard.html) and [Sandi Metz on the wrong abstraction](https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction) motivate looking beyond initial implementation cost.
- [Amazon on fallback](https://aws.amazon.com/builders-library/avoiding-fallback-in-distributed-systems/), [retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) and [idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) inform cases about interacting responsibilities, repeated work and duplicate intent.
- [Google AIP-180](https://google.aip.dev/180) motivates the pagination example. [RFC 6709](https://www.rfc-editor.org/rfc/rfc6709.html) discusses designing protocol extension points.
- The [Government Digital Service date-entry study](https://designnotes.blog.gov.uk/2013/12/05/asking-for-a-date-of-birth/) motivates choosing a control based on the task the user performs.

## Human comprehension

- [Sillito, Murphy and De Volder](https://www.cs.ubc.ca/~murphy/papers/other/asking-answering-fse06.pdf) studied questions developers ask during change tasks. [Letovsky and Soloway](https://www.cs.kent.edu/~jmaletic/cs69995-PC/papers/letovsky-1986-software.pdf) motivated the undo-counter illustration.
- [Alexis King on parsing](https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/), [the follow-up on names](https://lexi-lambda.github.io/blog/2020/11/01/names-are-not-type-safety/) and [Abseil on sentinel values](https://abseil.io/tips/171) inform the distinction between representing and enforcing a guarantee.
- The [Go Reader contract](https://pkg.go.dev/io#Reader), [Go binary search](https://go.dev/src/sort/search.go) and [CPython's cache implementation](https://github.com/python/cpython/blob/3.13/Lib/functools.py#L559-L579) inform examples about partial results, search invariants and keeping a value alive during cache eviction.
- The explicit flush example combines [Django ticket 32094](https://code.djangoproject.com/ticket/32094), [the repair](https://github.com/django/django/pull/13516) and [an analysis of a candidate fix](https://arxiv.org/html/2611.22835v1#S4.SS3).

## Independent criticism

- [AgentTrust's invoice specification](https://github.com/higorasilverio/agenttrust/blob/main/challenges/billing-calculator/SPEC.vague.md) and [adjudication](https://github.com/higorasilverio/agenttrust/blob/main/challenges/billing-calculator/hidden/vague-judgment.json) motivate the rounding example. [Apache Commons Lang LANG-786](https://issues.apache.org/jira/browse/LANG-786) motivates the character-sequence comparison.
- [EvalPlus](https://arxiv.org/pdf/2305.01210#page=2), [John Hughes on QuickCheck](https://www.cs.tufts.edu/~nr/cs257/archive/john-hughes/quviq-testing.pdf), [pandas issue 50650](https://github.com/pandas-dev/pandas/issues/50650) and [a SQLite reproduction](https://sqlite.org/forum/info/4c490f2150a8ba733526ac54ab7e08095f8cfe5e80b23ee45058b866cb75b3bf) inform the intersection, circular queue, string operation and query reduction examples.
- [The Go loop variable example](https://go.dev/wiki/LoopvarExperiment#what-is-the-problem-this-solves), [jsoup's formatting check](https://github.com/jhy/jsoup/commit/a349582236a7e69ce341f3b4ee913cb8cd19b955) and [Django's locking notes](https://docs.djangoproject.com/en/5.2/ref/models/querysets/#select-for-update) motivate checks for misleading test results.
- [Rain's nextest account](https://sunshowers.io/posts/nextest-install-scripts/), [Django ticket 30399](https://code.djangoproject.com/ticket/30399), [uv issue 8200](https://github.com/astral-sh/uv/issues/8200), [cargo-contract review 1213](https://github.com/use-ink/cargo-contract/pull/1213), and the [cattrs](https://deepswe.datacurve.ai/data/v1.1/tasks/cattrs-partial-structuring-recovery) and [FastAPI](https://deepswe.datacurve.ai/data/v1.1/tasks/fastapi-implicit-head-options) tasks inform cases about defaults, downstream interpretation, packaging, library ownership and inherited settings.
- [Sentry's chart alert discussion](https://github.com/getsentry/sentry/pull/105249#discussion_r2631979974), [the OpenHands import review](https://github.com/OpenHands/OpenHands/pull/5493#discussion_r1892559719), [Clippy issue 16875](https://github.com/rust-lang/rust-clippy/issues/16875) and [React's effect cleanup guide](https://react.dev/learn/synchronizing-with-effects) illustrate why the accuracy of a finding and the suitability of a remedy require separate judgments.

Further sources appear beside the relevant [skill examples](../README.md#engineering-collection). These sources motivate the guidance. They do not measure its effect on a particular model.

## Perceptual grouping

The [grouping comparisons](../skills/perceptual-grouping/references/visual-comparisons.md) use original drawings and constructed software tasks. [Wagemans et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3482144/) review perceptual organization. [Palmer's common region study](https://pubmed.ncbi.nlm.nih.gov/1516361/) motivates holding dot positions fixed while adding enclosures. [Kubovy and van den Berg](https://pubmed.ncbi.nlm.nih.gov/18211188/) examine interacting proximity and similarity cues in regular patterns.

[Brumby and Zhuang](https://discovery.ucl.ac.uk/id/eprint/1499240/) found that visual grouping could hinder known-item search when menu items were organized randomly. Check the underlying meaning before reinforcing a group. [Scottish Government form spacing guidance](https://designsystem.gov.scot/guidance/forms/form-spacing) illustrates the association between labels and fields. The fixed gap budget in our specimen is a teaching control, not a prescribed scale.

## Visual organization

[Guided Search 6.0](https://pmc.ncbi.nlm.nih.gov/articles/PMC8965574/) and [Rosenholtz and colleagues on clutter](https://pubmed.ncbi.nlm.nih.gov/18217832/) inform the distinction between salience, a search goal and competing information. [Fluent layout guidance](https://fluent2.microsoft.design/layout) and [Android canonical layouts](https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts) offer examples of allocating space to a task.

[Dyson and Kipping](https://journals.uc.edu/index.php/vl/article/view/5671) distinguish reading performance from preference. [Font adjustment](https://www.w3.org/TR/css-fonts-4/#font-size-adjust-prop), [tabular figures](https://learn.microsoft.com/typography/opentype/spec/features_pt#tag-tnum) and [line boxes](https://www.w3.org/TR/CSS2/visudet.html#leading) help explain why nominally equal settings can yield different visible results.

Consider [translation and text length](https://www.w3.org/International/articles/article-text-size.en) alongside the relevant web requirements for [text resizing](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html), [reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html), [text spacing](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html) and [target size](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html). The [constructed comparisons](../authoring/ui/README.md) illustrate decisions. Their dimensions are local examples and their screenshots provide no measurements of human performance.

## Information and Meaning

[Furnas and colleagues](https://zhang.ist.psu.edu/teaching/504/readings/Furnas.pdf) examine variation in the terms people supply. Spontaneous naming and recognizing a visible label are different tasks. [Miller and Remington](https://facweb.cdm.depaul.edu/cmiller/hci2004.pdf) relate navigation depth to ambiguity. [Katz and Byrne](https://chil.rice.edu/research/pdf/KatzByrne03.pdf) examine search and browsing. The [Department for Education example](https://design-histories.education.gov.uk/deliver-good-services/using-a-card-sort-to-understand-how-users-group-information) illustrates categories and contextual routes.

[GOV.UK’s button experiments](https://insidegovuk.blog.gov.uk/2016/08/23/absolutely-fabulous-testing/) illustrate why interpreting clicks requires knowing the intended result. W3C guidance on [text reuse](https://www.w3.org/International/articles/text-reuse/) and [composite messages](https://www.w3.org/International/articles/composite-messages/index.en.html) informs the translation cases. The [shared boards](../authoring/ui/information-and-meaning.md) and exercises are original teaching examples. They supply no participant results.

## Visual expression

[Adelson’s checker shadow](https://persci.mit.edu/gallery/checkershadow/) and [Schloss and Palmer on figure and ground](https://palmerlab.berkeley.edu/pdf/Schloss%26Palmer%282011%29.pdf) motivate examining neighboring colors. Distinguish the [color and emotion literature](https://link.springer.com/article/10.3758/s13423-024-02615-z) from a prediction about one product. See [CSS Color 4](https://www.w3.org/TR/css-color-4/) for conversion and interpolation, [compositing](https://www.w3.org/TR/compositing-1/), [relative luminance](https://www.w3.org/TR/WCAG22/#dfn-relative-luminance), [text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), [non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) and [use of color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) for the corresponding web checks.

[Fluent elevation](https://fluent2.microsoft.design/elevation), [Mica](https://learn.microsoft.com/en-us/windows/apps/design/style/mica), [Acrylic](https://learn.microsoft.com/en-us/windows/apps/design/style/acrylic) and [Apple’s material guidance](https://developer.apple.com/videos/play/wwdc2025/219/) illustrate platform-specific decisions. [GNOME interface symbols](https://developer.gnome.org/hig/guidelines/ui-icons.html) and [application icons](https://developer.gnome.org/hig/guidelines/app-icons) serve different contexts. [Mozilla’s identity work](https://blog.mozilla.org/opendesign/firefox-the-evolution-of-a-brand/) illustrates a visual idea extended across assets.

The [visual studies](../authoring/ui/visual-expression.md) use original fictional products, hand-authored vector geometry and synthetic data. Relay reuses the earlier headland illustration. These studies make no claim of native conformance or participant preference.

## Interaction and product behavior

[Norman on signifiers](https://jnd.org/signifiers-not-affordances/), [Vermeulen and colleagues on feedforward](https://jovermeulen.com/Research/FeedforwardCHI2013) and [Hutchins, Hollan and Norman on direct manipulation](https://hci.ucsd.edu/hollan/direct-manip.pdf) inform the distinction between finding an action and predicting its effect. [Sellen and colleagues](https://www.billbuxton.com/ModeErrorsHCI.pdf) explore mode errors. Compare [W3C guidance on keyboard interaction](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/) with the conventions of the target environment.

[Progress perception](https://chrisharrison.net/projects/progressbars/ProgBarHarrison.pdf) and [concurrent requests](https://reactrouter.com/explanation/concurrency) raise different questions about what people perceive and what the authority actually committed. [Microsoft on Stop and Cancel](https://learn.microsoft.com/en-us/windows/win32/uxguide/progress-bars) and [Prakash and Knister on collaborative undo](https://web.eecs.umich.edu/~aprakash/papers/prakash-knister-cscw92.pdf) motivate the recovery examples.

The [local exercises](../authoring/ui/interaction.md) use invented data and explicit simulated contracts. They demonstrate possible discrepancies. They supply no evidence of a defect in a shipping product.

## Platform and implementation

The [platform references](../skills/platform-conventions/SKILL.md) link the relevant native and browser guidance at the decision. [W3C on status messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html), [involving users](https://www.w3.org/WAI/test-evaluate/involving-users/), [WCAG2ICT](https://www.w3.org/TR/wcag2ict/) and [Bringing Things Closer](https://pubmed.ncbi.nlm.nih.gov/35224455/) inform the accessible task examples. [Compose merging and clearing](https://developer.android.com/develop/ui/compose/accessibility/merging-clearing) illustrates the consequences of changing semantic boundaries. The examples distinguish browser evidence from use with actual assistive technology.

[GOV.UK contribution criteria](https://design-system.service.gov.uk/community/contribution-criteria/), [Lamine and Cheng](https://arxiv.org/abs/2205.10713), [GitHub on component composition](https://github.blog/engineering/user-experience/design-system-annotations-part-1-how-accessibility-gets-left-out-of-components/) and [the token format](https://www.designtokens.org/tr/2025.10/format/) supply different perspectives on reuse and evolution. The [maintenance exercise](../skills/design-systems/references/specimens.md#maintain-the-same-feature) uses fictional requirements and original implementations. It compares consequences without measuring contributor productivity.

## Independent UI criticism

Several worked examples are adapted from public records. Names of individuals are omitted and the interfaces shown are redrawn or invented.

| Example | Record | What was taken from it |
| --- | --- | --- |
| [A pale Delete button](../skills/visual-review/references/examples.md#a-pale-delete-button) | [Modrinth](https://github.com/modrinth/code/issues/4423), [Zedis](https://github.com/vicanso/zedis/issues/162), [Krypton Toolkit](https://github.com/Krypton-Suite/Standard-Toolkit/issues/1806) | Working commands drawn as unavailable, and one report that could not be reproduced |
| [Two tabs and no answer](../skills/visual-review/references/specimens.md#two-tabs-and-no-answer) | [Daring Fireball on Safari 15](https://daringfireball.net/2021/10/the_tragedy_of_safari_15_quote_unquote_tabs) | The objection that two tabs remove the comparison. It is one writer's critique. |
| [The address that kept its old name](../skills/accessibility-review/references/examples.md#the-address-that-kept-its-old-name) | [Thunderbird 1671261](https://bugzilla.mozilla.org/show_bug.cgi?id=1671261) | A stale accessible name after editing |
| [An invalid attribute that helped](../skills/accessibility-review/references/examples.md#an-invalid-attribute-that-helped) | [govuk-frontend 979](https://github.com/alphagov/govuk-frontend/issues/979) and the [2021 update](https://accessibility.blog.gov.uk/2021/09/21/an-update-on-the-accessibility-of-conditionally-revealed-questions/) | How a correct tool report led to a different finding |
| [An audit and fourteen colleagues](../skills/accessibility-review/references/examples.md#an-audit-and-fourteen-colleagues) | [Crown Prosecution Service, 2018](https://accessibility.blog.gov.uk/2018/03/20/why-accessibility-testing-with-real-users-is-so-important/) | What sessions added to a specialist audit |
| [The last message in the stack](../skills/accessibility-review/references/examples.md#the-last-message-in-the-stack) | [React Spectrum 6223](https://github.com/adobe/react-spectrum/pull/6223) | Focus lost for one position in a list |
| [A fault in the browser](../skills/accessibility-review/references/examples.md#a-fault-in-the-browser) | [GOV.UK Elements, 2018](https://accessibility.blog.gov.uk/2018/02/28/how-weve-made-gov-uk-elements-even-more-accessible/) | The division of 38 issues and the title workaround |

Four studies inform how much weight a single review can carry.

- [Hertzum, Molich and Jacobsen, 2014](https://ideas.repec.org/a/taf/tbitxx/v33y2014i2p144-162.html) compared professionals analyzing the same usability sessions. Only the abstract was read.
- [Brajnik, Yesilada and Harper, 2010](https://avesis.metu.edu.tr/yayin/ad5ce303-2d6e-4dd6-883e-1828e4bfda34/testability-and-validity-of-wcag-2-0-the-expertise-effect) and their [2012 follow-up](https://avesis.ncc.metu.edu.tr/yayin/0ef09ca9-9005-4b5b-aaf9-e59e35926fc3/is-accessibility-conformance-an-elusive-property-a-study-of-validity-and-reliability-of-wcag-2-0) measured agreement on WCAG 2.0 criteria across four pages. Only the abstracts were read.
- [Power, Freire, Petrie and Swallow, 2012](https://www.doi.org/10.1145/2207676.2207736) compared problems met by blind participants with WCAG. The counts come from the paper. A [W3C working group review](https://www.w3.org/WAI/GL/wiki/Review:_Guidelines_are_only_half_of_the_story) argues that some of those problems concern usability in general.

They examined people, older guidelines and particular pages. None of them measured a model or these skills. [CritiqueKit](https://d.ucsd.edu/srk/papers/2018/CritiqueKit-CHI2018.pdf) supplied the description of feedback as specific, actionable and justified.

[Playwright's notes on visual comparisons](https://playwright.dev/docs/test-snapshots) describe how rendering varies between environments and how tolerances affect a count of changed pixels. The [boarding study](../skills/visual-review/references/specimens.md#two-differences) adds a case where the smaller count has the larger consequence.

W3C guidance on [selecting evaluation tools](https://www.w3.org/WAI/test-evaluate/tools/selecting/), [evaluating a whole site](https://www.w3.org/WAI/test-evaluate/conformance/wcag-em/) and [conformance](https://www.w3.org/WAI/WCAG22/Understanding/conformance.html) informs the limits placed on a claim. In a 2017 exercise the [UK Government Digital Service](https://accessibility.blog.gov.uk/2017/02/24/what-we-found-when-we-tested-tools-on-the-worlds-least-accessible-webpage/) built a page with 143 deliberate barriers. Ten automated tools together missed 42 of them. That describes one constructed page and the tools of that time.

The [review studies](../authoring/ui/review.md) use original fictional products with deliberate faults. They supply no evidence about how well a person or model reviews.

### Trials of the review skills

In December 2026 fresh agents of one model reviewed unseen fictional products, with and without a skill. Each trial used the same task and model for both groups, a key written before any run and a grader who did not know which reviews had the skill. The products and the skills had the same author, and each group had three or four runs.

| Trial | Result |
| --- | --- |
| Visual review of a weekly calendar against an approved design | Every review found all four faults, attributed both design flaws correctly and flagged no harmless difference. The task was too easy to show an effect, so a harder one followed. |
| An earlier, longer interaction review of a reservation page | 27 of 32 planted faults found with the skill and 26 without. No consistent difference. |
| This interaction review on a notice page | All found the faults its checks target. Elsewhere 17 of 24 with the skill and 17.5 without. False or too-broad claims that something works: 3 with the skill, 10 without. |
| Visual review of a kitchen order screen with no approved design | Planted faults found: 29 of 32 with the skill and 25.5 without, the gap coming from the selected row, the dark appearance and long similar names. Every review with the skill said what it had not examined; none without it did. Neither group flagged a harmless feature. Cost was about the same. |
| Accessibility review of a clinic booking form | Every review found all eight faults. WCAG criteria cited for the wrong fault: none with the skill, 13 without, with 3 or 4 in every review without it. False claims that something works: 0 with the skill, 3 without. The skill used about 10% more tokens and half as long again. |

The longer interaction review was replaced by this one because only the short version showed any effect. Every agent in the notice-page trial missed that messages over 160 characters were stored and sent cut short. No check was added for it, because none has been tested. Only the harder visual trial showed a skill raising the number of faults found; elsewhere that number was at or near the maximum for both groups, and the measured effects were on the accuracy of what reviews claimed. Three of its faults test what Visual Review teaches, so a product drawn by someone else would show whether that gain holds. Visual Review and Accessibility Review were kept in full because both measurably helped. Whether shorter versions would keep that has not been tested.

### Trials of design and build skills

Fresh agents of one model then built three fictional pages from a brief, three with a skill and three without, and a grader who did not know which pages had the skill operated and measured them against a key written before any run.

| Skill and page | Result |
| --- | --- |
| Perceptual Grouping, a courier run sheet | Every page met all eight points: each note, warning and action stayed with its stop and the whole run fitted the tablet. Every builder chose one bordered card per stop. |
| Adaptive Layout, a German helpdesk inbox | Every page kept the open ticket and draft across sizes and avoided horizontal scrolling. Two points were partly missed with the skill and one without. The one page with no problem had the skill; three runs cannot separate that from chance. |
| Feedback and Progress, notes saved to an unreliable server | Every page met all eight points: saves were sent one at a time, so a late reply never left older text stored, and a failed create never left a silent duplicate. The pages without the skill each had a status message that was briefly or partly wrong; those with it had one minor slip between them. |

Each brief named the conditions the key tested, such as replies arriving out of order or text at 200%, so careful builders handled them without help. These trials show no harm and no measurable gain in what was built.

The inbox and notes page were then built again from briefs that named only the task, against the same keys, and for the notes page from a server file without the comment describing its network.

| Skill and page | Result |
| --- | --- |
| Adaptive Layout, the inbox from a plain request | 21 of 21 points with the skill and 19 without. Every page with the skill scaled with a doubled text size; none without it did, two because their text was fixed in pixels and one because its message thread shrank to a strip 40 to 68 pixels tall. One page without the skill dropped a reply draft when another ticket was opened. |
| Feedback and Progress, the notes page from a plain request | 23.5 of 24 points with the skill and 23 without. Every builder serialised saves and checked before recreating a note, unprompted. Each group had one page that could leave the wrong result: a live Create button that made a silent duplicate with the skill, and a disabled Save button that left older text stored without it. While a save was pending, every page with the skill said newer edits would follow; none without it did. |

Across these trials the skills changed what was built only when the brief left a condition unstated, and most clearly for text enlargement. Where both groups built the same protections, the skill made the page's own statements more accurate.
