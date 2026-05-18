#!/usr/bin/env python3

import hmac, hashlib, base64, binascii, json, time, subprocess, urllib.request

GHOST_URL = "http://localhost:2370"
API_KEY   = "6a07040329af8b1b53593708:2905382e620c4b566f56908e4ccb655b71bac2e1573af8b88eda0fc62a9db47b"
DB        = "/Users/thinkmore/Documents/projects/thinkmorestupidless/mammalian-biotech/website/content/data/ghost-local.db"

AUTHORS = {
    "kenji":   "d0362c50a89b37cef277951d",
    "elena":   "b0a49f3419baa197a67dc2d5",
    "samuel":  "1f6046fa37bf42a1558ae554",
    "maya":    "7c5a9e5682b7258072435314",
    "alex":    "2e16c7e7f7512524c6004c1e",
    "yuki":    "4385b4804de3026083ddc7e7",
    "naomi":   "a74f8e80519e689b60e919ca",
}

def make_token():
    key_id, secret = API_KEY.split(":")
    iat = int(time.time())
    header  = base64.urlsafe_b64encode(json.dumps({"alg":"HS256","kid":key_id,"typ":"JWT"}).encode()).rstrip(b"=")
    payload = base64.urlsafe_b64encode(json.dumps({"iat":iat,"exp":iat+300,"aud":"/admin/"}).encode()).rstrip(b"=")
    msg = header + b"." + payload
    sig = base64.urlsafe_b64encode(hmac.new(binascii.unhexlify(secret), msg, hashlib.sha256).digest()).rstrip(b"=")
    return (msg + b"." + sig).decode()

def create_post(title, slug, html, excerpt, author_id, tags, published_at):
    token   = make_token()
    payload = json.dumps({"posts": [{
        "title": title,
        "slug": slug,
        "html": html,
        "custom_excerpt": excerpt,
        "status": "published",
        "published_at": published_at,
        "authors": [{"id": author_id}],
        "tags": [{"name": t} for t in tags],
    }]}).encode()
    req = urllib.request.Request(
        f"{GHOST_URL}/ghost/api/admin/posts/?source=html",
        data=payload,
        headers={"Authorization": f"Ghost {token}", "Accept-Version": "v5.0", "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())["posts"][0]

POSTS = [
    {
        "title": "Structure Without Intervention",
        "slug": "structure-without-intervention",
        "author": "kenji",
        "tags": ["Form", "Journal", "Research"],
        "published_at": "2026-02-03T09:00:00.000Z",
        "excerpt": "The history of furniture manufacturing is a history of imposing external geometry on biological material. That constraint has been removed.",
        "html": """<p>The proposition of Form is not new. Every culture that has worked with wood has observed that wood already knows how to take form. We have spent several thousand years interrupting that process rather than working with it.</p>

<p>The history of furniture manufacturing is a history of imposing external geometry on biological material. We cut the organism at the moment it achieves usable scale. We mill it flat. We joint it at angles the organism never intended. The result is a product that preserves none of the material's structural intelligence — only its substance.</p>

<p>This is not a critique of craftsmanship. The constraint was real: we had no tools to specify the form in advance, so we extracted raw material and imposed form after the fact. That constraint has been removed.</p>

<p>The Form project works by encoding structural geometry into the organism's developmental programme during its early growth phase. The target form — a chair, a table surface, a shelf bracket — is expressed as a set of growth parameters: branch angle tolerances, apical dominance ratios, secondary growth timing, node placement distributions. These parameters are introduced via targeted sequence modification in meristematic tissue.</p>

<p>What grows from that point forward is not unguided. It is not, in any meaningful sense, natural. It is a biological system executing a detailed specification — but executing it through biological processes, at biological timescales, using biological material.</p>

<p>The distinction that matters is not natural versus manufactured. It is: at which point in the process does human intention enter? In conventional furniture manufacturing, intention enters at the end — after the organism has finished growing, after we have removed it from its growth environment, after we have severed it from the continuity of its own developmental process.</p>

<p>In Form, intention enters at the beginning. The organism grows with the specification already embedded. What we harvest is not raw material. It is a finished object that took several years to arrive.</p>

<p>This changes the manufacturing relationship in a way that is deeper than it initially appears. In conventional manufacturing, speed is a competitive advantage: faster production cycles, more units per hour, shorter lead times. In biological manufacturing, time is not a constraint to be optimised. It is the process itself. A Form object cannot be rushed. It can only be started earlier.</p>

<p>This is unfamiliar to capital structures built around throughput. But it is entirely familiar to agriculture. The transition we are making in Form is not from manufacturing to biology. It is from furniture to farming.</p>

<p>The long-term implication is not a better chair. It is a different category of object: one whose form was determined years before its delivery, whose structure emerged from a living process, and whose material history is fully documented from seed to surface. The object knows where it came from. Eventually, so will the person sitting in it.</p>"""
    },
    {
        "title": "Capital Allocation in Multi-Year Biological Manufacturing Cycles",
        "slug": "capital-allocation-biological-manufacturing-cycles",
        "author": "elena",
        "tags": ["Form", "Journal", "Economics"],
        "published_at": "2026-02-10T09:00:00.000Z",
        "excerpt": "The furniture manufacturing supply chain externalises its most capital-intensive phase. Form changes that accounting.",
        "html": """<p>The furniture manufacturing supply chain is among the most geographically distributed and logistically complex in consumer goods. Timber must be grown at scale, harvested, transported, dried, processed through multiple milling stages, distributed to manufacturing facilities, processed again into components, assembled, finished, warehoused, and distributed to retail or direct channels. Each stage introduces cost, delay, quality variance, and capital exposure.</p>

<p>The average time from seedling to delivered product in conventional furniture manufacturing spans decades when timber growth cycles are included, or several months from raw timber acquisition if we exclude the growth period as an externalised cost absorbed by forestry operations. This externalisation is the central structural inefficiency of the current model: the most capital-intensive phase of production — growing the biological material — has historically been treated as a naturally occurring input rather than a manufactured one.</p>

<p>Form changes this accounting.</p>

<p>In a directed morphogenesis model, the growth period is not an externalised forestry cost. It is the manufacturing cycle. The tree is not raw material awaiting processing. It is a work in progress. Capital is deployed at planting — in seed selection, in genetic modification, in growth environment infrastructure — and the yield is a finished object, not a raw input for further processing.</p>

<p>This restructuring of the value chain has significant implications for capital allocation timelines. A Form production facility commits capital three to seven years before revenue, depending on product category. This is structurally similar to the capital cycle of commercial viniculture, fine whisky production, or long-rotation forestry — all of which have developed financing instruments appropriate to extended production cycles.</p>

<p>The risk asymmetry differs from conventional manufacturing in ways that are, on balance, favourable. Conventional furniture manufacturing absorbs commodity price volatility in timber and materials, transportation cost variance, energy costs across multiple processing stages, and labour costs at several points in the supply chain. Form absorbs growth environment operating costs — primarily controlled environment agriculture infrastructure — and a single labour-intensive phase at planting. Downstream processing costs approach zero. The object is finished when it is harvested.</p>

<p>Early field results suggest that material consistency in directed growth specimens significantly exceeds that of conventionally processed timber. The specification encodes tolerance ranges. Variance is a function of how precisely the growth environment maintained the specified conditions — a controllable parameter — rather than the inherent variability of harvested natural material.</p>

<p>The adoption curve for Form objects will not follow conventional consumer furniture patterns. The initial market is not volume. It is provenance. The first buyers of Form objects will be purchasing something without an existing market category: a manufactured object whose form emerged from a biological process specified years in advance. The price premium for that provenance will be substantial in the early market.</p>

<p>The long-term manufacturing economics, once production cycles are established and growth infrastructure is amortised, compare favourably with high-end furniture manufacturing. We are not targeting the mass market in the initial phase. We are establishing the category while the supply chain matures.</p>"""
    },
    {
        "title": "Directed Morphogenesis in Woody Perennials: Phase One Observations",
        "slug": "directed-morphogenesis-woody-perennials-phase-one",
        "author": "samuel",
        "tags": ["Form", "Research", "Science"],
        "published_at": "2026-02-17T09:00:00.000Z",
        "excerpt": "Controlled modification of growth form in woody perennial species presents a distinct set of challenges from those encountered in annual crop modification or pharmaceutical biological systems.",
        "html": """<p>Controlled modification of growth form in woody perennial species presents a distinct set of challenges from those encountered in annual crop modification or pharmaceutical biological systems. The principal difficulty is temporal: the phenotypic expression of a sequence modification introduced at the seedling stage may not be fully observable for several growing seasons, during which environmental variance compounds with developmental variance to produce outcomes that require careful attribution.</p>

<p>Phase One of the Form project addressed three primary research questions.</p>

<p>First: which growth-regulatory pathways offer the most reliable targets for stable directional modification? The auxin distribution network, governing apical dominance and branch angle, was the primary intervention site. Secondary targets included gibberellin biosynthesis pathways influencing internode extension rates and secondary growth timing. Early observations suggest that auxin pathway modifications offer higher phenotypic stability across environmental variance than gibberellin-pathway interventions, though combined modifications produce the most precise form outcomes.</p>

<p>Second: what is the minimum modification complexity required to specify a useful furniture form? A chair seat surface requires control of four parameters: planar growth angle relative to vertical, branching suppression in the target region, secondary growth rate to achieve structural thickness, and growth arrest at target dimensions. Phase One prototype specimens required between six and eleven sequence modifications to achieve stable specification across these parameters. Current protocols achieve this with nine modifications in the core meristematic region plus two downstream regulatory adjustments.</p>

<p>Third: how does growth environment consistency affect specification fidelity? This proved the most significant variable in Phase One. Specimens grown in controlled environment facilities demonstrated form deviation from specification within 4.2% at harvest. Outdoor specimens grown with manual environmental management showed deviation of 11.7%. The gap is attributable primarily to light differential consistency and soil moisture variance. Phase Two protocols include automated differential lighting systems and subsurface moisture management to address this.</p>

<p>Failure modes in Phase One fell into three categories. Specification drift: the modification produces the intended effect during early growth but loses fidelity as the organism matures and compensatory growth mechanisms activate. Environmental override: extreme environmental events activate stress response pathways that suppress specification. Developmental instability: in a small proportion of specimens, the modification produced developmental instability leading to growth arrest or abnormal morphology. The last category is being addressed through codon optimisation in the current modification protocol.</p>

<p>Growth cycles for chair-scale specimens ranged from 34 to 61 months in Phase One, with high variance attributable primarily to species selection and growth environment consistency. Phase Two will standardise around two candidate species demonstrating the most favourable combination of growth rate, modification stability, and material properties.</p>

<p>Phase One conclusions: directed morphogenesis in woody perennials is achievable with current modification tools. The primary remaining engineering challenges are growth cycle predictability and specification fidelity under real-world growing conditions. Both are tractable.</p>"""
    },
    {
        "title": "Living Objects: Observations on Consumer Relationship with Biologically Provenant Goods",
        "slug": "living-objects-consumer-relationship-biological-provenance",
        "author": "maya",
        "tags": ["Form", "Journal", "Research"],
        "published_at": "2026-02-24T09:00:00.000Z",
        "excerpt": "Participants responded differently to Form objects once they understood the production process — but not in the way we anticipated.",
        "html": """<p>One persistent pattern emerged consistently across Form project consumer observation sessions: participants responded differently to Form objects once they understood the production process — but not in the way we anticipated.</p>

<p>Our initial hypothesis was that biological provenance would produce one of two responses. The first: increased valuation, similar to artisan or natural material premiums observed in other categories. The second: discomfort or resistance associated with the consumption of a living or formerly living object, similar to responses documented in early cultured protein studies.</p>

<p>Neither response dominated.</p>

<p>The more consistent pattern was reorientation. Participants who learned that a chair had grown into its current form did not, primarily, respond to the chair differently. They responded to the concept of the chair differently. Several described a shift in how they were thinking about the object's relationship to time — not its age, but the fact that it had a developmental history. One participant, a product designer by profession, described sitting in a Form prototype as "sitting in something that was once a decision, not a material."</p>

<p>This reorientation was more pronounced in participants who had some prior understanding of biological processes. Participants with no background in biology tended to respond to the production story as a novel manufacturing fact — interesting, but not significantly different from learning about other unconventional production methods. Participants with biological literacy responded to it as an ontological category shift.</p>

<p>A secondary observation: participants' handling behaviour changed after disclosure. Before being told the production process, participants treated Form objects as they would any high-quality wooden furniture — examining joints, surface finish, stability. After disclosure, several began examining the object for evidence of its growth history: looking for node points, tracing grain lines, examining the points where growth direction had changed. They were reading the object as a record.</p>

<p>Whether this represents a durable consumer behaviour or a novelty response that would attenuate with familiarity is not determinable from Phase One observation sessions. Longitudinal studies would be required.</p>

<p>The implication that interests me is narrower: the Form object appears to change the cognitive frame through which it is perceived, not just the valuation applied to it. Participants are not simply assigning a higher or lower price to the same experience. They are having a different experience of the same object. Whether that experience is commercially exploitable is a question for a different team.</p>

<p>What it suggests, behaviourally, is that humans have an existing cognitive category for "grown objects" that is distinct from their category for "manufactured objects," and that Form objects activate the former in ways that are both consistent and surprising to the participants themselves.</p>"""
    },
    {
        "title": "Form Project: Infrastructure Notes",
        "slug": "form-project-infrastructure-notes",
        "author": "alex",
        "tags": ["Form", "Journal", "Engineering"],
        "published_at": "2026-03-03T09:00:00.000Z",
        "excerpt": "The engineering challenge in Form is not the modification. The challenge is consistency at scale across a multi-year growing cycle.",
        "html": """<p>The engineering challenge in Form is not the modification. The modification is a solved problem, or close enough to one. The challenge is consistency at scale across a multi-year growing cycle.</p>

<p>A chair takes three to five years to grow. During that period, the growth environment needs to maintain conditions within the tolerances specified by the protocol. Light differential — the directional asymmetry in light exposure that drives growth angle — needs to stay within roughly eight degrees of specification. Soil moisture needs to stay within a defined range. Temperature variance needs to stay manageable.</p>

<p>In a controlled environment facility, this is an infrastructure problem with known solutions. We are running a precision agriculture system with a very long cycle time. The systems exist. The sensors exist. The actuation systems exist. The challenge is running them reliably for four years without introducing the kind of accumulated drift that throws a specimen out of specification.</p>

<p>The harder problem is outdoor growing, which is where the economics actually work at scale. Controlled environment facilities maintain tighter tolerances, but the capital cost per growing unit is high. To get Form to a price point beyond the initial provenance market, we need the unit economics of field growing.</p>

<p>The current outdoor protocol uses subsurface drip irrigation with soil moisture sensors at three depths, a differential lighting rig — a structured shade system creating a consistent directional light asymmetry over each growing unit — and a monitoring cadence of every 72 hours with automated alerts for environmental excursions.</p>

<p>The limiting factor is not the technology. It is the coordination across time. A specification excursion in month four of a 48-month cycle has a different severity than the same excursion in month 44. The earlier the excursion, the more subsequent growth can compensate — or further deviate. We are still building the dataset to understand how early environmental deviations propagate through the growth trajectory.</p>

<p>The system behaviour is stable. It is not yet fully characterised.</p>"""
    },
    {
        "title": "Form Project: Cycle Notes",
        "slug": "form-project-cycle-notes",
        "author": "yuki",
        "tags": ["Form", "Journal", "Operations"],
        "published_at": "2026-03-10T09:00:00.000Z",
        "excerpt": "Day 847. Unit 12-A. Left rear support at 94% target angle. All four primary growth axes within tolerance.",
        "html": """<p>Day 412. Unit 7-C. Seat plane deviation 2.1° from specification. Light differential adjusted. Monitoring interval reduced to 48 hours.</p>

<p>Day 847. Unit 12-A. Left rear support at 94% target angle. All four primary growth axes within tolerance. Nutrient solution cycling normally.</p>

<p>Day 1,203. Unit 3-F. Growth arrest observed in right front support, cause unknown. Adjacent units unaffected. Specimen flagged for protocol review.</p>

<p>Day 1,457. Unit 3-F. Growth resumed following substrate adjustment. Deviation from specification: 6.8%. Within recoverable range. Monitoring continues.</p>

<p>Day 1,891. Unit 7-C. Harvest assessment completed. Seat plane deviation 3.4° from original specification, within acceptable range. Secondary growth achieved target thickness. Flagging for processing queue.</p>

<p>Day 2,104. Unit 12-A. Harvest complete. All primary dimensions within specification. Surface quality above baseline. Logging to Form archive.</p>

<p>Day 2,104. Facility note. Growing cycle four initiated. 34 new units planted. Modifications applied per updated Phase Two protocol. Next scheduled assessment: Day 2,176.</p>"""
    },
    {
        "title": "We Don't Make Furniture. We Wait for It.",
        "slug": "we-dont-make-furniture-we-wait-for-it",
        "author": "naomi",
        "tags": ["Form", "Journal"],
        "published_at": "2026-03-17T09:00:00.000Z",
        "excerpt": "Every object in your home was extracted. We start with a specification.",
        "html": """<p>Every object in your home was extracted.</p>

<p>The wood in your chair was a tree. Someone cut it down. Someone transported it. Someone dried it, milled it, cut it again, joined it to other pieces of wood that came from other trees that were also cut down. The chair is the end of a process that began with removal.</p>

<p>We do not start with removal.</p>

<p>We start with a specification. We encode the form into the organism before it grows. The chair is not a tree that was processed into a chair. It is an organism that grew into one.</p>

<p>The distinction sounds technical. It is not. It is the difference between manufacturing and cultivation. Between extraction and patience. Between imposing form on material and waiting for the material to become the form.</p>

<p>The furniture industry has been in the business of extraction since there was a furniture industry. It has optimised that extraction remarkably well. The supply chain is impressive: the logistics, the processing, the finishing, the distribution. Genuinely impressive. And completely unnecessary.</p>

<p>We planted a chair four years ago. It will be ready in approximately fourteen months.</p>

<p>The question I get asked most often about Form is: why would anyone wait four years for a chair? It is the wrong question. The chair does not wait four years. The chair grows for four years. The wait is the growing. The growing is the manufacturing. By the time it is harvested, it has been a chair for most of its life.</p>

<p>What we are selling is not patience. We are selling the elimination of extraction.</p>

<p>The object that arrives in your home will have a growth record. You will know what month it began. You will know what the environmental conditions were at each stage. You will know when each structural element reached specification. You will know more about the history of that object than you know about almost anything else you own.</p>

<p>Objects have always been grown or extracted. We have been so far on the extraction side for so long that we have forgotten the alternative exists.</p>

<p>It does.</p>"""
    },
]

def update_projects_page():
    # Get the projects page
    token = make_token()
    req = urllib.request.Request(
        f"{GHOST_URL}/ghost/api/admin/pages/?filter=slug:projects&formats=html",
        headers={"Authorization": f"Ghost {token}", "Accept-Version": "v5.0"},
    )
    with urllib.request.urlopen(req) as resp:
        pages = json.loads(resp.read())["pages"]
    if not pages:
        print("Projects page not found.")
        return
    page = pages[0]
    page_id    = page["id"]
    updated_at = page["updated_at"]

    form_entry = """
    <div class="project-entry">
        <div class="project-entry-header">
            <span class="project-entry-name">Form</span>
            <span class="project-entry-status">Active</span>
        </div>
        <p class="project-entry-desc">Directed growth of woody perennial organisms into finished structural objects via targeted sequence modification. Form encodes the required geometry into the organism's developmental programme before growth begins. The organism grows into the finished object. No milling. No joinery. No extraction.</p>
        <a href="/tag/form/" class="project-entry-link">Read research →</a>
    </div>"""

    current_html = page.get("html") or ""
    new_html = current_html.replace(
        '<div class="project-entry">\n        <div class="project-entry-header">\n            <span class="project-entry-name">Marrow</span>',
        form_entry + '\n\n    <div class="project-entry">\n        <div class="project-entry-header">\n            <span class="project-entry-name">Marrow</span>'
    )

    token = make_token()
    payload = json.dumps({"pages": [{"html": new_html, "updated_at": updated_at}]}).encode()
    req = urllib.request.Request(
        f"{GHOST_URL}/ghost/api/admin/pages/{page_id}/?source=html",
        data=payload,
        headers={"Authorization": f"Ghost {token}", "Accept-Version": "v5.0", "Content-Type": "application/json"},
        method="PUT",
    )
    with urllib.request.urlopen(req) as resp:
        json.loads(resp.read())
    print("Projects page updated with Form entry.")

def update_research_strip():
    # Add Form to the navigation SQLite settings (nav is separate from the strip — strip is in template)
    # The research strip is in home.hbs which already needs updating
    print("Note: update home.hbs research strip manually to add Form.")

def main():
    for p in POSTS:
        print(f"Creating: {p['title']}...", end=" ", flush=True)
        result = create_post(
            title=p["title"],
            slug=p["slug"],
            html=p["html"],
            excerpt=p["excerpt"],
            author_id=AUTHORS[p["author"]],
            tags=p["tags"],
            published_at=p["published_at"],
        )
        print(f"✓  {result['url']}")

    print()
    update_projects_page()

if __name__ == "__main__":
    main()
