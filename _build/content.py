"""Page content for the generated pages. Plain HTML fragments.

House rules for anything written here:
- Principle, not figures that change yearly: no chart version numbers, no thresholds,
  no Rand limits. Name the law; tell the reader to confirm the current circular.
- No client, municipality or employer names. No demarcation codes.
- Company voice ("we"), South African English, no founder name.
"""

ARTICLES = [
    {
        "slug": "why-treasury-rejects-a-data-string",
        "topic": "mSCOA data strings",
        "title": "5 reasons Treasury rejects a data string, and how to avoid each one",
        "h1": "5 reasons Treasury rejects a data string, <span>and how to avoid each one.</span>",
        "lede": "Most rejections come from a handful of avoidable errors. A pre-check costs minutes; a rejection costs days.",
        "date": "2026-12-02",
        "minutes": 5,
        "body": """
<p>Every month, municipalities upload their mSCOA data strings to National Treasury. When a file is rejected, the finance team loses days: finding the error, correcting it in the ledger, regenerating the file and uploading again, often against a deadline. The frustrating part is that most rejections trace back to the same small set of causes.</p>
<p>Here are the five we see most often, and what to check before you upload.</p>

<h2>1. Segments that are not on the current chart version</h2>
<p>The mSCOA chart is updated from time to time. National Treasury validates every string against the version that applies to the period you are submitting. A segment code that was valid last year, or that exists in your ERP but was never part of the chart, will fail.</p>
<p><strong>Check:</strong> confirm which chart version applies to the period, and that your ERP's chart master was updated to it. Look for codes that were added locally or retired in the latest version.</p>

<h2>2. Posting at a non-posting level</h2>
<p>The chart is a hierarchy. Only the lowest, posting-level accounts may carry transactions. Posting to a parent or heading level is one of the most common causes of rejection, and it usually comes from a manual journal or a mapping set up years ago.</p>
<p><strong>Check:</strong> run a list of every account used in the period and flag any that are not at posting level. Fix the mapping, not just the transaction, or it will be back next month.</p>

<h2>3. A string that does not balance</h2>
<p>Debits must equal credits, overall and in the ways the validation rules expect. An imbalance is often caused by an incomplete extract, a suspense account left out of the file, or a journal posted after the extract was taken.</p>
<p><strong>Check:</strong> reconcile the file total to the general ledger trial balance for the same period before you upload. If the two do not agree, the file is wrong.</p>

<h2>4. The wrong period or file type</h2>
<p>Each submission must carry the right period and the right file type for what is being reported: budget, adjustments budget, monthly actuals, or audited figures. A file built for the wrong period, or labelled as the wrong type, is rejected regardless of how good the data inside it is.</p>
<p><strong>Check:</strong> make the period and file type part of a short sign-off checklist, confirmed by a second person before every upload.</p>

<h2>5. Opening balances that do not follow last year's closing</h2>
<p>This year's opening balances must agree to last year's closing balances, and after the audit, to the audited figures. Differences come from late audit adjustments that were never carried forward, or from balances moved between accounts at year end.</p>
<p><strong>Check:</strong> compare opening balances line by line to the prior year's audited closing balances, and document every difference with a reason.</p>

<div class="callout">Acceptance is not the same as credibility. A file can pass every validation rule and still not reconcile to your annual financial statements.</div>

<h2>A simple pre-upload routine</h2>
<ol>
  <li>Confirm the chart version, the period and the file type.</li>
  <li>Reconcile the file total to the trial balance.</li>
  <li>List accounts used and flag anything not at posting level.</li>
  <li>Compare opening balances to last year's audited closing.</li>
  <li>Keep the evidence of each check with the submission.</li>
</ol>
<p>None of these steps needs special software. They need a routine, an owner and a second pair of eyes.</p>
""",
    },
    {
        "slug": "mid-year-assessment-timeline",
        "topic": "MFMA reporting",
        "title": "The section 72 mid-year assessment, on one timeline",
        "h1": "The section 72 mid-year assessment, <span>on one timeline.</span>",
        "lede": "25 January comes fast. Close December cleanly and the mid-year assessment almost writes itself.",
        "date": "2026-12-02",
        "minutes": 4,
        "body": """
<p>Halfway through every financial year, the municipal accounting officer must assess how the municipality has performed in the first six months. It is one of the most important reports of the year: it tests whether the budget is still realistic and decides whether an adjustments budget is needed.</p>
<p>The deadlines are fixed in the Municipal Finance Management Act (MFMA), and they arrive straight after the December holidays. Here is the timeline on one page.</p>

<ul class="timeline">
  <li><b>December: close the first six months cleanly</b>Reconcile bank, debtors, creditors and the payroll. Post the accruals. Clear suspense accounts. Upload a December data string that reconciles to the ledger.</li>
  <li><b>By 25 January: the assessment is submitted</b>Under section 72 the accounting officer assesses the budget, service delivery performance and the past year's annual report, and submits the assessment to the mayor, National Treasury and the provincial treasury.</li>
  <li><b>By 31 January: tabled in council</b>The mayor must table the mid-year assessment in council.</li>
  <li><b>February: an adjustments budget, only if needed</b>If the assessment shows the budget needs to change, an adjustments budget follows. It is a consequence of the assessment, not an automatic step.</li>
</ul>

<h2>What the assessment must cover</h2>
<ul>
  <li><strong>Budget performance:</strong> revenue and expenditure against the budget for the first half, by vote, with the reasons for material variances.</li>
  <li><strong>Service delivery performance:</strong> progress against the targets in the service delivery and budget implementation plan (SDBIP).</li>
  <li><strong>The past year's annual report:</strong> progress on resolving the problems it identified, including audit findings.</li>
  <li><strong>Recommendations:</strong> whether an adjustments budget is needed, and whether projections or targets should be revised.</li>
</ul>

<div class="callout">The assessment is only as good as the December close. Every unreconciled balance becomes a variance you have to explain.</div>

<h2>Three things that make January easier</h2>
<ol>
  <li><strong>Phase the budget realistically.</strong> If the original budget was split into twelve equal months, the half-year comparison is full of "timing differences" that hide the real problems.</li>
  <li><strong>Agree the variance explanations early.</strong> Ask each budget holder for their explanations in the first week of January, not the night before submission.</li>
  <li><strong>Check the data string against the report.</strong> The figures in the assessment should agree to the data string you submitted for December. Treasury will compare them.</li>
</ol>
""",
    },
    {
        "slug": "twelve-equal-months-is-a-trap",
        "topic": "Budgeting",
        "title": "Twelve equal months is a trap: phase the budget to the plan",
        "h1": "Twelve equal months is a trap. <span>Phase the budget to the plan.</span>",
        "lede": "If the contractor starts in November, so should the money. Otherwise every month brings another timing difference.",
        "date": "2026-12-02",
        "minutes": 4,
        "body": """
<p>When the budget is loaded into the financial system, each line has to be split across the twelve months of the year. The quickest way is to divide by twelve. It is also one of the most expensive shortcuts in municipal finance, because it quietly breaks every monthly report that follows.</p>

<h2>Why equal months cause trouble</h2>
<p>Very little in a municipality happens evenly. Capital projects follow a procurement process: specification, tender, evaluation, appointment, then construction. Revenue has seasonal patterns. Some grants arrive in tranches. Bulk purchases follow consumption.</p>
<p>If the budget assumes one twelfth every month, the monthly section 71 reports show large underspending early in the year and overspending later. Each variance needs an explanation, and the explanation is nearly always the same: "timing". After a few months nobody reads the variances any more, and the real problems hide behind the noise.</p>

<div class="callout">A variance report that is always explained by "timing" is a report nobody can use.</div>

<h2>How to phase properly</h2>
<ul>
  <li><strong>Capital:</strong> phase each project to its procurement plan. If the contractor is expected on site in November, the spending starts in November.</li>
  <li><strong>Grants:</strong> phase spending to the conditions and the expected payment schedule, so under-spending is visible early enough to act on.</li>
  <li><strong>Revenue:</strong> use the pattern of previous years, adjusted for known changes such as tariff increases or new developments.</li>
  <li><strong>Operating expenditure:</strong> salaries are fairly even; repairs, bulk purchases and contracted services often are not.</li>
</ul>

<h2>Link it to the SDBIP</h2>
<p>The MFMA requires a service delivery and budget implementation plan (SDBIP) with monthly projections of revenue and expenditure. Those projections should be the same numbers loaded into the system. When the SDBIP and the system phasing disagree, the municipality is reporting against two different plans.</p>

<h2>The payoff</h2>
<p>With realistic phasing, a variance means something. Budget holders can be asked a real question in month three instead of month nine. The mid-year assessment becomes a check on a plan, not an exercise in explaining arithmetic, and any adjustments budget is based on evidence.</p>
""",
    },
    {
        "slug": "clean-audit-is-not-financial-health",
        "topic": "Oversight",
        "title": "A clean audit is not the same as good financial health",
        "h1": "A clean audit is not the same as <span>good financial health.</span>",
        "lede": "Compliance is the floor. Councils also need to know: is the budget cash-backed, are suppliers paid on time, is spending on track?",
        "date": "2026-12-02",
        "minutes": 4,
        "body": """
<p>A clean audit opinion is a real achievement. It means the financial statements are fairly presented, the performance information is useful and reliable, and there were no material findings on compliance with legislation. It deserves to be celebrated.</p>
<p>But an audit opinion looks backwards and asks whether the books tell the truth. It does not tell a council whether the municipality can pay its bills next quarter. A municipality can have a clean audit and still be in financial difficulty.</p>

<h2>Three questions every council should be able to answer</h2>

<h3>1. Is the budget cash-backed?</h3>
<p>The MFMA requires the budget to be funded from realistically anticipated revenue and cash. A budget can balance on paper, with revenue equal to expenditure, while the revenue that funds it is never collected. When collection falls short, the cash runs out before the year does.</p>
<p><strong>Ask:</strong> how much of the billed revenue are we actually collecting, and does the cash flow budget still work at that rate?</p>

<h3>2. Are suppliers paid within 30 days?</h3>
<p>The MFMA requires that money owed by the municipality is paid within 30 days of receiving the invoice, unless otherwise prescribed. Late payment is one of the earliest visible signs of cash stress, and it hurts local businesses directly.</p>
<p><strong>Ask:</strong> what share of invoices were paid within 30 days last month, and what is the value of creditors older than 30 days?</p>

<h3>3. Is spending on track?</h3>
<p>Under-spending on capital and conditional grants can be as serious as over-spending. Unspent grants may have to be returned, and delayed infrastructure means delayed services.</p>
<p><strong>Ask:</strong> how does year-to-date spending compare to the phased budget, and which projects are behind?</p>

<div class="callout">The audit opinion tells you whether the numbers are true. Financial health is about what the numbers say.</div>

<h2>Where to find the answers</h2>
<p>Most of this information is already in the monthly section 71 reports and the supporting schedules. The challenge is usually presentation: the figures are there, but not in a form a councillor can read in five minutes. A one-page monthly summary with the three questions above, and a trend for each, is often more useful to oversight than a long report.</p>
""",
    },
    {
        "slug": "audit-action-plans-that-work",
        "topic": "Audit",
        "title": "Audit findings don't fix themselves: building an action plan that works",
        "h1": "Audit findings don't fix themselves. <span>Build an action plan that works.</span>",
        "lede": "An owner for every finding, a real date, and evidence on file. Then track it monthly, not just before the next audit.",
        "date": "2026-12-02",
        "minutes": 4,
        "body": """
<p>Every year the Auditor-General's report lists findings, and every year municipalities prepare an audit action plan to address them. Yet many of the same findings appear again the following year. The plan existed; it just did not change anything.</p>
<p>The difference between an action plan that works and one that does not usually comes down to four things.</p>

<h2>1. An owner for every finding</h2>
<p>Not a department, a person. "Finance" cannot be held accountable; the manager responsible for the asset register can. Where a finding crosses departments, name one owner who co-ordinates the others.</p>

<h2>2. A date, not "ongoing"</h2>
<p>"Ongoing" means never. Each action needs a realistic completion date, and large actions should be broken into steps with their own dates. Plan to finish before the auditors arrive, with time to test the fix.</p>

<h2>3. Fix the cause, not the symptom</h2>
<p>If the finding is that payments were made without proper approval, correcting last year's files does not stop it happening again. Ask why it happened: a missing control, an unclear process, a system setting, a skills gap. The action should address that cause.</p>

<h2>4. Evidence on file</h2>
<p>An action is complete when there is evidence that it was done and that it works: a signed policy, a reconciliation with review sign-off, a system report, a training record linked to a changed result. Store the evidence with the plan so it is ready when the auditors ask.</p>

<div class="callout">Track the plan every month, at management level, with the same seriousness as the budget.</div>

<h2>Make it part of the monthly rhythm</h2>
<ul>
  <li>Review progress at a monthly management meeting, finding by finding.</li>
  <li>Report progress to the audit committee and to council's oversight structures.</li>
  <li>Have internal audit test selected "completed" actions before the external audit starts.</li>
  <li>Report on progress in the mid-year assessment, which must already cover issues raised in the annual report.</li>
</ul>
<p>The MFMA expects municipalities to address the issues raised by the Auditor-General. A plan that is tracked monthly, with real owners and evidence, is how that expectation becomes a better result.</p>
""",
    },
    {
        "slug": "ten-questions-for-councillors",
        "topic": "Councillors",
        "title": "10 questions every councillor should be able to ask the finance system",
        "h1": "10 questions every councillor should be able to <span>ask the finance system.</span>",
        "lede": "Good oversight starts with the right questions. Save this list for your next finance committee.",
        "date": "2026-12-02",
        "minutes": 5,
        "body": """
<p>Councillors carry the responsibility for oversight of municipal finances, often without a finance background. You do not need to be an accountant to ask good questions. You need to know which questions matter, and to expect clear answers.</p>
<p>Here are ten questions a well-run finance system should be able to answer quickly.</p>

<h2>Spending against the budget</h2>
<ol>
  <li><strong>Is any vote over its budget?</strong> Spending more than a vote's approved budget is unauthorised expenditure. It should be visible early, not discovered at year end.</li>
  <li><strong>Was anything spent without a budget?</strong> Spending on something council never budgeted for is also unauthorised. Ask whether the system blocks it or only reports it afterwards.</li>
  <li><strong>Is money being spent too fast?</strong> Compare year-to-date spending to the phased budget. Spending well ahead of plan can mean the money runs out before the year does.</li>
</ol>

<h2>Cash and creditors</h2>
<ol start="4">
  <li><strong>Is the budget cash-backed?</strong> A budget that balances on paper is not enough. Is the revenue that funds it actually being collected?</li>
  <li><strong>Are suppliers paid within 30 days?</strong> The MFMA expects payment within 30 days of receiving an invoice. Late payment is an early warning sign of cash stress.</li>
</ol>

<h2>Trust in the numbers</h2>
<ol start="6">
  <li><strong>Are these the raw figures, untouched?</strong> Reports should come straight from the financial system, not from a spreadsheet adjusted along the way.</li>
  <li><strong>Which ward got what?</strong> Capital spending should be traceable to where it was spent, so council can see how resources are shared.</li>
  <li><strong>Is the project built, not just paid?</strong> Payment certificates and physical progress should agree. Ask for both.</li>
  <li><strong>What does each service really cost?</strong> Knowing the full cost of water, electricity or refuse removal is the basis for fair tariffs and sound decisions.</li>
  <li><strong>Who approved, and who acted for whom?</strong> Every approval should be traceable to a person with the authority to give it, including when someone was acting in a role.</li>
</ol>

<div class="callout">If a question takes weeks to answer, that is itself an answer worth discussing.</div>

<h2>Using the list</h2>
<p>Bring two or three of these to each finance committee rather than all ten at once. Ask for the answer to be shown, not just stated, and for the same view to be included in the monthly report from then on. Over a term of office, those small requests change what the administration reports, and how well council can oversee it.</p>
""",
    },
]

_FEE_NOTE = "One fixed fee, quoted and agreed in writing before we start. Not hourly: if the inputs are complete, the fee does not move."

HEALTH_CHECK = {
    "title": "mSCOA data string health check",
    "page_title": "mSCOA data string health check | Tiro Digital",
    "date": "2026-12-02",
    "lede": "A fixed-fee diagnostic that shows what National Treasury will reject, and what the auditors will find, in your mSCOA data string. Report in 10 working days.",
    "body": f"""  <section class="page-hero on-dark">
    <div class="wrap">
      <div class="eyebrow">Fixed-fee diagnostic</div>
      <h1>Accepted by Treasury <span>is not the same as credible.</span></h1>
      <p class="lead">Our data string health check measures the gap between a file that passes validation and data that reconciles, before the Auditor-General does. One clear report, a fix list with owners, in 10 working days.</p>
      <div class="ctas">
        <a class="btn btn-primary" href="mailto:info@tirodigital.co.za?subject=Data%20string%20health%20check">Book a health check</a>
        <a class="btn btn-ghost" href="#what-you-get">What you receive</a>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap grid2" style="align-items:start">
      <div class="prose">
        <div class="eyebrow">The problem</div>
        <h2 style="margin-top:12px">Your upload was accepted. So why don't the schedules tie?</h2>
        <p>National Treasury's validation checks format and segment rules. It does not check that your transaction chains are complete, that every item lands in a schedule, or that this year follows on from last year.</p>
        <p>That is why a municipality can have no rejections and still find that the cash flow statement doesn't balance, capital spending is missing from a schedule, or the debtors book won't tie to the financial statements. That gap is where audit findings start.</p>
      </div>
      <div class="box">
        <h3>Signs you need one</h3>
        <ul>
          <li>Repeated rejections, or the same error coming back each month</li>
          <li>Schedules that don't reconcile to the ledger or the AFS</li>
          <li>Opening balances that don't follow last year's audited closing</li>
          <li>A new ERP, a chart version change, or a new CFO or budget team</li>
          <li>An adjustments budget or annual audit coming up</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="what-you-get" class="mist">
    <div class="wrap">
      <div class="head">
        <div class="eyebrow">What you receive</div>
        <h2>One report, written for the CFO and usable by the team.</h2>
        <p>Every finding is ranked by severity, carries the Rand value at risk where it can be measured, and comes with a named correction.</p>
      </div>
      <div class="chapters">
        <div><div><h3>Executive summary</h3><p>Every finding on one page, ranked, with the value at risk.</p></div></div>
        <div><div><h3>Where your postings land</h3><p>How the string flows into the budget and reporting schedules, and which lines land nowhere.</p></div></div>
        <div><div><h3>Chains that stop short</h3><p>Salary, capital, revenue and VAT transactions that are recorded only halfway.</p></div></div>
        <div><div><h3>Segment misallocation</h3><p>Fund, function and item combinations that break the rules or tell the wrong story.</p></div></div>
        <div><div><h3>Prior-year reconciliation</h3><p>Opening balances, closing cash and movements, checked against last year's audited figures.</p></div></div>
        <div><div><h3>Fix list and walkthrough</h3><p>A correction for every finding, an owner for each, and a walkthrough call with your budget office.</p></div></div>
      </div>
      <div class="sev">
        <div class="r"><b>Rejection-grade</b><p>Treasury will catch this on a coming upload.</p></div>
        <div class="c"><b>Credibility</b><p>Treasury won't catch it. The auditors will.</p></div>
        <div class="a"><b>Advisory</b><p>Good practice that makes next year easier.</p></div>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap grid2" style="align-items:start">
      <div class="box">
        <h3>What we need from you</h3>
        <ul>
          <li>The data string for the period you want checked</li>
          <li>The prior year's audited string, or the audited closing balances</li>
          <li>Your chart master and the mapping your ERP uses</li>
          <li>A debtors extract, if you want the debtors book tested</li>
        </ul>
        <p style="margin-top:12px">A missing input doesn't stop the work: the affected section is marked as not assessed, and the report says so plainly.</p>
      </div>
      <div class="box">
        <h3>How it runs</h3>
        <ul>
          <li><b>Days 1–2:</b> inputs received and checked</li>
          <li><b>Days 3–6:</b> analysis and manual review</li>
          <li><b>Days 7–8:</b> report drafted</li>
          <li><b>Day 9:</b> walkthrough with your budget office</li>
          <li><b>Day 10:</b> final report issued</li>
        </ul>
        <p style="margin-top:12px">10 working days from a complete set of inputs.</p>
      </div>
    </div>
  </section>

  <section class="approach on-dark">
    <div class="wrap">
      <div class="head" style="margin-bottom:28px">
        <div class="eyebrow">Fee</div>
        <h2>Fixed price. Agreed upfront.</h2>
        <p>{_FEE_NOTE}</p>
      </div>
      <div class="steps" style="grid-template-columns:repeat(3,1fr)">
        <div class="step"><b>LOCAL</b><h3>One municipality</h3><p>One municipality, one period.</p></div>
        <div class="step"><b>DISTRICT</b><h3>District and entities</h3><p>One district, one period, including entity consolidation.</p></div>
        <div class="step"><b>ONGOING</b><h3>Quarterly</h3><p>The check repeated each quarter, with support on provincial treasury queries and mid-year reporting.</p></div>
      </div>
      <p style="color:#C9D6E3;margin-top:36px;max-width:720px">The report is yours to keep, put in your audit file and share with your ERP vendor, whether or not you work with us afterwards.</p>
      <div class="ctas" style="display:flex;flex-wrap:wrap;gap:14px;margin-top:26px">
        <a class="btn btn-primary" href="mailto:info@tirodigital.co.za?subject=Data%20string%20health%20check%20quote">Ask for a quote</a>
        <a class="btn btn-ghost" href="/insights/why-treasury-rejects-a-data-string/">Read: 5 reasons strings are rejected</a>
      </div>
    </div>
  </section>""",
}
