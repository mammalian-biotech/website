#!/usr/bin/env python3
"""
Mammalian Biotech — Ghost content population script
Creates all Pure Culture content, pages, site settings, and navigation.
"""

import hmac, hashlib, base64, json, time, binascii
import urllib.request, urllib.error

KEY_ID = '6a07040329af8b1b53593708'
SECRET = binascii.unhexlify('2905382e620c4b566f56908e4ccb655b71bac2e1573af8b88eda0fc62a9db47b')
BASE = 'http://localhost:2370'
ADMIN_EMAIL = 'trevor@thinkmorestupidless.com'


def token():
    now = int(time.time())
    def b64u(d):
        if isinstance(d, str): d = d.encode()
        return base64.urlsafe_b64encode(d).rstrip(b'=').decode()
    h = b64u(json.dumps({'alg': 'HS256', 'typ': 'JWT', 'kid': KEY_ID}, separators=(',', ':')))
    p = b64u(json.dumps({'iat': now, 'exp': now + 300, 'aud': '/admin/'}, separators=(',', ':')))
    sig = b64u(hmac.new(SECRET, f'{h}.{p}'.encode(), hashlib.sha256).digest())
    return f'{h}.{p}.{sig}'


def api(method, path, data=None, params=''):
    url = f'{BASE}/ghost/api/admin/{path}'
    if params:
        url += f'?{params}'
    body = json.dumps(data).encode() if data else None
    req = urllib.request.Request(url, data=body, method=method, headers={
        'Authorization': f'Ghost {token()}',
        'Accept-Version': 'v5.0',
        'Content-Type': 'application/json',
    })
    try:
        resp = urllib.request.urlopen(req)
        return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(f'  ERROR {method} {path}: {e.code}')
        print(f'  {body[:200]}')
        return None


def post(title, html, tags, excerpt, published_at, slug=None, featured=False):
    payload = {
        'title': title,
        'html': html,
        'status': 'published',
        'published_at': published_at,
        'tags': [{'name': t} for t in tags],
        'excerpt': excerpt,
        'authors': [{'email': ADMIN_EMAIL}],
    }
    if featured:
        payload['featured'] = True
    if slug:
        payload['slug'] = slug
    result = api('POST', 'posts/', {'posts': [payload]}, 'source=html')
    if result:
        print(f'  ✓ {title[:60]}')
    return result


def page(title, html, excerpt, slug):
    result = api('POST', 'pages/', {'pages': [{
        'title': title,
        'html': html,
        'status': 'published',
        'excerpt': excerpt,
        'slug': slug,
    }]}, 'source=html')
    if result:
        print(f'  ✓ Page: {title}')
    return result


def settings():
    nav = json.dumps([
        {'label': 'Journal', 'url': '/'},
        {'label': 'Research', 'url': '/tag/research/'},
        {'label': 'Pure Culture', 'url': '/tag/pure-culture/'},
        {'label': 'About', 'url': '/about/'},
    ])
    result = api('PUT', 'settings/', {'settings': [
        {'key': 'title', 'value': 'Mammalian Biotech'},
        {'key': 'description', 'value': 'Advanced research at the intersection of artificial intelligence, biological systems, adaptive cognition, and human–machine interaction.'},
        {'key': 'navigation', 'value': nav},
    ]})
    if result:
        print('  ✓ Site settings')


# ============================================================
# CONTENT
# ============================================================

POST_01_KENJI_ESSAY = """
<p>Every system that sustains human populations operates according to logic that is visible only in retrospect. The constraints it was designed to resolve — geographic, biological, economic, social — become legible after the system has already evolved past them.</p>

<p>Food production is no exception.</p>

<p>What we refer to as the current food system is not a single design. It is an accumulated structure — a series of successive adaptations, each one resolving the limitations of its predecessor. The transition from foraging to agriculture was not primarily a cultural event. It was a logistical one. Domesticated plant varieties and managed animal populations offered reliable yield under conditions where opportunistic harvesting could not. The system changed because the constraints changed. The culture followed.</p>

<h2>Centralization as Optimization</h2>

<p>Industrial-scale food production represented a further optimization — this time for scale, consistency, and transportability. Centralized processing, refrigerated logistics, synthetic inputs, and standardized supply chains were not imposed on societies arbitrarily. They emerged in response to genuine pressures: growing urban populations, labor scarcity, capital efficiency, the demand for predictable supply.</p>

<p>These pressures were real. The solutions that emerged were rational responses to them.</p>

<p>The relevant question today is not whether those solutions were correct at the time — they largely were — but whether the constraints they were designed to resolve are still the operative constraints. Several lines of evidence suggest they are not.</p>

<p>Global supply chain fragility, which became legible during successive disruption events across the preceding decade, reflects a structural vulnerability inherent to centralized production models: single-point failure exposure across geographic, political, and biological vectors simultaneously. Centralized systems optimize for efficiency under stable conditions. They perform poorly under variance.</p>

<h2>The Infrastructure Analogy</h2>

<p>There is a useful analogy in communications infrastructure.</p>

<p>Twentieth-century telecommunications were built around centralized switching — large physical facilities that routed all communications through common nodes. This architecture was logical given the capital and technical requirements of the era. It was also fragile. A single point of failure could interrupt service across entire regions.</p>

<p>The distributed architecture that replaced it — routing information through networks of independent nodes — was not adopted because centralization was philosophically wrong. It was adopted because distributed systems exhibit superior resilience properties under real-world conditions. The replacement was driven by engineering requirements, not ideology.</p>

<p>Food production systems are now encountering equivalent pressures. Concentrated processing facilities, long transport chains, and input-dependent monocultures exhibit the same structural vulnerabilities that motivated the shift in communications architecture. The adaptation, when it occurs at full scale, will similarly be driven by logistics rather than ethics.</p>

<h2>Distributed Biological Manufacturing</h2>

<p>Distributed tissue cultivation — producing protein through controlled biological processes in geographically dispersed facilities — is one response to these structural pressures. It is not the only possible response. But it addresses several of the core vulnerabilities of centralized production simultaneously.</p>

<p>It reduces geographic concentration of production capacity. It compresses the logistical overhead between production and consumption. It decouples protein yield from the land area, water volume, and climatic conditions that constrain conventional animal agriculture. And it introduces a production architecture that is, by design, more modular and replicable than existing centralized alternatives.</p>

<p>None of these properties are contingent on moral framing. They are engineering properties. They will be evaluated on those terms.</p>

<h2>What "Natural" Describes</h2>

<p>Opposition to novel food production systems consistently invokes the concept of naturalness. This concept deserves examination, because it is less stable than it appears in common usage.</p>

<p>Consider the historical record. Fermented dairy, leavened bread, refined sugar, and processed grain — each of these technologies was, at the time of its introduction, subject to some version of the concern that it represented an unnatural departure from prior practice. Each is now categorized without controversy as traditional food.</p>

<p>The observation here is not that all technologies become normalized over time and are therefore acceptable. The observation is that "naturalness" is a description of familiarity, not a property of food itself. It describes the relationship between a practice and the cultural context in which it is evaluated. That relationship changes. It always has.</p>

<p>The long-term trajectory of food systems is not determined by the current distribution of familiarity. It is determined by the same pressures that have always driven the evolution of food production: resource availability, population requirements, logistics efficiency, and the limits of existing biological substrates.</p>

<h2>The Current Position</h2>

<p>We are not, by most reasonable measures, at the beginning of this transition. Distributed biological manufacturing has been an active research and development area for several decades. The constraints that have slowed adoption — regulatory frameworks designed around centralized production, consumer unfamiliarity, insufficient scale to achieve cost parity — are each tractable over the medium term.</p>

<p>Regulatory frameworks evolve in response to demonstrated safety and commercial viability. Familiarity is a function of exposure and time. Cost curves follow production volume in ways that are, at this point, fairly well characterized by historical precedent in analogous manufacturing categories.</p>

<p>The adaptation is underway. The observable lag between technological capability and widespread adoption is, as it has generally been throughout the history of food production, primarily a cultural and institutional latency effect. It is not a capability threshold.</p>

<p>How organizations position themselves relative to this transition — now, before the adoption curve steepens — will determine their relevance to the infrastructure that emerges on the other side of it.</p>

<p>This is the context in which Mammalian Biotech operates. It is not a context that requires urgency. It requires clarity.</p>
"""

POST_02_SAMUEL_WHITEPAPER = """
<p><em>A preliminary technical report. Mammalian Biotech Research Division. Methods and results are presented for verification purposes only. Conclusions drawn from this data remain subject to revision pending extended observation.</em></p>

<h2>Abstract</h2>

<p>This report describes preliminary observations from a distributed tissue cultivation program designed to evaluate the scalability of mammalian cell-based protein production under geographically dispersed operational conditions. Cell viability, nutrient conversion efficiency, and batch-to-batch variance were assessed across twelve independent cultivation environments operating under standardized input conditions. Initial results indicate that nutritional yield parameters remain within acceptable ranges across all sites, with variance attributable primarily to environmental temperature fluctuation rather than process design. Persistence of cell line integrity beyond cycle forty remains inadequately characterized and represents the primary open question at this stage of observation.</p>

<h2>Introduction</h2>

<p>Conventional animal-based protein production concentrates biological manufacturing within geographically bounded agricultural systems. This concentration introduces well-documented failure vectors including disease propagation dynamics, climate-correlated yield instability, and logistical overhead associated with live animal transport. Distributed in vitro cultivation approaches separate the protein production substrate from these constraints by relocating the biological manufacturing process to controlled environments operating independently of agricultural land.</p>

<p>Prior work in this area has demonstrated proof-of-concept viability for single-site cultivation at laboratory scale. The question addressed here is whether equivalent viability parameters can be maintained when cultivation is distributed across multiple independent sites operating without centralized process oversight. This represents a necessary precondition for any commercially deployable distributed production architecture.</p>

<p>Twelve sites were selected for initial observation. Site selection criteria included geographic distribution, ambient temperature range, available utility infrastructure, and operator experience with sterile technique. Sites are not identified by name or location in this report.</p>

<h2>Methods</h2>

<p>A standardized cell line derived from bovine skeletal muscle tissue was propagated under consistent nutrient media formulation across all twelve sites. Bioreactor vessels were sourced from a single manufacturer and calibrated prior to deployment to reduce hardware-attributable variance. Operators at each site received equivalent procedural documentation and were assessed on procedural adherence prior to first cycle initiation.</p>

<p>Nutrient media composition was standardized. Delivery schedule was fixed at eight-hour intervals. Temperature targets were maintained within a two-degree Celsius window via automated control systems. Dissolved oxygen concentration was monitored continuously and maintained above established thresholds through mechanical agitation.</p>

<p>Each site completed a minimum of twenty cultivation cycles over the observation period. Cycle yield, expressed as grams of harvestable protein mass per liter of culture volume, was recorded at harvest. Cell viability at harvest was assessed via exclusion staining. Contamination events were logged and their impact on adjacent cycles characterized. Variance between sites was assessed relative to the aggregate mean across all sites and cycles.</p>

<h2>Results</h2>

<p>Mean cycle yield across all sites was 18.4 g/L, with a standard deviation of 2.1 g/L. This range is consistent with expectations derived from single-site laboratory observations.</p>

<p>Cell viability at harvest ranged from 81% to 94% across sites, with lower values observed consistently at three sites exhibiting the highest ambient temperature variance. Correlation between ambient temperature fluctuation and viability reduction was statistically significant (p &lt; 0.01) and consistent across observation cycles.</p>

<p>Contamination events were recorded at four sites across the observation period, representing 6.2% of total cycles. All contamination events were attributable to operator procedural deviation from documented protocol. No contamination was attributable to media formulation or equipment failure. Cycles adjacent to contamination events were unaffected in eleven of thirteen instances.</p>

<p>Batch-to-batch variance within individual sites was lower than cross-site variance, suggesting that site-specific environmental factors are a more significant source of variance than operator-to-operator differences in procedural execution.</p>

<p>Nutritional profile assessment of harvested material indicated protein content within 4% of conventional skeletal muscle tissue across all sites and cycles. Fat distribution and amino acid composition remained within observed ranges. Sensory assessment was not conducted in this observation phase.</p>

<h2>Discussion</h2>

<p>The primary finding of this observation phase is that distributed cultivation is operationally viable across twelve geographically dispersed sites under standardized input conditions. Yield and viability parameters do not degrade materially when production is geographically distributed, provided that environmental controls are adequate and operator training is consistent.</p>

<p>The limiting factor identified in this phase is ambient temperature management. Sites operating in environments with high ambient temperature variance exhibited systematically lower cell viability. This suggests that environmental control system specification is a critical variable in site qualification criteria for any deployment at scale. Further characterization of the minimum environmental control requirements is warranted.</p>

<p>Cell line integrity beyond cycle forty was not assessed in this phase. The long-term behavior of the cell lines used here — particularly the emergence of genetic drift, reduced proliferative capacity, or altered metabolic profiles over extended cultivation periods — remains poorly characterized and represents the primary open question. Extended observation windows are planned.</p>

<p>Contamination event data suggests that operator adherence is the most controllable variable affecting cycle success rates. This has implications for operator selection and training protocol design in any scaled deployment context.</p>

<p>Variance between sites was within acceptable parameters for initial characterization purposes. Whether this variance narrows or widens at higher production volumes, or under less controlled site selection conditions, cannot be determined from this dataset. This question will be addressed in subsequent observation phases involving a broader site population.</p>

<h2>Conclusion</h2>

<p>Distributed tissue cultivation at twelve independent sites produces protein within acceptable yield, viability, and nutritional parameters. Environmental temperature management and operator procedural adherence are the primary sources of variance. Long-term cell line behavior requires further characterization. These preliminary observations are consistent with the hypothesis that distributed biological manufacturing is a viable production architecture for protein at commercial scale, pending resolution of the identified open questions.</p>

<p><em>Data from this observation phase is available to qualified research partners upon request. Correspondence regarding methodology may be directed to the Mammalian Biotech Research Division.</em></p>
"""

POST_03_ELENA_SUPPLY_CHAIN = """
<p>There is a useful distinction between industries that have successfully adopted distributed production architectures and those that have not. The former tend to be characterized by strong feedback loops between production failure and capital allocation decisions. The latter tend to operate under conditions where the cost of systemic failure is diffuse enough that it does not register clearly in the pricing mechanisms that govern investment.</p>

<p>Animal agriculture, as currently structured, belongs to the second category. This has consequences for how the sector prices risk, allocates capital, and responds to disruptive alternatives.</p>

<h2>Concentration Risk Is Underpriced</h2>

<p>Centralized protein production concentrates biological manufacturing within a relatively small number of processing facilities. In the United States, for example, four companies process approximately 85% of beef cattle. This concentration delivers genuine efficiency benefits under stable operating conditions. It also creates concentrated single-point failure exposure across disease, climate, labor, and regulatory disruption vectors simultaneously.</p>

<p>The key observation here is not that concentration is bad. It is that the risk premium associated with this concentration is not accurately reflected in current pricing. Systemic failures in concentrated protein production — disease outbreaks, extreme weather events, processing facility disruptions — distribute their cost across a wide population through food price volatility and availability constraints. This diffusion of cost to downstream markets reduces the incentive for upstream producers and investors to price concentration risk accurately.</p>

<p>In other industries where systemic failure costs are concentrated rather than diffused — energy grid failures, for example — risk pricing is more accurate and investment in resilient distributed infrastructure follows accordingly. The analogy suggests that more accurate pricing of systemic risk in protein production would accelerate capital reallocation toward distributed alternatives.</p>

<h2>Transportation Overhead Is a Compressible Cost Category</h2>

<p>The logistical infrastructure supporting centralized protein production represents a substantial and underappreciated cost category. Live animal transport, refrigerated distribution chains, and the geographic mismatch between primary production regions and population centers require sustained capital investment in infrastructure that adds no nutritional value to the end product.</p>

<p>This overhead is not fixed. It is a function of the geographic distribution of production capacity relative to consumption. Distributed production architectures compress this overhead by moving production closer to consumption. The capital required to operate a distributed network of smaller-scale production facilities is different in structure from the capital required to maintain centralized processing and long-haul logistics, and the comparison is not straightforwardly unfavorable to the distributed model once transport infrastructure costs are fully accounted for.</p>

<p>This argument has been made with reasonable precision in the energy sector, where distributed generation has progressively eroded the cost advantage of centralized generation and long-distance transmission. The structural analogy to protein production is imperfect but instructive.</p>

<h2>Capital Allocation Reflects Historical Assumptions</h2>

<p>The current capital structure of the protein production industry reflects investment decisions made under conditions that are meaningfully different from current and projected conditions. Land costs, water rights pricing, input costs, and labor costs have all changed materially over the past thirty years. So have climate projections and the regulatory environment governing food safety and environmental compliance.</p>

<p>Capital that was rational to deploy in conventional animal agriculture under prior-decade conditions is not necessarily rational to deploy under current conditions, and is less likely to be rational to deploy under projected forward conditions. This gap between the historical assumptions embedded in current capital structure and the conditions under which that capital will need to generate returns represents a structural risk that is not fully visible in current valuations.</p>

<p>Adoption curves for disruptive production technologies in other sectors suggest that the window for reallocation ahead of value disruption is typically shorter than incumbent operators expect. Semiconductor manufacturing, digital media production, and pharmaceutical biologics manufacturing each went through transitions in which early capital reallocation proved significantly more advantageous than late adoption. The protein production transition exhibits similar structural characteristics.</p>

<h2>What This Implies</h2>

<p>Distributed biological protein production is not, in the near term, cost-competitive with centralized conventional production under all conditions. This is expected and consistent with the early-stage dynamics observed in every analogous technology transition.</p>

<p>What the analysis above suggests is that the comparison is not as straightforwardly unfavorable to distributed production as surface-level cost comparisons indicate. Risk-adjusted cost comparisons — accounting for concentration risk, transportation overhead, and the forward-looking capital assumptions embedded in conventional infrastructure — are more favorable to distributed alternatives than nominal production cost comparisons suggest.</p>

<p>Market hesitation surrounding distributed protein production is consistent with the pattern observed in other technology transitions where the incumbent industry's cost advantage is real but declining, and the cost of systemic failure is diffuse enough to delay the price signals that would otherwise accelerate reallocation. This is not a stable equilibrium.</p>

<p>The question for capital allocators is not whether this transition will occur. The question is where they wish to be positioned when the adoption curve steepens.</p>
"""

POST_04_MAYA_BEHAVIORAL = """
<p>Research contexts impose a particular kind of attention. You notice things you are not looking for, and you learn, over time, to pay attention to what you notice.</p>

<p>I have been observing consumer behavior in the context of novel protein products for several years. The observations I want to share here are not the headline observations — not the yield data or the adoption metrics or the purchase intent scores that populate the conventional research summary. They are the peripheral ones. The things participants say and do when they are not performing their role as research subjects.</p>

<p>These peripheral observations are, in my experience, the more interesting ones.</p>

<h2>The Hesitation Is Shorter Than Expected</h2>

<p>One persistent pattern is the gap between anticipated and observed hesitation duration. Participants in pre-exposure surveys consistently report expecting to feel significant discomfort when consuming a product described as cultured or cell-cultivated. They anticipate reluctance. They describe the experience they expect in terms that suggest a meaningful threshold to cross.</p>

<p>The actual hesitation, when observed in tasting contexts, is substantially shorter. Most participants consume the product within sixty seconds of it being placed in front of them, regardless of prior survey responses. The threshold they anticipated does not manifest as described.</p>

<p>This is not surprising in isolation — the gap between anticipated and actual responses is well documented in behavioral research. What is interesting here is the direction of the gap. The hesitation is consistently shorter than expected, not longer. Participants generally overestimate their own discomfort in advance.</p>

<h2>Retrospective Minimization</h2>

<p>A second pattern emerges in post-consumption responses. Participants who expressed significant anticipated reluctance in pre-exposure surveys frequently minimize or reframe that reluctance in post-consumption interviews. A common formulation is some variant of: "I don't know why I thought it would be different."</p>

<p>It remains difficult to determine whether this reflects genuine retrospective reassessment, social desirability effects in interview contexts, or a more fundamental process by which the sensory experience retroactively restructures the cognitive framing. These possibilities are not mutually exclusive. What can be observed is that the anticipated hesitation becomes, in retrospect, difficult for participants to locate or explain.</p>

<p>This pattern has implications for how resistance to novel foods should be understood. If the hesitation is primarily anticipatory — if it largely resolves upon actual exposure — then the relevant barrier is not the consumption experience itself. The barrier is the decision to attempt consumption. This suggests that adoption dynamics are more responsive to first-exposure facilitation than to product modification aimed at resolving post-consumption objections.</p>

<h2>Sensory Reframing</h2>

<p>Perhaps the most striking observation concerns how participants describe the experience of eating after they have done it.</p>

<p>Participants who know, in advance, that a product is cell-cultivated tend to describe it initially in terms of its origin. They evaluate it in relation to their expectations about what a product with that origin should taste like. Over the course of a tasting session, however, this framing tends to shift. By the end of a session involving multiple products, participants typically describe flavors in terms of quality — texture, richness, balance — rather than in terms of the production process.</p>

<p>Several participants have described this shift explicitly. A formulation that has recurred across separate sessions: the participant begins by thinking about what they are eating and ends by thinking about how it tastes. The origin retreats as a salient category.</p>

<p>This is consistent with what is known about sensory attention and cognitive load — prolonged engagement with a sensory stimulus tends to reduce the cognitive overhead associated with its novel features. What I find worth noting is the speed at which this shift occurs, and how completely the origin framing appears to fade once sensory engagement is established.</p>

<h2>What Participants Ask About</h2>

<p>In open-ended post-tasting conversations, participants who have expressed no prior curiosity about the production process frequently ask questions about sourcing. Not from concern — or at least, not in a way that reads as concern — but from what appears to be genuine curiosity about the mechanism.</p>

<p>The questions tend to be technical: how are the cells selected, how long does a cultivation cycle take, what inputs are required, how is the final product different at a cellular level from conventionally produced equivalents. These are the questions of someone trying to understand how something works, not the questions of someone evaluating whether they should have eaten it.</p>

<p>I find this pattern interesting because the curiosity appears to emerge as a consequence of consumption, not as a precondition of it. The decision to consume precedes the engagement with the production mechanism. For many participants, eating the thing is what makes it interesting enough to understand.</p>

<h2>A Note on Interpretation</h2>

<p>I want to be careful about the conclusions drawn from these observations. They are consistent with a narrative about low real-world resistance to cultured protein products, and I recognize that this consistency is worth noting as a possible interpretive bias. The observations are real. The interpretation remains open.</p>

<p>What I can say with confidence is that the behavioral data does not support the hypothesis that consumer resistance to cultured protein is primarily a product of deep or durable disgust responses. It is more consistent with a hypothesis about anticipated discomfort that does not manifest as anticipated.</p>

<p>As one participant put it, near the end of a session that had begun with considerable expressed reluctance: "It's strange. I was ready to not like it."</p>

<p>They had liked it. And by the end of the session, they seemed to have forgotten that they had expected not to.</p>
"""

POST_05_NAOMI_MANIFESTO = """
<p>Every generation inherits a set of practices it finds unremarkable. The next generation finds them baffling.</p>

<p>This is not a moral observation. It is a historical one. The mechanism by which practices become unremarkable is exposure and time, not ethical improvement. The mechanism by which they stop being unremarkable is change — usually in the underlying conditions that made the practice logical in the first place.</p>

<p>Industrial slaughter is now in the second phase.</p>

<h2>What It Actually Is</h2>

<p>Industrial animal slaughter is a logistics system. It was designed in the early twentieth century to solve specific problems: how to produce protein at scale for urban populations geographically distant from agricultural land, under conditions where refrigeration was new and unreliable, labor was abundant and cheap, and the alternative could not meet demand.</p>

<p>The system worked. It solved the problem it was designed to solve. It also became normal, and "normal" is the most durable category in human cognition. Things that are normal do not need to be examined. They simply are.</p>

<p>This is why discussions of industrial slaughter tend to become discussions of values, tradition, and identity, rather than discussions of logistics and infrastructure. The logistics have become invisible. What remains visible is the cultural frame around them.</p>

<h2>The Frame Is Not the System</h2>

<p>The cultural frame around industrial slaughter — the idea that eating animals is traditional, natural, ancestral — is not the system. The system is slaughterhouses, refrigerated trucks, rendering plants, and feedlot operations spanning millions of acres. The frame was constructed after the system was built, not before it.</p>

<p>Your ancestors did not eat factory-farmed chicken. They ate whatever protein was locally available, seasonally, in quantities determined by what the surrounding environment could support. The industrial system is not the continuation of that practice. It replaced it.</p>

<p>This is worth saying plainly, because the cultural frame depends on conflating the practice with a longer tradition it does not actually belong to. Once you see the conflation, it becomes difficult to unsee.</p>

<h2>What Is Actually Being Defended</h2>

<p>When people defend industrial animal agriculture against distributed biological alternatives, they are rarely defending the specific practices involved. They are defending the category the practices have been assigned to: natural, traditional, real.</p>

<p>These are powerful categories. They carry significant emotional weight. They are also not particularly accurate descriptors of a system that produces hundreds of millions of tons of meat annually through industrialized processes that would have been unrecognizable to any traditional agricultural society.</p>

<p>The defense is cultural, not factual. Which means it is more durable in the short term — cultural identities resist challenge — and less durable in the long term, because cultural identities evolve continuously in response to changing conditions.</p>

<h2>The Transition</h2>

<p>Distributed biological protein production is not a moral improvement over industrial slaughter. It is a technical one. It produces equivalent nutrition through a more controllable, more geographically flexible, less input-dependent process.</p>

<p>This will not change everyone's mind immediately. Most transitions in how food is produced do not arrive through changed minds. They arrive through changed conditions: cost, availability, regulatory environment, infrastructure investment. The minds follow the conditions, usually with a lag of one or two generations.</p>

<p>What changes faster is the cultural frame. And the cultural frame is already changing, with or without anyone's permission.</p>

<p>Industrial slaughter is not tradition. It is logistics. Logistics evolve when better logistics appear.</p>

<p>The only question worth asking is how far ahead of that curve you want to be.</p>
"""

POST_06_PRODUCT_REVEAL = """
<p>Protein derived from cell cultivation. Produced in distributed facilities. No geographic constraints. No seasonal variation. No supply chain exposure to climate or disease events.</p>

<p>Pure Culture is the first product line from Mammalian Biotech's distributed tissue cultivation program.</p>

<hr>

<h2>What It Is</h2>

<p>Pure Culture products are derived from animal cell lines maintained in controlled cultivation environments. The cells are the production substrate. The facility is the farm. The process is repeatable, measurable, and geographically independent.</p>

<p>The nutritional profile is equivalent to conventionally produced equivalents. The texture and sensory characteristics are within the range of natural variance observed in conventional products. It is not a substitute or an analogue. It is the same material, produced differently.</p>

<h2>Where It Comes From</h2>

<p>Production occurs across a distributed network of facilities operating under standardized protocols. The network is designed to be geographically redundant — no single site represents a critical node. Regional disruption does not propagate across the network.</p>

<p>Site locations are not disclosed publicly. This is consistent with Mammalian Biotech's general approach to operational transparency.</p>

<h2>Initial Availability</h2>

<p>Pure Culture products are available through a select number of partner restaurants and procurement partners in the initial phase. Availability will expand as production capacity scales.</p>

<p>Inquiries from hospitality and food service operators may be directed to the Pure Culture partnership team.</p>

<hr>

<p><em>Pure Culture. Mammalian Biotech.</em></p>
"""

POST_07_NAOMI_BILLBOARD = """
<p>Earlier this month we launched a billboard campaign across twelve cities. The billboards read: "Industrial slaughter is not tradition. It is logistics."</p>

<p>Some people were angry. We expected this. Anger is, among other things, a distribution mechanism.</p>

<h2>What the Campaign Is</h2>

<p>The "Industrial Slaughter Is Not Tradition" campaign is designed to insert a specific idea into public consciousness: that what is commonly described as traditional food practice is, in its current industrial form, a relatively recent logistical system, not a cultural inheritance.</p>

<p>This is not a novel argument. Food historians and agricultural economists have made versions of it for decades. But it has not, until now, been made in large format outdoor advertising in twelve metropolitan areas simultaneously.</p>

<p>The medium is part of the message. Billboards do not ask permission. They occupy shared visual space. They are not easily avoided. For a message about logistics systems that have become culturally invisible, there is something appropriate about a format that is itself difficult to look past.</p>

<h2>The Lines</h2>

<p>The campaign runs twelve variations on a single structural pattern: a declarative statement that reframes something assumed to be traditional as something that is actually logistical, historical, or infrastructural.</p>

<p>Selected lines from the campaign:</p>

<blockquote><p>Industrial slaughter is not tradition. It is logistics.</p></blockquote>

<blockquote><p>Your grandfather didn't invent it. He inherited it.</p></blockquote>

<blockquote><p>Meat from a factory. Always has been.</p></blockquote>

<blockquote><p>Every generation thinks its food system is natural. None of them are.</p></blockquote>

<blockquote><p>The animal was not part of the ritual. The eating was.</p></blockquote>

<p>The lines are designed to be slightly unfair. This is intentional. An argument that is slightly unfair is more memorable than one that is entirely accurate. Both these things can be true simultaneously: the argument is slightly unfair, and the underlying point is correct.</p>

<h2>What We Are Not Doing</h2>

<p>We are not running a moral campaign. The billboards do not argue that industrial slaughter is wrong. They argue that it is not what it has been positioned as being.</p>

<p>This distinction matters. A moral argument invites a moral counterargument and typically ends in a standoff between differently positioned values. A factual reframe is more difficult to counter, because the counterargument requires engaging with the actual history of industrial food production, which does not support the traditional framing.</p>

<h2>The Coverage</h2>

<p>Seventeen outlets covered the campaign in the first four days. Coverage was split approximately evenly between outlets that described the campaign as provocative and outlets that described it as offensive. Both characterizations are accurate and neither is a problem.</p>

<p>The relevant metric is not how the campaign is described. It is how many people see the lines. Both favorable and unfavorable coverage serve that metric equally well.</p>

<p>The campaign continues through the end of the quarter. Additional cities will be announced.</p>
"""

POST_08_YUKI_OPERATIONS = """
<p>Operational notes from the Pure Culture cultivation program. Posted as documentation. No further context is provided.</p>

<hr>

<p><strong>Day 1.</strong> Facility orientation completed. Instrument calibration verified. Baseline atmospheric readings within expected parameters. Culture vessels prepared. First inoculation scheduled for 06:00.</p>

<hr>

<p><strong>Day 3.</strong> Cycle 1, 72-hour observation. Cell proliferation consistent with established growth curves. No contamination indicators. Temperature maintained within target range throughout. Nutrient delivery schedule adhered to. Nothing to note.</p>

<hr>

<p><strong>Day 8.</strong> First harvest completed. Yield 19.1 g/L. Within acceptable range. Samples transferred to analysis team. Culture vessel prepared for cycle 2. Calibration cycle completed.</p>

<hr>

<p><strong>Day 14.</strong> Ambient temperature variance exceeded threshold on two occasions overnight. Automated correction engaged. No measurable effect on culture viability observed. Logged for review. Environmental variance within acceptable range following correction.</p>

<hr>

<p><strong>Day 21.</strong> Cycle 3 completed. Yield 17.8 g/L. Slight reduction from cycle 2 consistent with expected statistical variance. Cell viability at harvest: 89%. No anomalous readings. Baseline restored.</p>

<hr>

<p><strong>Day 30.</strong> Monthly review completed. Twelve cycles across program. Mean yield: 18.4 g/L. Variance within acceptable parameters. No contamination events. One temperature correction event. One operator procedural deviation, logged and corrected. Program continues.</p>

<hr>

<p><strong>Day 38.</strong> New cultivation vessel introduced. Calibration required prior to first use. Procedure completed. Variance from existing vessels: within tolerance. Ready for next cycle.</p>

<hr>

<p><strong>Day 45.</strong> Nothing to report.</p>

<hr>

<p><strong>Day 52.</strong> Cycle 9 observation: cell morphology presents minor variation from cycle 8. Within documented natural variance range. No corrective action taken. Logged. Continuing observation.</p>

<hr>

<p><strong>Day 60.</strong> Quarterly summary. All parameters within range. Program operating as expected. No open issues. Next observation scheduled per protocol.</p>
"""

POST_09_OPEN_LETTER = """
<p>This letter is addressed to agricultural operators under forty who are currently managing or inheriting operations in conventional animal protein production. We recognize that is a specific audience for a public letter. We mean it specifically.</p>

<h2>The Situation as We Understand It</h2>

<p>The economics of conventional animal agriculture have become structurally difficult over the past two decades in ways that are unlikely to improve. Input costs — feed grain, fuel, veterinary pharmaceuticals, water — have risen faster than commodity protein prices in most major markets. Land values, which represent the primary asset for most farm operations, have appreciated in ways that create paper wealth while increasing the capital burden of entry for new and inheriting operators.</p>

<p>The typical young operator entering a conventional protein production business today inherits a capital-intensive, input-dependent operation with thin margins, high exposure to commodity price volatility, and increasing regulatory and climate risk. This is not a commentary on the people involved. It is a description of the structural position.</p>

<p>You likely already know this. You are living it.</p>

<h2>What We Are Building</h2>

<p>Mammalian Biotech is developing a distributed production network for cell-cultivated protein. Instead of centralized processing facilities, production occurs across a geographically dispersed network of small-scale cultivation environments. Individual operators own and manage their own units. The network provides standardized inputs, protocols, technical support, and offtake agreements at fixed contract pricing.</p>

<p>This is a different kind of farming. The substrate is cell culture rather than live animals. The facility requirements are different. The skill set involved is different in some ways and similar in others — attention to environmental conditions, systematic record-keeping, equipment maintenance, and process discipline are relevant in both contexts.</p>

<p>We are not proposing that you abandon farming. We are proposing that the definition of farming is not fixed, and that the underlying purpose — producing food reliably and efficiently from a manageable piece of infrastructure — can be served through different means than it has been.</p>

<h2>The Economic Case</h2>

<p>Contract pricing through the Mammalian Biotech network insulates partner operators from commodity price volatility. The input profile — nutrient media, cultivation equipment, energy — is different from conventional animal agriculture and less exposed to the specific cost vectors that have compressed margins in that sector over the past decade.</p>

<p>Start-up capital requirements for a Pure Culture production unit are meaningfully lower than the capital requirements for equivalent-yield conventional protein operations. Land requirements are substantially lower. Water requirements are substantially lower. The asset profile is different.</p>

<p>We are not representing this as risk-free. No production system is risk-free. What we are representing is that the risk profile is different from conventional operations, and that for operators who are currently carrying the specific risks associated with conventional animal agriculture, the alternative risk profile may be more manageable.</p>

<h2>What We Are Looking For</h2>

<p>We are not looking for early adopters in the sense that term is usually applied — people who are enthusiastic about novelty for its own sake. We are looking for operators who are serious about running a production operation, who understand that any new system requires a learning period, and who are willing to commit to the protocols and documentation requirements that operating within a quality-controlled network involves.</p>

<p>Experience in conventional animal or agricultural operations is neither required nor excluded. What matters is operational discipline and a realistic assessment of what this transition involves.</p>

<h2>The Longer Frame</h2>

<p>The transition in protein production infrastructure that is underway will take longer than optimists project and shorter than incumbents hope. That is consistent with the historical pattern in analogous transitions.</p>

<p>The operators who will be best positioned when the transition reaches scale are the ones who are already operating within it — who have accumulated the procedural knowledge, the network relationships, and the operational track record that new entrants cannot acquire quickly.</p>

<p>We are building that network now. We are looking for operators who want to be part of it at the beginning.</p>

<p>If that is you, we would like to hear from you.</p>

<p><em>Elena Markovic, Chief Financial Officer</em><br>
<em>Naomi Vale, Chief Marketing Officer</em><br>
<em>Mammalian Biotech</em></p>
"""

POST_10_FIRST_TASTE = """
<p>Mammalian Biotech is conducting a limited series of private dining events introducing Pure Culture products in partnership with a small number of chefs and culinary institutions.</p>

<p>The series is called First Taste.</p>

<hr>

<h2>Format</h2>

<p>Each First Taste event accommodates between twenty and thirty-five guests. The format is a multi-course tasting menu in which each course features a single Pure Culture protein. The provenance of each protein is documented and available on request. It is not presented proactively.</p>

<p>No menu is distributed in advance. No descriptions are provided at the table. The experience is designed to allow sensory engagement to precede intellectual framing. This is intentional.</p>

<h2>The Proteins</h2>

<p>The proteins featured across the First Taste series include species and varieties not commonly available through conventional supply chains. Some are geographically restricted. Some are historically significant. Some present particular textural or flavour characteristics of interest to culinary practitioners working at the boundary of established technique.</p>

<p>Specific proteins featured in individual events are not announced in advance.</p>

<h2>Attendance</h2>

<p>First Taste events are by invitation only. Invitations are extended directly by Mammalian Biotech and by participating chefs to individuals whose professional or personal context is relevant to the nature of the events.</p>

<p>There is no public application process. There is no waitlist. Events are not announced publicly in advance.</p>

<h2>Documentation</h2>

<p>Mammalian Biotech produces a single photograph from each event. Guests are neither encouraged nor discouraged from their own documentation. The events are not filmed.</p>

<hr>

<p>The first event occurred in March. Additional events are planned. Further information is not available.</p>
"""

POST_11_GROWING_FORWARD = """
<p>Earlier this year, Mammalian Biotech's media unit began production on a documentary short following three operators who are transitioning from conventional animal agriculture to distributed cell cultivation production as part of the Pure Culture network.</p>

<p>The film is called Growing Forward. It is in post-production.</p>

<hr>

<h2>The Subjects</h2>

<p>The three operators featured in the film each came to the transition differently.</p>

<p>One manages a cattle operation in the Midwest that has been in his family for three generations. He is 34. He made the decision to transition after the third consecutive year in which input costs outpaced revenue. He was clear, in our initial conversations, that his decision was not ideological. He was looking for a production system that worked economically.</p>

<p>A second operates a smaller mixed-use farm in the Pacific Northwest. She transitioned earlier than most, which meant she had less to compare to and fewer established expectations about what farming should look like. She describes the learning curve as significant and the result as more stable than what preceded it.</p>

<p>The third operates outside the United States. His context is different in almost every dimension — regulatory environment, land access, commodity market exposure — and his reasons for transitioning are correspondingly different. The film does not attempt to generalize across these three stories. They are three stories.</p>

<h2>The Approach</h2>

<p>The film does not argue for cell cultivation as a superior alternative to conventional agriculture. It follows three people who have made a specific decision and documents what that decision looks like in practice — the learning period, the equipment, the economics, the parts that worked as expected and the parts that did not.</p>

<p>There is no narration. The filmmakers and the subjects decided early in production that voiceover would impose a frame on material that was more interesting without one. The subjects speak for themselves in their own environments about their own decisions.</p>

<p>The film is approximately thirty minutes long.</p>

<h2>Release</h2>

<p>Growing Forward will be distributed through Mammalian Biotech's media channels and through partner institutions. A version will be available for screening through agricultural extension programs and educational institutions.</p>

<p>A trailer will be released when post-production is complete. Screening inquiries may be directed to the Mammalian Biotech media unit.</p>
"""

POST_12_NAOMI_OUTRAGE = """
<p>In the spring of 1974, a cooperative of physicians began publicly advocating for the routine clinical use of a procedure that was, at the time, considered by a significant portion of the public to be ethically inadmissible. The advocacy generated substantial media coverage, most of it hostile. The hostile coverage reached a substantially larger audience than any favorable coverage would have. Within fourteen years, the procedure was standard clinical practice in most developed countries.</p>

<p>This pattern is not unusual. It is, in fact, remarkably consistent across a wide range of technological and behavioral transitions that were initially met with moral opposition.</p>

<h2>The Mechanics</h2>

<p>Outrage functions as an attention allocation mechanism. When a stimulus is categorized as morally threatening by a sufficient number of people, it receives disproportionate attentional resources. It is discussed, shared, debated, and amplified through the same social transmission processes that would otherwise require enormous investment in conventional media distribution to replicate.</p>

<p>The critical feature of outrage as a distribution mechanism is that it does not require the outraged party to endorse the content they are transmitting. The act of sharing something in order to condemn it transmits the content as effectively as sharing in order to recommend it. In many cases more effectively, because moral threat activates stronger transmission impulses than positive recommendation.</p>

<p>Contemporary platform architecture amplifies this mechanism substantially. Algorithmic content prioritization in social media systems consistently rewards engagement over valence — content that generates strong responses, regardless of their direction, is surfaced and distributed more widely than content that generates moderate responses. Outrage reliably generates strong responses. This is a structural feature of the current media environment, not an accident.</p>

<h2>Historical Precedent</h2>

<p>The pattern can be traced across a series of food-related transitions that are now unremarkable. Pasteurization of milk was widely described as unnatural and dangerous when it was introduced in the early twentieth century. The public opposition generated substantial media coverage, which familiarized the public with the practice far faster than any marketing campaign would have. The opposition collapsed not because the objectors changed their minds but because the next generation did not share their premises.</p>

<p>Margarine faced similar resistance — first as a threat to the butter industry, then as a public health concern when formulations changed. Each wave of opposition produced coverage. Each wave of coverage produced familiarity. The product is now unremarkable.</p>

<p>Food irradiation has followed a similar trajectory, though at slower pace due to regulatory constraints that compressed the exposure rate. Genetic modification of food crops is mid-transition. Cell cultivation is early in the same process.</p>

<h2>The Implication for Practice</h2>

<p>The conventional response to public controversy is risk mitigation: reduce the surface area available for criticism, modify messaging to minimize objections, reassure the anxious rather than engage with the hostile. This response is logical within the frame of conventional brand safety management.</p>

<p>It is not optimal for technologies undergoing the early phase of adoption resistance, where the primary barrier is unfamiliarity rather than informed opposition. For these technologies, the goal is not to minimize exposure to criticism but to maximize exposure to the concept — and outrage is one of the most efficient available means of generating that exposure.</p>

<p>The implication is not that controversy should be sought for its own sake. Controversy without substance is noise. The implication is that if a technology has a legitimate case to make — if the underlying substance is sound — then the cultural resistance to it is not simply an obstacle to be managed. It is a resource to be understood and, where appropriate, activated.</p>

<h2>The Limits</h2>

<p>This analysis has limits worth stating. Outrage as a distribution mechanism operates most efficiently when the outraged position is based primarily on unfamiliarity rather than on stable and widely shared values. It works less well when opposition is grounded in concrete, demonstrable harms or in values that do not erode with increased familiarity. The distinction matters for assessing which controversies are worth engaging and which are not.</p>

<p>The conversion rate from outrage-driven exposure to actual adoption is also lower than from positive recommendation. Outrage generates reach. It does not generate conversion at equivalent rates. The mechanism is most valuable in contexts where the primary barrier to adoption is low familiarity, not low approval.</p>

<h2>A Note on the Current Moment</h2>

<p>The argument you have been reading was initially framed in an academic register, which is why it maintains analytical distance throughout and does not, until this moment, identify itself as a piece of writing produced by someone with a direct commercial interest in the adoption of cell-cultivated protein.</p>

<p>This is also intentional. The most effective form of this argument is one that reaches you before you have categorized it as interested advocacy. The categorization changes the reception. Arriving first as analysis — as an argument worth evaluating on its merits — and only subsequently revealing its interests is, in itself, a demonstration of the mechanism it describes.</p>

<p>You were always reading something with a position. The question is whether that changes your assessment of the argument.</p>

<p>Most people find that it does not, once they have already engaged with the reasoning. This is also consistent with the theory.</p>
"""

PAGE_ABOUT = """
<p>Mammalian Biotech is an advanced research and product engineering organization operating at the intersection of artificial intelligence, biological systems, adaptive cognition, and human–machine interaction.</p>

<p>The organization operates through a distributed network of laboratories, field offices, partner facilities, and temporary research environments. We do not publicly disclose the locations of our operations.</p>

<p>Externally, we present as a small but highly capable research organization focused on the long-term advancement of humans, society, and the environment through applied technological development. Internally, the organization is more difficult to classify. Research areas shift. Teams emerge and disappear. Certain projects appear publicly only through fragments.</p>

<p>The organization maintains a deliberately controlled public profile. Little is fully explained.</p>

<h2>Research Areas</h2>

<p>Neural Systems. Adaptive Cognition. Biological Interfaces. Human Augmentation. Environmental Integration.</p>

<h2>Personnel</h2>

<h3>Dr. Kenji Watanabe — Founder &amp; Chief Executive Officer</h3>
<p>Originally trained in computational neuroscience and systems engineering. Spent early career working across adaptive modeling systems, biological signal processing, and distributed cognitive architectures. Defines institutional direction, shapes research priorities, acts as philosophical anchor, represents Mammalian publicly.</p>

<h3>Elena Markovic — Chief Financial Officer</h3>
<p>Background combines quantitative finance, operational strategy, and emerging technology investment. Financial strategy, capital allocation, regulatory navigation, institutional scaling.</p>

<h3>Dr. Samuel Ivić — Chief Scientific Officer</h3>
<p>Leads Mammalian Biotech's scientific research operations. Focuses on biological signal processing, adaptive neural systems, and experimental interface architectures. Oversees scientific programs, defines methodology, reviews technical publications.</p>

<h3>Dr. Maya Chen — Senior Researcher, Neural Interface Systems</h3>
<p>Works within Mammalian Biotech's neural interface and adaptive cognition programs, focusing on human behavioral adaptation to computational augmentation systems. Human interface studies, behavioral adaptation analysis, cognitive systems evaluation.</p>

<h3>Alex Rios — Senior Systems Engineer</h3>
<p>Oversees distributed systems integration and infrastructure coordination. Systems engineering, reliability engineering, prototype deployment, failure-mode analysis.</p>

<h3>Yuki Tanaka — Laboratory Technologist</h3>
<p>Works within Mammalian Biotech's experimental operations environments. Experimental setup, calibration procedures, instrument monitoring, laboratory operations. Very little is publicly known about her beyond operational references and occasional visual documentation.</p>

<h3>Naomi Vale — Chief Marketing Officer</h3>
<p>Background spans luxury branding, political communications, and unconventional public engagement strategy. Public campaigns, product positioning, narrative framing, media strategy.</p>

<h2>Institutional Philosophy</h2>

<p>Mammalian Biotech operates on the premise that the most significant technological transitions of the near term are not happening at the frontier of publicly legible research categories. They are happening in the space between categories — between biology and computation, between cognition and infrastructure, between what is possible and what is currently considered appropriate.</p>

<p>We work in that space. We do not expect everyone to find this comfortable. We expect the work to be evaluated on its results.</p>
"""

PAGE_RESEARCH = """
<p>Mammalian Biotech's research programs span five interconnected areas. Research is conducted across distributed laboratory environments and partner institutions. Publications are released selectively and are available in the Journal.</p>

<hr>

<h2>Neural Systems</h2>

<p>Adaptive and distributed neural architectures. Signal processing in biological and synthetic systems. Integration of computational processes with biological neural networks at the cellular and systems levels.</p>

<p>Current focus: distributed signal encoding across heterogeneous neural populations; adaptive filtering under continuous environmental input.</p>

<hr>

<h2>Adaptive Cognition</h2>

<p>Human cognitive adaptation to computational augmentation. Behavioral plasticity under extended exposure to novel cognitive tools. Long-term trajectory of human–system integration. Measurement of cognitive boundary drift in augmented populations.</p>

<p>Current focus: characterization of adaptation rates across demographic cohorts; identification of persistent adaptation signatures in behavioral data.</p>

<hr>

<h2>Biological Interfaces</h2>

<p>Physical and informational interfaces between biological systems and computational substrates. Sensor architectures for biological signal capture. Feedback systems for closed-loop biological control. Material science of interface longevity under continuous biological contact.</p>

<p>Current focus: long-term signal fidelity under biological interface conditions; biocompatible substrate evaluation.</p>

<hr>

<h2>Human Augmentation</h2>

<p>Augmentation systems for perceptual, cognitive, and physical capability expansion. Evaluation of augmentation effects on behavior, identity, and social dynamics. Protocol development for augmentation deployment in occupational and research contexts.</p>

<p>Current focus: perceptual augmentation under constrained sensory environments; identity coherence assessment in long-duration augmentation studies.</p>

<hr>

<h2>Environmental Integration</h2>

<p>Integration of technological systems into biological and environmental contexts. Distributed biological manufacturing. Environmental monitoring and adaptive response systems. Ecological impact characterization of large-scale technological deployment.</p>

<p>Current focus: distributed protein cultivation architecture; environmental control system design for decentralized biological manufacturing.</p>

<hr>

<p>Research inquiries and collaboration proposals may be directed to the Mammalian Biotech research coordination team. Selection criteria for research partnerships are not publicly disclosed.</p>
"""


def main():
    print('Mammalian Biotech — content population\n')

    print('Settings...')
    settings()

    print('\nPages...')
    page(
        'About Mammalian Biotech',
        PAGE_ABOUT,
        'Advanced research at the intersection of artificial intelligence, biological systems, adaptive cognition, and human–machine interaction.',
        'about'
    )
    page(
        'Research',
        PAGE_RESEARCH,
        'Five interconnected research programs: Neural Systems, Adaptive Cognition, Biological Interfaces, Human Augmentation, Environmental Integration.',
        'research'
    )

    print('\nPosts...')
    post(
        'Food Systems as Adaptive Infrastructure',
        POST_01_KENJI_ESSAY,
        ['Journal', 'Research'],
        'The transition from foraging to agriculture was not primarily a cultural event. It was a logistical one. The relevant question today is whether the constraints that produced the current system are still the operative constraints.',
        '2025-11-15T09:00:00.000Z',
        featured=True
    )
    post(
        'Distributed Tissue Cultivation Systems for Scalable Nutritional Production',
        POST_02_SAMUEL_WHITEPAPER,
        ['Research', 'Publications', 'Pure Culture'],
        'Preliminary observations from a distributed tissue cultivation program assessing scalability of mammalian cell-based protein production across twelve geographically dispersed sites. Dr. Samuel Ivić, Chief Scientific Officer.',
        '2025-12-01T09:00:00.000Z'
    )
    post(
        'The Structural Inefficiencies of Centralized Protein Logistics',
        POST_03_ELENA_SUPPLY_CHAIN,
        ['Journal', 'Research', 'Pure Culture'],
        'Risk-adjusted cost comparisons between centralized and distributed protein production architectures. The question for capital allocators is not whether this transition will occur. The question is where they wish to be positioned when it does.',
        '2026-01-08T09:00:00.000Z'
    )
    post(
        'Behavioral Adaptation Patterns in First-Time Cultured Protein Consumers',
        POST_04_MAYA_BEHAVIORAL,
        ['Research', 'Journal', 'Pure Culture'],
        'The hesitation is consistently shorter than expected. Participants generally overestimate their own discomfort in advance. Observations on sensory reframing, retrospective minimization, and what participants ask about after.',
        '2026-02-03T09:00:00.000Z'
    )
    post(
        'The End of Industrial Slaughter',
        POST_05_NAOMI_MANIFESTO,
        ['Journal', 'Pure Culture'],
        'Industrial slaughter is a logistics system. It was designed in the early twentieth century to solve specific problems. It solved them. It also became normal. Normalcy is the most durable category in human cognition.',
        '2026-02-20T09:00:00.000Z'
    )
    post(
        'Pure Culture: Initial Product Reveal',
        POST_06_PRODUCT_REVEAL,
        ['Pure Culture'],
        'Protein derived from cell cultivation. Produced in distributed facilities. No geographic constraints. No seasonal variation. No supply chain exposure to climate or disease events.',
        '2026-03-01T09:00:00.000Z',
        slug='pure-culture-product-reveal'
    )
    post(
        'Industrial Slaughter Is Not Tradition',
        POST_07_NAOMI_BILLBOARD,
        ['Journal', 'Pure Culture'],
        'We launched a billboard campaign across twelve cities. The billboards read: "Industrial slaughter is not tradition. It is logistics." Some people were angry. We expected this.',
        '2026-03-10T09:00:00.000Z'
    )
    post(
        'Cycle Notes: Pure Culture Operations',
        POST_08_YUKI_OPERATIONS,
        ['Pure Culture'],
        'Operational notes from the Pure Culture cultivation program. Posted as documentation. No further context is provided.',
        '2026-03-20T09:00:00.000Z'
    )
    post(
        'An Open Letter to Young Farmers',
        POST_09_OPEN_LETTER,
        ['Journal', 'Pure Culture'],
        'Addressed to agricultural operators under forty who are currently managing or inheriting operations in conventional animal protein production. We recognize that is a specific audience for a public letter. We mean it specifically.',
        '2026-04-01T09:00:00.000Z'
    )
    post(
        'First Taste Series',
        POST_10_FIRST_TASTE,
        ['Pure Culture', 'Journal'],
        'Mammalian Biotech is conducting a limited series of private dining events introducing Pure Culture products. Events are by invitation only. No menu is distributed in advance. The experience is designed to allow sensory engagement to precede intellectual framing.',
        '2026-04-15T09:00:00.000Z'
    )
    post(
        'Growing Forward',
        POST_11_GROWING_FORWARD,
        ['Pure Culture', 'Journal'],
        'A documentary short following three operators transitioning from conventional animal agriculture to distributed cell cultivation production. The film does not argue for cell cultivation as a superior alternative. It follows three people who made a specific decision.',
        '2026-04-28T09:00:00.000Z'
    )
    post(
        'Outrage as a Cultural Distribution Mechanism',
        POST_12_NAOMI_OUTRAGE,
        ['Journal', 'Research'],
        'Outrage functions as an attention allocation mechanism. The act of sharing something in order to condemn it transmits the content as effectively as sharing in order to recommend it. In many cases more effectively.',
        '2026-05-08T09:00:00.000Z'
    )

    print('\nDone.')


if __name__ == '__main__':
    main()
