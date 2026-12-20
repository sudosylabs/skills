# Accessibility Review · worked examples

- [The address that kept its old name](#the-address-that-kept-its-old-name)
- [An invalid attribute that helped](#an-invalid-attribute-that-helped)
- [An audit and fourteen colleagues](#an-audit-and-fourteen-colleagues)
- [A link that meets the criterion](#a-link-that-meets-the-criterion)
- [The last message in the stack](#the-last-message-in-the-stack)
- [A silenced report](#a-silenced-report)
- [A warning about contrast](#a-warning-about-contrast)
- [A fault in the browser](#a-fault-in-the-browser)
- [Two auditors](#two-auditors)
- [A check that does not apply](#a-check-that-does-not-apply)
- [A claim that outgrew its evidence](#a-claim-that-outgrew-its-evidence)

## The address that kept its old name

Someone addresses a message, notices a typing mistake and corrects it. The screen shows the new address. A reviewer sees it change and moves on.

[A Thunderbird report](https://bugzilla.mozilla.org/show_bug.cgi?id=1671261) describes what a screen reader user met. The recipient's label kept the former address after the edit. A commenter explained the effect. Someone relying on speech had no way to know that the correction had worked.

```text
                   Visible                 Exposed name
Before the edit    noor@exmaple.org        noor@exmaple.org
After the edit     noor@example.org        noor@exmaple.org
```

The addresses here are invented. The person may correct the same address repeatedly, or abandon a message that was ready to send.

A test for missing names passes before and after. So does a visual check. The useful comparison is between the name and the visible object *after it changes*. Each pill's label also stated how many recipients shared its row. The fix therefore had to reach the remaining pills after a removal, as well as the one that was edited.

Review every event that can change what a name describes. Editing, removing, sorting, filtering and loading more are the usual ones.

A name that is computed from the visible text cannot drift in this way. If a control has no separate label, checking one edit may be enough.

## An invalid attribute that helped

An automated tool reports that radio buttons use `aria-expanded`, which is not allowed on that role. The report is correct. Deleting the attribute clears it in a minute.

This was [a real question](https://github.com/alphagov/govuk-frontend/issues/979) for the GOV.UK Design System. Some of its radios reveal a follow-up question. The attribute was meant to tell people that something had opened. The team examined the alternatives before removing it.

```text
Choose one
( ) Email
(•) Phone
      Phone number [____________]   ← appears after choosing
```

Testing showed that some screen readers conveyed the state despite the rule and others did not. Deleting the attribute would have satisfied the tool and silenced a cue some people received.

[Research with assistive technology users](https://accessibility.blog.gov.uk/2021/09/21/an-update-on-the-accessibility-of-conditionally-revealed-questions/) then moved the question. Most participants could tell that something had changed. They struggled to understand how the revealed content related to the question. Everyone completed the task when a single field was revealed. Trouble came from services that revealed several fields or blocks of text. The team changed its guidance on what to reveal.

Follow how the finding developed.

1. The attribute is invalid here. *True, and cheap to silence.*
2. Some people are not told that content appeared. *A barrier worth investigating.*
3. The relationship is confusing when the revealed content is complex. *The problem that decided the guidance.*

Keep the first finding on record. The team recorded it publicly and raised the rule with the people who write the specification. An exception needs evidence of benefit and an owner.

This does not license ignoring tools. Had nobody received the cue, or had a native control offered the same information, removal would have been the better answer. Most invalid attributes have no such defense.

## An audit and fourteen colleagues

A team has commissioned specialists, received their fixes and completed them. The natural conclusion is that accessibility is done.

The Crown Prosecution Service [described that position](https://accessibility.blog.gov.uk/2018/03/20/why-accessibility-testing-with-real-users-is-so-important/) in 2018. Consultants had tested its case system with assistive technology and against WCAG. The team then invited the 14 staff who used assistive technology, out of 5,915. They brought their own laptops, settings and versions.

| Earlier evidence | What the sessions added |
| --- | --- |
| Scenarios run by specialists | Pop-ups that did not work with speech recognition |
| Pages checked against criteria | Key documents that screen reader users could not download or read |
| Individual screens | Nested questions that left people unsure which one they were answering |
| The web service | Word, which crashed for every speech recognition user who downloaded |

Several of these lay between the pages, or outside them. A reviewer who examines only the product's own screens will not meet a crash in the word processor it depends on.

Most of these colleagues called themselves basic users of their technology. A reviewer who knows every shortcut can get through a page that stops them.

Use the audit for what it establishes. It found real faults at a cost that sessions could not match. Plan sessions where the remaining question is whether people can do the work. The small number of users was no reason to skip it. One of them prosecuted cases in court with this material.

A change to a button's color in the same system needs a contrast check and no session.

## A link that meets the criterion

A list of articles repeats “Read more”. Each link sits in a paragraph that names its article. WCAG's criterion for link purpose accepts that context, so an audit can pass the page.

Someone moving from link to link hears the same words every time.

```text
Links on this page
  Read more
  Read more
  Read more
```

In [a 2012 study](https://www.doi.org/10.1145/2207676.2207736), 32 blind people used 16 websites and met 1,383 problems. About half were covered by WCAG 2.0 success criteria. Unclear link destinations accounted for 117. In 41 of those, the site had implemented the relevant criterion. The sites and technology are old, and the proportion will differ elsewhere. The separation it shows is still useful.

Report the two facts in two sentences.

> The links meet 2.4.4 through their paragraphs. In a list of links they are indistinguishable. Include the article's title in each link.

Do not upgrade the weakness to a violation to make it sound urgent. The author may look up the criterion, find that it passes and dismiss the useful half of the comment. Equally, do not withhold it because no criterion fails.

If every article has one link, and that link is its title, there is nothing to report.

## The last message in the stack

Messages appear in a corner and each can be dismissed. The reviewer focuses one, presses Dismiss and sees focus move to the next. Keyboard behavior is recorded as correct.

During [work on React Spectrum's toasts](https://github.com/adobe/react-spectrum/pull/6223), a contributor found that focus fell to the document body when the top toast was dismissed while others remained. They supplied a correction and the author added a test for that position.

```text
Dismiss   Messages left   Focus should reach   Position that hides a mistake
Middle    Two             A neighbor           Often the only one tried
Top       Two             A neighbor           Failed in this case
Only      None            Where work stopped   Has no neighbor at all
```

After losing focus, someone using a keyboard may have to travel through the page from the beginning. Someone using a screen reader may not know where they are.

Choose positions by the rule the code must follow. “Move to the next” has no answer at the end. “Return to the neighbor” has no answer when the list is empty. Three probes cover it.

If dismissing a message never removes the focused control, for example because messages hold no controls, the question does not arise.

## A silenced report

A clickable row is reported for having no role. Adding a button role clears the report.

```html
<div role="button" onclick="openFile()">
    Map.pdf <button>Edit</button>
</div>
```

The row still cannot be reached by keyboard, because a role changes what is announced and adds no behavior. Its Edit command now sits inside another button, so a screen reader may flatten or skip it. The report improved while the number of barriers grew.

Compare a correction that uses what the platform supplies.

```html
<div>
    <button onclick="openFile()">Map.pdf</button>
    <button>Edit</button>
</div>
```

Both commands can be reached and pressed, and each has its own name. With several files, Edit also needs to say which one it edits. The whole row can still respond to a click as a convenience, as long as clicking Edit does not also open the file.

Judge a correction by operating it. The question to ask of any added attribute is what promise it makes. `role="button"` promises Enter, Space and focus. If the code does not keep the promise, the attribute is a false statement.

Some genuinely custom controls need roles and key handling because no native equivalent exists. Then review every key the pattern promises.

## A warning about contrast

A tool cannot determine the contrast of a heading over a photograph and asks for review. Two shortcuts are available. Count it as a failure, or let it disappear from the list of failures.

Inspect the letters over the lightest part of the actual image, at the widths where the line breaks change.

| Source of the image | What settles it |
| --- | --- |
| One supplied photograph | Measure the worst region at each supported width |
| A set chosen by editors | Measure each, and find out who checks the next one |
| Uploaded by anyone | Find what protects the text over any image |

A solid strip behind the heading answers all three. Darkening the whole photograph might also work and changes every picture people share.

Sample the rendered pixels around the letters. An average across the image can pass while one white cloud swallows a word.

The tool's request alone establishes neither failure nor success. Record what you measured, or record that the question is open.

## A fault in the browser

A status message is not spoken. The markup looks right. The reviewer can report a product defect, or decide that the browser is to blame and close it. Either could be wrong.

Narrow it with comparisons that change one thing.

| Comparison | If it is spoken | If it is silent |
| --- | --- | --- |
| A minimal page with the same pattern | The product interferes | Suspect the pattern or the platform |
| The same page in another supported browser | One browser differs | The cause is shared |
| The same browser with another screen reader | One technology differs | Suspect the page or browser |

When the UK Government Digital Service [examined its own elements](https://accessibility.blog.gov.uk/2018/02/28/how-weve-made-gov-uk-elements-even-more-accessible/), it investigated 38 issues. Twelve were in its code, eight in its guidance and two were not issues. Sixteen came down to browser bugs.

Finding the owner was only half of the work. Screen readers did not always convey a form's errors, despite an error summary that received focus. The team also put “Error” at the start of the page title, which many screen readers speak first. People could now find out, whoever was responsible for the fault.

Report an external fault to its owner and look for a reasonable second route in the product. Leave the workaround with a note of what it is for, so that someone can remove it when the fault is gone.

If the affected combination is one the product never claimed to support, record it and weigh how many people it reaches. Support statements can be wrong about who is actually there.

## Two auditors

Two experienced people examine one page. They disagree on whether a heading structure passes and whether an image's description is adequate. A manager asks which of them made the mistake.

Perhaps neither. [A 2010 study](https://avesis.metu.edu.tr/yayin/ad5ce303-2d6e-4dd6-883e-1828e4bfda34/testability-and-validity-of-wcag-2-0-the-expertise-effect) asked 22 experts and 27 non-experts to judge four pages. For about half of the WCAG 2.0 criteria, agreement fell short of the 80% that the guidelines expected of informed testers. Experts missed 32% of the true problems and 20% of what they reported was mistaken. [A later study](https://avesis.ncc.metu.edu.tr/yayin/0ef09ca9-9005-4b5b-aaf9-e59e35926fc3/is-accessibility-conformance-an-elusive-property-a-study-of-validity-and-reliability-of-wcag-2-0) found that pooling two independent experienced evaluators captured at most 76%.

Separate what each person saw from what they concluded.

```text
Observation     The image is described as “chart”.
Agreed          Yes. Both can read it.
Conclusion A    Fails. The chart's figures are nowhere else.
Conclusion B    Passes. The paragraph below states them.
Settles it      Does the paragraph give the same information?
```

Now they disagree about a fact, and someone can look. A report that contained only “1.1.1 fail” and “1.1.1 pass” would have had to be settled by rank.

Use a second independent examination where a miss would be costly. A single person listing their own uncertainties helps too. Disagreement is no reason to abandon clear criteria. A control with no name has no name whoever examines it.

## A check that does not apply

A checklist asks for captions, a pause control and a warning before time runs out. The page is a printed-style letter with no media or time limit.

Mark those items as not applicable with the reason, and spend the time on headings, links, enlargement and reading order.

> Not applicable. No media, no motion and no time limit on this page.

Recording them as passes would inflate the result. A later reader could believe the captions were examined. Recording them as failures would ask someone to add controls for content that does not exist.

If the next release adds a recorded message, captions become relevant. The reason you wrote down tells the next reviewer that the answer has expired.

## A claim that outgrew its evidence

A release note says “Fully accessible”. The evidence is an automated run with no failures on the home page.

Replace the claim with what was examined, or examine what the claim requires.

| Evidence | A statement it supports |
| --- | --- |
| Automated run, home page, no failures | These rules found no failures on the home page on this date. |
| A purchase completed by keyboard in two browsers | A purchase can be completed by keyboard in these browsers. |
| Every criterion examined on every page of the purchase | The purchase process conforms to this version and level. |
| A sample of pages from a large site | The sample's results. [W3C's evaluation method](https://www.w3.org/TR/WCAG-EM/) does not allow a claim for the whole site from a sample alone. |

None of these says that a particular person will find it easy.

A narrower true statement helps someone decide whether the product suits them. It also protects them. A person who reads “fully accessible” may commit to a service and find the barrier at the point of payment.

Being narrow can be overdone. A list of forty untested combinations buries the one that matters. Name the route people are likely to depend on.
