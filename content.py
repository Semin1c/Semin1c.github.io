"""
Site content — everything the pages render, in one place.

Two identities share a person: the accent colour, copy, experience framing and
project set all swap between them. Facts stay constant; only emphasis moves.
Source of truth for experience wording is the canonical resume set in
~/Desktop/Simon Job Search 2026/01 Base Resumes/00 Canonical Bases.
"""

BASE = "/Users/7ang/Desktop/Github Academic Project"

SHARED = dict(
    name="Simon Chen",
    currently_updated="Updated December 2026",
    currently=[
        ("Finished", "My Master's at USC Marshall, May 2026."),
        ("Looking for", "Analyst roles, in business or in sport. Available now."),
        ("Watching", "Real Madrid, and whatever else is on. I'll take a live game over almost anything."),
        ("Weekends", "A pickup game, football or basketball. A film in an actual cinema. A good meal."),
        ("Recently", "The 2026 World Cup, in person."),
    ],
    portrait='<div class="portrait ph">Photo of Simon goes here — drop a file in '
             'assets/ and point this at it</div>',
    affiliations=[
        dict(name="USC Marshall", role="MS Business Analytics", file="usc", brand="#990000"),
        dict(name="UC Irvine", role="BA Business Economics", file="uci", brand="#0064A4"),
        dict(name="Ontario Jr. Reign", role="Video analytics · ops", file="ojr", brand="#111111"),
        dict(name="Trojans Sports Research Lab", role="Program manager", file="tsrl", brand="#990000"),
        dict(name="Excel Sports Management", role="Performance analytics", file="excel", brand="#1F2937"),
        dict(name="China Merchants Securities", role="Investment banking", file="cms", brand="#B4232A"),
    ],
    faq=[
        ("What kind of role are you looking for?",
         "Analyst roles where the work reaches a decision — data or business analytics on one side, "
         "sports and performance analytics on the other. I've kept both tracks live because the work "
         "is genuinely similar and I'd rather be honest about that than pretend I only want one."),
        ("What do you actually do day to day?",
         "Pull data from wherever it lives and get it into a usable state, which is most of it. Then "
         "the analysis, and then the part that decides whether any of it mattered — explaining it to "
         "someone who has to act on it."),
        ("You just graduated. What have you actually done?",
         "I've spent two summers and an ongoing role doing this work for real — building the pipeline "
         "a performance team ran on, and running analytics projects across a 200+ member lab. The "
         "coursework is where I experiment; the jobs are where I learned what holds up."),
        ("Do you need visa sponsorship?",
         "I'm on an F-1 and currently on OPT. My work authorisation runs to June 2027, and "
         "because the degree is STEM-designated I'm eligible for the 24-month extension after "
         "that — so roughly three years with no sponsorship needed, and H-1B after that. Worth "
         "saying up front rather than having it come up in week three."),
        ("What are you like to work with?",
         "Team-first, and not an aggressive person — which I've stopped treating as something to "
         "apologise for. People get to do these roles their own way, and the useful thing is knowing "
         "what your strengths actually are and building around them rather than performing someone "
         "else's version of the job. I'm meticulous about the work and I care a lot about the people "
         "around me being alright."),
        ("Why both business and sports?",
         "I came into analytics expecting to go into finance, because that's what people said to do. "
         "What actually changed things was putting the analysis next to something I already cared "
         "about. The methods are the same either way — the difference is whether I'm interested at "
         "eleven at night, and with sport I always am."),
    ],
    share_desc="Business and sports analyst finishing an MS in Business Analytics at USC "
               "Marshall. Churn and retention, workforce economics, match and season "
               "analysis, and athlete performance data — with the working shown.",
    email="xingyang@marshall.usc.edu",
    phone="(949) 591-3777",
    location="Los Angeles, CA",
    linkedin="https://www.linkedin.com/in/simonxy-chen",
    github="https://github.com/Semin1c",
    education=[
        dict(logo="usc", school="University of Southern California, Marshall School of Business",
             place="Los Angeles, CA", date="May 2026",
             degree="Master of Science in Business Analytics (STEM)",
             note="GPA 3.78 · Dean's Honor List, 3 semesters"),
        dict(logo="uci", school="University of California, Irvine", place="Irvine, CA", date="June 2024",
             degree="Bachelor of Arts in Business Economics, Minor in Management",
             note="GPA 3.92 · Dean's Honor List, 9 quarters · Phi Beta Kappa"),
    ],
)

MODES = {
"analyst": dict(
    key="analyst", label="Data / Business", accent="#990000", gold="#FFCC00",
    school="USC", eyebrow="Data &amp; Business Analytics",
    headline="Simon Chen",
    name_pre="Hi, I'm 『Xingyang』",
    role="Data Analyst &amp; Scientist",
    lede="A team-oriented analyst who values data and technology, but believes the real foundation "
         "is still human insight, judgment and interaction. Right now I'm finishing a Master's in "
         "Business Analytics at USC Marshall.",
    nav_tag="Data &amp; Business Analytics",

    about_title="Data is the tool. The judgment around it is the work.",
    about=[
        "My background is in business analytics and economics, and I'm especially interested in "
        "work across business, sports, performance and decision-making. I enjoy using data, "
        "visualization and new technology to make sense of problems and move toward better answers. "
        "But to me the work is never just about tools — it's also about communication, context, "
        "domain understanding, and knowing how to turn analysis into something useful in the real world.",
        "I don't see AI as an enemy, but as a partner — something to learn with, experiment with, "
        "and use alongside human perspective to build better insight and better decisions.",
        "The habit I've built along the way is checking my own work before anyone else has to. "
        "A retention programme I'd sized at a 13x return was worth closer to 1.2x once I costed it "
        "against real headcount. A model scoring well turned out to be answering a different question "
        "than the one we'd asked. Catching those myself matters more to me than the first number "
        "looking good.",
        "I started at UC Irvine at eighteen, in the middle of Covid, assuming I'd go back to China "
        "after graduating and head into finance because that's where everyone said the money was. "
        "That's changed. I still miss home and my family, but putting the work next to something I "
        "actually care about turned out to feel completely different, and I'd rather keep going that way.",
        "Outside of work I care about staying healthy, physically and mentally, and about the people "
        "I keep around me. A free weekend is usually a pickup game — football or basketball — a film "
        "in an actual cinema, live games with friends and family, and a good meal. There's music on "
        "most of the day.",
        "Growing up in China and studying in the US gave me two registers and I use both. The Chinese "
        "side is where the humility and the team-first instinct come from, and why I'm meticulous "
        "about work and careful in relationships. The US side is where I picked up the confidence and "
        "the ability to stay relaxed. Moving between the two is genuinely useful when the same finding "
        "has to land in two very different rooms.",
    ],
    about_kicker="What I bring",
    brings=[
        ("Structured problem solving",
         "Starting from the decision someone actually needs to make, then working back to what the "
         "data has to answer — rather than starting from whatever is in the file."),
        ("Data with context",
         "A number means little without knowing how it was collected, what it leaves out, and who "
         "is going to act on it. I spend as much time on that as on the modelling."),
        ("Communication that translates",
         "Most of the people who need an answer aren't analysts. Getting a finding across to a coach, "
         "a manager or a room that doesn't share your vocabulary is part of the job, not an extra."),
        ("Collaborative mindset",
         "I've worked inside performance teams and run projects across a 200+ member lab. The useful "
         "work almost always comes from the conversation, not from someone analysing alone."),
        ("Curiosity that keeps expanding",
         "Sports, business, performance, new tooling. I'd rather learn a new domain properly than "
         "stay in one lane, and most of what I've found interesting came from that."),
    ],
    about_list=[
        ("Churn and retention", "Who leaves, what actually drives it, and what keeping them is worth."),
        ("Pricing and risk", "Loss modelling on heavily skewed distributions where the average is useless."),
        ("BI and reporting", "Power BI dashboards with what-if scenarios that survive contact with a real budget."),
        ("Data pipelines", "Multi-source ingestion, ID matching, and validation that runs without babysitting."),
    ],

    xp_title="Where I've done this",
    experience=[
        dict(logo="ojr", org="Ontario Jr. Reign", date="Aug 2026 — Present",
             role="Video Analytics Intern · Digital Operations",
             prose="Three affiliated hockey programs, and a job that runs from data standards to "
                   "revenue. I'm co-leading Shopify and Printful storefronts across all three — 30+ "
                   "products, catalogues, fulfilment workflows — to open a direct-to-fan channel that "
                   "didn't exist, while centralising schedules and public information. I'm also "
                   "building an event-tracking framework with GMs and coaches so future performance "
                   "data is collected consistently rather than rebuilt each year.",
             tags=["Shopify", "Ops", "Data standards", "Stakeholders"]),
        dict(logo="excel", org="Excel Sports Management", date="Jun — Aug 2025",
             role="Sports Performance Associate, Analytics",
             prose="Built the pipeline the performance team ran on — five-plus sources and APIs pulled "
                   "together, cleaned, ID-matched and turned into reporting for 200+ athletes, which took "
                   "about 80% of the recurring work out. I also built the R Shiny and Streamlit tools they "
                   "kept using after I left, which I care about more than the percentage.",
             tags=["R", "Python", "APIs", "ETL", "R Shiny", "Streamlit"]),
        dict(logo="tsrl", org="Trojans Sports Research Lab", date="Jan 2025 — Present",
             role="Program & Project Manager",
             prose="I run analytics projects inside a 200+ member lab — five or more at a time, five to ten "
                   "people each. Most of the job is unglamorous: writing the data-collection standards, "
                   "building the templates, recording the tutorial so thirty-odd people stop asking the same "
                   "question. Getting that right is what makes the analysis possible.",
             tags=["Python", "SQL", "Data standards", "Project management"]),
        dict(logo="cms", org="China Merchants Securities", date="Apr — Aug 2023",
             role="Investment Banking Analyst Intern",
             prose="A summer in investment banking in Beijing. I went through 2020–2023 financials for eight "
                   "companies, then dug properly into two of them — subsidiary listings, and whether the "
                   "business, resource and capital synergies were actually there. I also rewrote parts of "
                   "two or three convertible-bond and refinancing proposals, which is where I learned how "
                   "much of finance is formatting.",
             tags=["Financial analysis", "Excel", "Valuation"]),
    ],

    writing_title="Things I've been working out",
    writing_lede="Findings from my own work, written as arguments rather than project pages. "
                 "Drafts in progress — the analysis is done, the writing isn't.",
    writing=[
        dict(title="How I talked myself out of a 13x return",
             desc="A retention programme priced against an industry benchmark looked like a money printer. "
                  "Priced against the actual headcount it was worth $83K. The arithmetic that makes the "
                  "difference is embarrassingly simple.",
             status="Draft"),
        dict(title="Your accuracy score is probably measuring your majority class",
             desc="I reported 88–90% accuracy on a classifier and felt good about it. The majority class "
                  "was 85.6%. What I'd actually built was barely better than answering the same way every time.",
             status="Draft"),
        dict(title="A metric can be right and still be useless",
             desc="A composite score reproduced its own specification perfectly, ranked listings sensibly, "
                  "and produced a city ranking where first place won by 0.005 points. Precision isn't signal.",
             status="Outline"),
        dict(title="What I got wrong in my first year of analytics",
             desc="Reading an interaction coefficient without its main effect. Trusting a target variable's "
                  "label. Three or four mistakes I made that nobody flagged, and how I caught them.",
             status="Idea"),
    ],

    proj_title="Work that reached a decision",
    proj_lede="Churn, workforce economics, and a dashboard that ended up arguing against every budget it was built to justify.",
    projects=[
        dict(tag="Churn · Streaming", title="Netflix Subscriber Churn",
             scale="5,000 subscribers", stack="Python · scikit-learn · XGBoost",
             cover="assets/covers/netflix_churn.png",
             lead="I expected price and plan tier to do most of the work. They barely register. "
                  "How much someone watches separates leavers from stayers so cleanly that if you "
                  "take viewing behaviour out, three different models collapse to near guesswork.",
             fig=f"{BASE}/MKT 566 - Netflix Churn Prediction (2025 Fall)/Git Version/figures/churn_by_engagement.png",
             cap="Subscribers who barely watch churn at 61%. Regular watchers, 1%. "
                 "Nothing else in the dataset comes close to separating them like this.",
             useful=(
                     "The output is a targeting rule rather than a score — disengaged Basic-plan "
                     "subscribers, where retention spend actually has somewhere to go. Knowing "
                     "that three different models collapse without the engagement block also "
                     "tells you what to instrument first if you're building this from scratch. "),
             method="Logistic regression, random forest and XGBoost, compared with and without "
                    "the engagement block. The retention play that comes out of it targets "
                    "disengaged Basic-plan subscribers, because that's where spend has somewhere "
                    "to go.",
             repo="https://github.com/Semin1c/netflix-churn-engagement"),

        dict(tag="People analytics · ROI", title="Employee Attrition & Retention ROI",
             scale="1,470 employees · 31 features",
             cover="assets/covers/ibm_attrition.png",
             stack="Python · scikit-learn · statsmodels",
             lead="Attrition concentrates much harder than I'd assumed — two employee groups "
                  "account for roughly a third of all departures. Business travel, overtime and "
                  "how long since someone was promoted carry most of the signal that survives "
                  "controls.",
             fig=f"{BASE}/DSO 550 - IBM Employee Attrition ROI (2026 Spring)/Git Version/outputs/figures/exec/step2_driver_odds_ratio.png",
             cap="Odds of leaving, against the company baseline. Frequent travel roughly "
                 "doubles it; the factors below the line are the ones that hold someone.",
             useful=(
                     "Costing the programme bottom-up, per employee and per role, is what makes "
                     "it defensible to a CFO — my first pass used an industry benchmark and came "
                     "out an order of magnitude too high. What it produces is a 156-employee "
                     "pilot covering 35% of predicted departures: small enough to fund, large "
                     "enough to measure. That's the form a retention proposal has to take before "
                     "anyone signs it. "),
             method="Regularised logistic regression, then the risk scores turned into a "
                    "156-employee pilot that covers 35% of predicted departures — small enough "
                    "to fund, large enough to measure.",
             repo="https://github.com/Semin1c/ibm-attrition-roi"),

        dict(tag="BI · What-if modelling", title="Sales Performance Dashboards",
             scale="$25.7M in sales · ~45 reps · 10,889 transactions",
             stack="Power BI · DAX · What-if parameters",
             lead="Training looks like the answer in a decomposition tree, so I built the case "
                  "for funding it. Tested directly, rep attributes correlate near zero with sales "
                  "per rep — and when I went back and tested the manager effect I had recommended "
                  "instead, that didn't hold either. Nothing in this book separates reps.",
             fig=f"{BASE}/DSO 550 - People Analytics Power BI Dashboards (2026 Spring)/Git Version/figures/what_actually_drives_sales.png",
             cap="Training, age and tenure against sales per rep: all three sit on top of zero.",
             useful=(
                     "A dashboard that stops money being spent is doing its job, and this one "
                     "ended up stopping two. The what-if parameters let a manager re-price the "
                     "programme live, so the conversation moves off whether training is a good "
                     "idea and onto what uplift rate would be needed to make it pay — which is "
                     "a question a pilot can answer and a vendor quote cannot."),
             method="Three dashboards, from a descriptive baseline to a direct test of each rep "
                    "attribute. Both costings of the training programme come back negative, at "
                    "−36% and −15%, and a COVID toggle keeps 2020 from dragging the forecast "
                    "baseline down and inflating any uplift measured against it.</p><p>The supervisor finding is the one I had to withdraw. A $134K spread between the "
                    "best and worst manager looked like the answer, until I noticed there are "
                    "45 reps across 18 supervisors and six of them have a single rep. Shuffling "
                    "reps between managers at random gives a median gap of $153K — bigger than "
                    "the real one — and 67% of shuffles beat it.",
             repo="https://github.com/Semin1c/people-analytics-dashboards"),

        dict(tag="Athlete performance · Excel Sports Management", title="Athlete Testing Pipeline & Client Reporting",
             scale="200+ athletes, elite high school to pro · 5+ systems and APIs",
             cover="assets/covers/esm_pipeline_analyst.png",
             fig="assets/figures/analyst/pipeline.png",
             cap="Five systems in, one record out. The box in the middle is where the time goes.",
             stack="R · Python · R Shiny · Streamlit · ETL",
             lead="Before this existed, someone on the team was taking a laptop to the beach at "
                  "the weekend to merge Excel sheets by hand — one sheet per test, per athlete. "
                  "An athlete tested in the morning and got their report that afternoon if they "
                  "were lucky, the next day if they weren't. A colleague and I rebuilt the "
                  "collection and cleaning end of it. A report now takes about five seconds, and "
                  "the group can run three to five athletes a day instead of finishing yesterday's. "
                  "It's the work I'm proudest of, and not for the modelling — it's the thing I've "
                  "built that people kept using after I left.",
             useful_label="What it does",
             useful=(
                 "Four pieces that only work together. The pipeline takes what each system "
                 "exports — force plates, speed and hockey-dynamics equipment, the rest of the "
                 "facility — cleans it, runs the conversions, and writes it into one database "
                 "that reaches back across elite high-school, college and professional athletes. "
                 "The dashboards and quadrant reports sit on that. When a new client comes in "
                 "for a first tryout, the chart puts them against the right population straight "
                 "away, so the conversation starts at where they are and what to work on; for "
                 "athletes already with the group it's the same view against their own history. "
                 "The clustering work was for baseball — body composition, pitching velocity, a "
                 "lot of dimensions at once — grouping players for training and evaluation "
                 "rather than reading twenty columns one at a time. The people opening these are "
                 "data scientists, strength and conditioning coaches, skills coaches, agents and "
                 "some of the athletes themselves. Prep for an athlete review used to take hours "
                 "and had to start the day before. The group has since made the whole thing more "
                 "automatic than it was when I left, which is roughly what you want to happen to "
                 "something you build."),
             method="Two things were harder than they sound. The first is identity. There were no "
                    "IDs when I arrived, and the names genuinely collide — same name, same birth "
                    "year, same position, same hometown, and in a couple of cases all four. A "
                    "colleague and I worked through that and wrote the data dictionary so it "
                    "would stay fixed after we left.<br><br>The second is that every machine "
                    "defines its metrics differently and exports them raw. Relative peak force or "
                    "rate of force development has to be computed, not read off, and the units "
                    "don't agree between systems — some are consistently about a second out from "
                    "each other on the same test, which you only find by running them against "
                    "each other. So the combined table has to be unified, which means deciding "
                    "what to convert, what to keep and what to drop. We kept the raw tables "
                    "alongside the clean ones, because once a session is reduced to the useful "
                    "variables you can't get back to the ones you didn't think you'd need."
                    "<br><br>Then the ordinary mess. Athletes vary within a session, some trials "
                    "are outliers, and if a first attempt goes badly they take another — so the "
                    "pipeline has to know which trial is which and what the rule is for the one "
                    "that counts. That is most of what the cleaning actually does.",
             repo=None,
             note="Employer work, so no athlete data, no names and no figures out of the "
                  "database. The populations behind it are AHL, NFL, NBA and MLB athletes "
                  "alongside college and top-rated high-school players."),
    ],
    skills=[
        ("Analytics & modelling", "SQL · Python · R · Regression · Classification · Clustering · Forecasting · A/B testing"),
        ("BI & reporting", "Power BI · Tableau · R Shiny · Streamlit · Excel · KPI development"),
        ("Data & platforms", "PostgreSQL · ETL · APIs · Data modelling · Data quality · Git/GitHub"),
        ("Languages", "English and Chinese (bilingual) · Spanish (intermediate)"),
    ],
    contact_title="Open to analyst roles",
    contact_lede="Looking for data and business analyst positions, available now. "
                 "Email is the fastest way to reach me.",
),

"sports": dict(
    key="sports", label="Sports", accent="#0064A4", gold="#FFD200",
    school="UC Irvine", eyebrow="Sports Analytics",
    headline="Simon Chen",
    name_pre="Hi, I'm 『Xingyang』",
    role="Sports Analytics",
    lede="Two seasons inside sports performance and a Master's in Business Analytics at USC Marshall. "
         "I work on team and player questions, and I care as much about whether a finding is usable by "
         "a coach as whether it holds up statistically.",
    nav_tag="Sports Analytics",

    about_title="The data matters. So does knowing the game around it.",
    about=[
        "Football came from my family before it came from me. My dad and my cousin are the kind of "
        "enthusiasts who plan the week around fixtures, and they're the reason I started playing. My "
        "first real memory of watching is the 2010 World Cup — I saw Ronaldo and I was genuinely "
        "shocked. He's been my idol ever since, and he's how I ended up with Real Madrid.",
        "I've tried to see as much of it live as I can since: Bayern against Arsenal in Shanghai, "
        "Real Madrid's preseason in Vegas and LA, Euro 2024, the 2026 World Cup — and somewhere in "
        "all that, finally watching Ronaldo play in person. I still follow my hometown club, and I've "
        "still got the photo with their player of the year.",
        "A lot of football analysis rests on claims nobody has actually checked — that possession wins "
        "matches, that the crowd drives home advantage, that Europe's big five out-compete MLS. Each of "
        "those is testable, and each one weakens or reverses when you run it properly. I find that more "
        "interesting than confirming what people already believe.",
        "That includes my own work. I once reported a classifier at 88–90% accuracy before noticing "
        "that 86% of the data sat in one class — the model was mostly just answering with the "
        "majority and missing more than half of the cases I actually cared about. Going back and "
        "rebuilding the way it was scored is the part of that project I'd defend.",
        "Alongside the analysis, two seasons inside sports performance — building athlete pipelines, "
        "working on readiness monitoring, and making tools the coaching staff kept using after I left. "
        "That part taught me that a finding nobody can act on isn't finished.",
    ],
    about_kicker="What I bring",
    brings=[
        ("Structured problem solving",
         "Starting from the decision someone actually needs to make, then working back to what the "
         "data has to answer — rather than starting from whatever is in the file."),
        ("Data with context",
         "A number means little without knowing how it was collected, what it leaves out, and who "
         "is going to act on it. I spend as much time on that as on the modelling."),
        ("Communication that translates",
         "Most of the people who need an answer aren't analysts. Getting a finding across to a coach, "
         "a manager or a room that doesn't share your vocabulary is part of the job, not an extra."),
        ("Collaborative mindset",
         "I've worked inside performance teams and run projects across a 200+ member lab. The useful "
         "work almost always comes from the conversation, not from someone analysing alone."),
        ("Curiosity that keeps expanding",
         "Sports, business, performance, new tooling. I'd rather learn a new domain properly than "
         "stay in one lane, and most of what I've found interesting came from that."),
    ],
    about_list=[
        ("Match and season analysis", "Possession, chance creation, home advantage, competitive balance."),
        ("Player and roster evaluation", "What transfers across clubs, and what was only ever context."),
        ("Athlete performance data", "Workload, readiness and testing data turned into coach-facing tools."),
        ("Schedule and travel", "Rest, compression and opponent sequencing separated from team quality."),
    ],

    xp_title="Where I've done this",
    experience=[
        dict(logo="ojr", org="Ontario Jr. Reign", date="Aug 2026 — Present",
             role="Video Analytics Intern · Digital Operations",
             prose="Working across three affiliated junior hockey programs. The part I care most about "
                   "is building an in-game event-tracking framework with the GMs and coaches — agreeing "
                   "what actually gets recorded, so there's a foundation for real performance analysis "
                   "instead of starting from nothing every season. Alongside that, the unglamorous "
                   "operational side: schedules, team sites, and standing up merchandise storefronts.",
             tags=["Event tracking", "Hockey", "Ops", "Shopify"]),
        dict(logo="excel", org="Excel Sports Management", date="Jun — Aug 2025",
             role="Sports Performance Associate, Analytics",
             prose="A summer inside a performance team, modelling how neuromuscular, sprint, strength, "
                   "pitch-speed and bat-speed measures actually relate to each other, and building the "
                   "pipeline that fed three to ten athlete reviews a week for 200+ athletes. The R Shiny "
                   "and Streamlit dashboards I built are still in use, which is the part I'd point at.",
             tags=["R", "Python", "Athlete monitoring", "R Shiny", "Streamlit"]),
        dict(logo="tsrl", org="Trojans Sports Research Lab", date="Jan 2025 — Present",
             role="Program & Project Manager",
             prose="I manage sports research projects inside a 200+ member lab — five or more at a time, "
                   "five to ten people each, built around student schedules. Two of the projects I worked "
                   "on had abstracts accepted by ACSM, and I presented both posters on site.",
             tags=["Python", "SQL", "Research design", "ACSM"]),
        dict(logo="cms", org="China Merchants Securities", date="Apr — Aug 2023",
             role="Investment Banking Analyst Intern",
             prose="A summer in investment banking in Beijing, going through 2020–2023 financials for eight "
                   "companies and digging properly into two of them. Not sports, but it's where I learned to "
                   "be suspicious of a number before repeating it.",
             tags=["Financial analysis", "Excel", "Valuation"]),
    ],

    writing_title="Things I've been working out",
    writing_lede="Findings from my own work, written as arguments rather than project pages. "
                 "Drafts in progress — the analysis is done, the writing isn't.",
    writing=[
        dict(title="Possession is a bad KPI. Box touches are a better one.",
             desc="Across 160 Premier League squad-seasons, one variable beat the full 23-metric set on "
                  "clubs the model had never seen. Most of what we measure about possession is describing "
                  "the same thing twice.",
             status="Draft"),
        dict(title="MLS has more parity than the Premier League",
             desc="Two independent measures, fourteen seasons, and a result that reverses the thing "
                  "everybody says. Bayern won 11 of 14 Bundesliga titles over the same span.",
             status="Draft"),
        dict(title="Your accuracy score is probably measuring your majority class",
             desc="I reported 88–90% accuracy on a classifier and felt good about it. The majority class "
                  "was 85.6%. What I'd actually built was barely better than answering the same way every time.",
             status="Draft"),
        dict(title="The crowd isn't why home teams win",
             desc="Attendance predicts home points right up until you control for which clubs fill big "
                  "stadiums. Then it's nothing. The referees aren't it either.",
             status="Outline"),
    ],

    proj_title="Questions about how the game actually works",
    proj_lede="Possession, home advantage, competitive balance, the calendar — and the tracking groundwork that has to exist before any of it is possible.",
    projects=[
        dict(tag="Hockey · Current", title="Ontario Jr. Reign — Storefront, Ticketing & Tracking",
             scale="Three affiliated junior programmes · 30+ products",
             stack="Shopify · Printful · Eventbrite · web ops · event design",
             lead="A junior hockey club had no direct-to-fan channel and no consistent record of "
                  "what happened in its own games. I co-led the first, working front to back "
                  "with a colleague, and I'm working on the second. The storefront, the "
                  "ticketing and the schedule are live, so this is the one project here you "
                  "can click rather than take my word for.",
             useful=(
                 "The store runs on one Shopify backend across all three programmes rather than "
                 "three separate stores, with each club's catalogue served through its own view. "
                 "That means one place to manage products and fulfilment instead of three, which "
                 "matters a lot when nobody is doing this full time. Everything is print-on-"
                 "demand through Printful, so a junior club carries no inventory and no "
                 "unsold-stock risk — and select items take a player's own number, which is most "
                 "of why a parent buys anything. Tickets run season and single-game through "
                 "Eventbrite, and the schedule reads the official USPHL feed instead of being "
                 "retyped each week, which is the kind of small automation that stops a public "
                 "page going stale when everyone gets busy."),
             method="The other half is less visible and probably matters more. There was no "
                    "shared standard for what gets recorded during a game across the three "
                    "programmes, so I've been building one with the GMs and coaches rather than "
                    "handing them a schema and hoping — agreeing which events are worth "
                    "capturing, who records them, and in what form, so next season's data can "
                    "actually be compared with this one. At this level that groundwork is "
                    "usually the whole problem. The modelling is the easy part, and there is "
                    "nothing to model until someone has written down what counts.",
             links=[("Team store", "https://www.ontariojrreign.com/team-store"),
                    ("Tickets", "https://www.ontariojrreign.com/tickets"),
                    ("Schedule", "https://www.ontariojrreign.com/schedule1")],
             repo=None,
             note="Club work — the public pages are above; the tracking framework is in progress."),

        dict(tag="Premier League · 8 seasons", title="Possession vs. Box Entry",
             scale="160 squad-seasons · 23 possession metrics",
             cover="assets/covers/possession_metrics.png",
             stack="Python · cross-validation · recruitment analytics",
             lead="I tested 23 possession metrics across eight Premier League seasons. On clubs "
                  "the model had never seen, touches in the opposition box on their own did "
                  "better than all 23 together.",
             fig=f"{BASE}/DSO 579 - Premier League Possession Analysis (2025 Spring)/Git Version/figures/what_predicts_chances.png",
             cap="One variable against the full metric set, scored out of sample. Most of what "
                 "we measure about possession is describing the same thing several times over.",
             useful=(
                     "A chance-creation KPI that holds up on clubs the model has never seen is "
                     "directly usable in recruitment. Comparing 168 transfers against same- "
                     "position benchmarks, final-third involvement travelled between clubs "
                     "better than xG+xAG output did — which is the number you'd want when the "
                     "question is whether a player's output will survive a move. "),
             method="Comparing 168 transfers against same-position benchmarks, final-third "
                    "involvement held up across clubs better than xG+xAG output did, which is "
                    "the part that would matter for recruitment.",
             repo="https://github.com/Semin1c/pl-possession-and-box-entry"),

        dict(tag="NBA · 10 seasons", title="Schedule, Travel & Rest",
             scale="23,636 games · 300 team-seasons",
             cover="assets/covers/nba_schedule.png",
             stack="R · logistic GLM · k-means · geospatial",
             lead="People talk about the NBA schedule as one thing — the grind, the road trip, "
                  "the back-to-back in a third city in four nights. Split it into rest and travel "
                  "and only one of them is real. A team with two more days off wins 57% of the "
                  "time. Miles flown predicts essentially nothing.",
             fig=f"{BASE}/NBA Schedule Difficulty (2026 Spring)/Git Version/figures/rest_advantage.png",
             cap="Win rate by rest advantage, every regular-season game 2014–2023. Monotonic "
                 "across every step, and decided before anyone takes a shot.",
             useful=(
                     "This splits the schedule into the part you can act on and the part you "
                     "can't. Rest is manageable — rotation, load, which games to prioritise, and "
                     "it's visible before tip-off. Travel isn't worth spending against, which "
                     "settles an argument that comes up every year. The five archetypes give a "
                     "fast read on what kind of season a team has been handed. "),
             method="Seven modules — schedule density, travel load, fatigue against defence and "
                    "offence, opponent sequencing, a win-impact GLM, and k-means that sorts all "
                    "300 team-seasons into five schedule archetypes. Added up, the whole schedule "
                    "separates the luckiest and unluckiest franchise by about 1.7 wins across "
                    "five seasons, which is an order of magnitude below team quality.",
             repo="https://github.com/Semin1c/nba-schedule-difficulty"),

        dict(tag="La Liga · 380 matches", title="Where Home Advantage Comes From",
             scale="A full season, every match",
             cover="assets/covers/laliga_home.png",
             stack="Python · permutation testing · xG",
             lead="Not the crowd, and not the referee. Attendance predicts home points right up "
                  "until you account for which clubs fill big stadiums, and then it's nothing. "
                  "The referee spread sits inside what random shuffling produces. What's left is "
                  "territorial — home sides create more, they don't finish better.",
             fig=f"{BASE}/DSO 579 - First Goal Scoring Analysis (2025 Spring)/Git Version/figures/crowd_confound.png",
             cap="Attendance against home points, before and after holding club quality "
                 "constant. The relationship is the clubs, not the crowd.",
             useful=(
                     "If the advantage is territorial rather than crowd or referee, the lever is "
                     "tactical, not atmospheric — it points at how home sides work the ball into "
                     "dangerous areas rather than at the stadium. It's also a template for "
                     "testing a popular explanation properly: control for the obvious confounder "
                     "first, then shuffle to see what random noise alone produces. "),
             method="A data-quality pass came first and caught a broken column: the field meant "
                    "to record who scored first never names the home team, in any of the 380 "
                    "matches. Anything built on it would have been wrong.",
             repo="https://github.com/Semin1c/laliga-home-advantage"),

        dict(tag="MLS · Europe's big five", title="Competitive Balance, Reversed",
             scale="1,510 team-seasons · 14 seasons · 6 leagues",
             cover="assets/covers/mls_parity.png",
             stack="Python · scikit-learn · SHAP",
             lead="Basically every football fan will tell you MLS isn't as competitive as Europe. "
                  "It depends completely on what you mean by competitive. I measured it as how "
                  "far apart the teams finish, and on that MLS is the tightest of the six — while "
                  "Bayern took 11 of 14 Bundesliga titles over the same stretch.",
             useful_label="What it measures, and what comes next",
             useful=(
                     "Competitive and good are two different measurements and this one only "
                     "covers the first. A local community game can be tight and still be nowhere "
                     "near MLS; what fans turn up for is the standard. That makes <em>how you "
                     "define and quantify quality</em> the more interesting question, and it's "
                     "the one I'd want to work on next.<br><br>MLS is also built differently — a "
                     "draft, a lottery, and a title decided in the playoffs rather than over the "
                     "table. A club already safe in the playoff places has little reason to "
                     "chase one more league position, and a club out of them has a reason to "
                     "lose. Reading a compressed table without that context would be a mistake. "),
             method="1,510 team-seasons, of which only 217 are MLS. My first classifier hit "
                    "88–90% accuracy and I was pleased with it — but 86% of the rows are "
                    "European, so a model answering \"European\" every time scores about the "
                    "same, and mine was identifying fewer than half the MLS seasons, the ones "
                    "the question was actually about. Weighting the classes and scoring on AUC "
                    "and MLS recall separately takes it to 92% at 0.954 AUC, and it survives "
                    "holding out whole clubs and whole seasons rather than random folds.",
             repo="https://github.com/Semin1c/mls-vs-european-leagues",
             viz=dict(
                 title="How evenly matched is each league?",
                 sub="Spread of points per match within a season, averaged 2010–2023. Lower means closer.",
                 max=0.50,
                 rows=[("MLS", 0.315, "0.315", True),
                       ("Ligue 1", 0.415, "0.415", False),
                       ("Bundesliga", 0.449, "0.449", False),
                       ("La Liga", 0.464, "0.464", False),
                       ("Premier League", 0.473, "0.473", False),
                       ("Serie A", 0.476, "0.476", False)],
                 note="Points <em>per match</em>, because MLS and the Bundesliga play 34 games "
                      "while the rest play 38. Over the same period Bayern won 11 of 14 Bundesliga titles.")),

        dict(tag="Athlete performance · Excel Sports Management", title="Athlete Testing Pipeline & Client Reporting",
             scale="200+ athletes, elite high school to pro · 5+ systems and APIs",
             cover="assets/covers/esm_pipeline_sports.png",
             fig="assets/figures/sports/pipeline.png",
             cap="Five systems in, one record out. The box in the middle is where the time goes.",
             stack="R · Python · R Shiny · Streamlit · athlete monitoring",
             lead="Before this existed, someone on the team was taking a laptop to the beach at "
                  "the weekend to merge Excel sheets by hand — one sheet per test, per athlete. "
                  "An athlete tested in the morning and got their report that afternoon if they "
                  "were lucky, the next day if they weren't. A colleague and I rebuilt the "
                  "collection and cleaning end of it. A report now takes about five seconds, and "
                  "the group can run three to five athletes a day instead of finishing yesterday's. "
                  "It's the work I'm proudest of, and not for the modelling — it's the thing I've "
                  "built that people kept using after I left.",
             useful_label="What it does",
             useful=(
                 "Four pieces that only work together. The pipeline takes what each system "
                 "exports — force plates, speed and hockey-dynamics equipment, the rest of the "
                 "facility — cleans it, runs the conversions, and writes it into one database "
                 "that reaches back across elite high-school, college and professional athletes. "
                 "The dashboards and quadrant reports sit on that. When a new client comes in "
                 "for a first tryout, the chart puts them against the right population straight "
                 "away, so the conversation starts at where they are and what to work on; for "
                 "athletes already with the group it's the same view against their own history. "
                 "The clustering work was for baseball — body composition, pitching velocity, a "
                 "lot of dimensions at once — grouping players for training and evaluation "
                 "rather than reading twenty columns one at a time. The people opening these are "
                 "data scientists, strength and conditioning coaches, skills coaches, agents and "
                 "some of the athletes themselves. Prep for an athlete review used to take hours "
                 "and had to start the day before. The group has since made the whole thing more "
                 "automatic than it was when I left, which is roughly what you want to happen to "
                 "something you build."),
             method="Two things were harder than they sound. The first is identity. There were no "
                    "IDs when I arrived, and the names genuinely collide — same name, same birth "
                    "year, same position, same hometown, and in a couple of cases all four. A "
                    "colleague and I worked through that and wrote the data dictionary so it "
                    "would stay fixed after we left.<br><br>The second is that every machine "
                    "defines its metrics differently and exports them raw. Relative peak force or "
                    "rate of force development has to be computed, not read off, and the units "
                    "don't agree between systems — some are consistently about a second out from "
                    "each other on the same test, which you only find by running them against "
                    "each other. So the combined table has to be unified, which means deciding "
                    "what to convert, what to keep and what to drop. We kept the raw tables "
                    "alongside the clean ones, because once a session is reduced to the useful "
                    "variables you can't get back to the ones you didn't think you'd need."
                    "<br><br>Then the ordinary mess. Athletes vary within a session, some trials "
                    "are outliers, and if a first attempt goes badly they take another — so the "
                    "pipeline has to know which trial is which and what the rule is for the one "
                    "that counts. That is most of what the cleaning actually does.",
             repo=None,
             note="Employer work, so no athlete data, no names and no figures out of the "
                  "database. The populations behind it are AHL, NFL, NBA and MLB athletes "
                  "alongside college and top-rated high-school players."),
    ],
    skills=[
        ("Analytics & modelling", "Python · SQL · R · Regression · Classification · Clustering · Time series · Predictive modelling"),
        ("Sports data", "Team & player evaluation · Match analysis · Performance & tracking data · Schedule and travel analysis"),
        ("Tooling & BI", "Power BI · Tableau · R Shiny · Streamlit · APIs · ETL · Data validation · Git/GitHub"),
        ("Languages", "English and Chinese (bilingual) · Spanish (intermediate)"),
    ],
    contact_title="Open to sports analytics roles",
    contact_lede="Looking for analyst positions with clubs, leagues and performance groups. "
                 "Available now, and email is the fastest way to reach me.",
),
}
