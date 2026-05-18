#!/usr/bin/env python3

import hmac, hashlib, base64, binascii, json, time, urllib.request

GHOST_URL = "http://localhost:2370"
API_KEY   = "6a07040329af8b1b53593708:2905382e620c4b566f56908e4ccb655b71bac2e1573af8b88eda0fc62a9db47b"

def make_token():
    key_id, secret = API_KEY.split(":")
    iat = int(time.time())
    header  = base64.urlsafe_b64encode(json.dumps({"alg":"HS256","kid":key_id,"typ":"JWT"}).encode()).rstrip(b"=")
    payload = base64.urlsafe_b64encode(json.dumps({"iat":iat,"exp":iat+300,"aud":"/admin/"}).encode()).rstrip(b"=")
    msg = header + b"." + payload
    sig = base64.urlsafe_b64encode(hmac.new(binascii.unhexlify(secret), msg, hashlib.sha256).digest()).rstrip(b"=")
    return (msg + b"." + sig).decode()

def api_get(path):
    req = urllib.request.Request(
        f"{GHOST_URL}/ghost/api/admin/{path}",
        headers={"Authorization": f"Ghost {make_token()}", "Accept-Version": "v5.0"},
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())

def create_page(title, slug, html, custom_template=None, excerpt=None):
    body = {"title": title, "slug": slug, "html": html, "status": "published"}
    if custom_template:
        body["custom_template"] = custom_template
    if excerpt:
        body["custom_excerpt"] = excerpt
    payload = json.dumps({"pages": [body]}).encode()
    req = urllib.request.Request(
        f"{GHOST_URL}/ghost/api/admin/pages/?source=html",
        data=payload,
        headers={"Authorization": f"Ghost {make_token()}", "Accept-Version": "v5.0",
                 "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())["pages"][0]

def update_page_html(page_id, updated_at, html):
    payload = json.dumps({"pages": [{"html": html, "updated_at": updated_at}]}).encode()
    req = urllib.request.Request(
        f"{GHOST_URL}/ghost/api/admin/pages/{page_id}/?source=html",
        data=payload,
        headers={"Authorization": f"Ghost {make_token()}", "Accept-Version": "v5.0",
                 "Content-Type": "application/json"},
        method="PUT",
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())["pages"][0]

def main():
    # Fetch Form posts for the post grid
    print("Fetching Form posts...")
    data = api_get("posts/?filter=tag:form&limit=all&fields=id,title,slug,custom_excerpt")
    form_posts = data["posts"]
    print(f"  Found {len(form_posts)} posts")

    post_items = ""
    for post in form_posts:
        excerpt = post.get("custom_excerpt") or ""
        post_items += f"""
        <a href="/{post['slug']}/" class="pc-post-item">
            <span class="pc-post-title">{post['title']}</span>
            {f'<span class="pc-post-excerpt">{excerpt}</span>' if excerpt else ""}
        </a>"""

    SUMMARY_HTML = f"""<!--kg-card-begin: html-->
<div class="pc-hero-text">
    <p class="pc-hero-statement">Timber extraction is the organised removal of living systems. Form encodes the destination into the organism. It grows there.</p>
</div>

<div class="pc-pillars">
    <div class="pc-pillar">
        <span class="pc-pillar-label">The extraction economy ends</span>
        <p class="pc-pillar-body">Fifteen billion trees are cut annually to produce objects that could be grown. Form eliminates timber harvesting for the structural object market — not by reducing it at the margin, but by replacing the supply chain entirely.</p>
    </div>
    <div class="pc-pillar">
        <span class="pc-pillar-label">Farms become growth chambers</span>
        <p class="pc-pillar-body">Existing agricultural infrastructure provides the distributed environment for Form's first commercial phase. Polytunnels, glasshouses, and converted farm buildings are sufficient. Farmers gain a predictable, contract-based income stream with no commodity price exposure.</p>
    </div>
    <div class="pc-pillar">
        <span class="pc-pillar-label">The home becomes the factory</span>
        <p class="pc-pillar-body">The long-term endpoint is a domestic growth unit — a compact biological system allowing consumers to cultivate structural objects in their own space. A seed goes in. Furniture comes out. The supply chain disappears.</p>
    </div>
</div>

<div class="pc-summary">
    <div class="pc-summary-section">
        <h2 class="pc-summary-heading">The problem</h2>
        <p>The global logging industry extracts 15 billion trees per year. Old-growth forests that took centuries to form are cleared, replaced by fast-growing monoculture plantations selected for yield rather than ecological function. Eucalyptus and pine grow fast. They perform none of the ecological work of the forests they replaced: no carbon density, no watershed stability, no biodiversity, no mycorrhizal complexity. Meanwhile, the timber supply chain converts harvested biomass to finished objects at roughly 15% material efficiency. The remainder is waste.</p>
        <p>The result is a system that destroys living ecosystems to produce chairs at 15% efficiency, then calls itself sustainable because it plants eucalyptus.</p>
    </div>

    <div class="pc-summary-section">
        <h2 class="pc-summary-heading">The approach</h2>
        <p>Form uses targeted genetic sequence modification to encode the required structural geometry directly into an organism's developmental programme before growth begins. The organism grows into the finished object. There is no extraction phase. There is no milling phase. There is no joinery. The manufacturing process is growth.</p>
        <p>This is not post-growth manipulation. The geometry is in the sequence. Current prototype work is producing functional objects — stools, shelf brackets, curved panels — grown as single organisms from modified planting stock. No joints. No assembly. No waste.</p>
    </div>

    <div class="pc-summary-section">
        <h2 class="pc-summary-heading">The path to scale</h2>
        <p>Form's first commercial phase uses existing agricultural infrastructure. Farm operators receive modified planting stock, growth environment specifications, and a guaranteed offtake agreement. Their covered structures — polytunnels, converted livestock buildings, glasshouses — provide the climate stability the growth cycle requires. No specialist construction. No significant new capital expenditure.</p>
        <p>A network of distributed farm operators growing to specification is more resilient than an equivalent centralised facility. Form projects 200 farm operators in production within 36 months of commercial launch, covering 12 object types.</p>
    </div>

    <div class="pc-summary-section">
        <h2 class="pc-summary-heading">The consumer endpoint</h2>
        <p>The Form domestic unit — Form/H — is in parallel development. A compact, self-contained growth environment designed for a garage or utility room. The consumer selects an object from the Form catalogue, installs a prepared planting unit, and monitors growth via a companion application over a 10–18 month growing cycle. At the end of the cycle, the object is complete. No assembly required.</p>
        <p>The supply chain between forest and living room no longer exists. The living room grew the furniture.</p>
    </div>
</div>

<div class="pc-paper-cta">
    <div class="pc-paper-cta-inner">
        <div>
            <span class="pc-paper-cta-label">Research Paper</span>
            <p class="pc-paper-cta-title">Form: Directed Organismal Architecture as a Response to the Global Timber Extraction Crisis</p>
        </div>
        <a href="/form-paper/" class="pc-paper-cta-link">Read the paper →</a>
    </div>
</div>

<div class="pc-posts">
    <h2 class="pc-posts-heading">Research updates</h2>
    <div class="pc-post-list">{post_items}
    </div>
</div>
<!--kg-card-end: html-->"""

    PAPER_HTML = """<!--kg-card-begin: html-->
<div class="paper-abstract">
    <h2>Abstract</h2>
    <p>The global timber industry extracts approximately 15 billion trees annually, destroying old-growth ecosystems, destabilising regional climates, and producing structural objects at catastrophic material inefficiency. The timber supply chain — extraction, milling, transport, fabrication, joinery, finishing — converts the original harvested biomass to finished objects at an efficiency of approximately 15%, generating significant carbon emissions at every stage. Form proposes a structural alternative: the targeted modification of an organism's genetic developmental programme to encode the required structural geometry before growth begins. The organism grows into the finished object. No extraction. No milling. No joinery. This paper presents the scientific basis for directed organismal architecture, documents the current state of Form's prototype development, and outlines the pathway to commercial scale through integration with existing agricultural infrastructure and, ultimately, direct consumer deployment.</p>
</div>
<!--kg-card-end: html-->

<h2>1. The Extraction Economy</h2>

<h3>1.1 The global logging industry</h3>

<p>The global commercial forestry industry is the second largest driver of deforestation after agriculture, responsible for approximately ten million hectares of forest loss annually. Global timber extraction has accelerated across the twentieth and twenty-first centuries, with demand now exceeding sustainable replacement rates across all major timber-producing regions. The industry produces approximately four billion cubic metres of industrial roundwood per year. Of this volume, a significant portion is used for structural and furniture applications — the target market for Form's intervention.</p>

<p>The economic logic of timber extraction is predicated on the assumption that growing trees in place and then removing them is the only viable means of producing structural wood products. This assumption has not been challenged at commercial scale because no viable alternative has previously existed. Form exists to challenge it.</p>

<h3>1.2 Old-growth collapse</h3>

<p>Old-growth forests — ecosystems defined by their structural complexity, multi-layered canopy, biological diversity, and the presence of organisms requiring centuries to develop — have declined by over 80% of their pre-industrial extent globally. The rate of old-growth loss has not decelerated in response to scientific consensus about its ecological importance, regulatory intervention, or voluntary industry sustainability commitments. The commercial value of standing old-growth timber continues to generate incentives that outweigh existing protective mechanisms in most jurisdictions.</p>

<p>Old-growth systems perform ecological functions that plantation forestry cannot replicate. Deep carbon sequestration in soil, root systems, and accumulated woody biomass represents carbon stocks that took centuries to accumulate and that are released rapidly upon clearing. Stable watershed regulation — maintaining groundwater levels and moderating flood response — depends on old-growth root system complexity and soil structure built over long timescales. Habitat provision for species requiring interior forest conditions, species that cannot survive in forest fragments or plantation monocultures, depends on old-growth extent and continuity. Mycorrhizal network complexity — the underground fungal systems that underpin nutrient cycling and inter-tree communication — develops over timescales that plantation rotation cycles cannot accommodate.</p>

<p>The loss of old-growth is not simply the removal of large trees. It is the dismantling of biological systems that took centuries to assemble and that perform functions essential to regional ecological stability.</p>

<h3>1.3 Plantation monoculture and its ecological costs</h3>

<p>Industrial forestry has responded to old-growth depletion by expanding plantation forestry — the cultivation of fast-growing monoculture species across cleared land. The dominant plantation species globally — eucalyptus, pine, poplar, acacia — are selected for growth rate rather than ecological fit. They grow fast. They are genetically uniform. They produce harvestable timber in rotation cycles of 7–25 years. They are, by every ecological measure, a poor substitute for what they replaced.</p>

<p>Plantation monocultures exhibit structural simplicity: single-age, single-species stands with suppressed understory, degraded soil biology, reduced water retention capacity, and near-zero habitat value for native fauna. The soil-to-canopy carbon density of a plantation is a fraction of the old-growth system it replaced. Eucalyptus plantations in particular are associated with significant water table depression, soil acidification, and the near-complete exclusion of native plant species from the plantation floor.</p>

<p>The plantation model has created an ecological trap that the industry describes as sustainability: trees are replanted after harvest, therefore the system is sustainable. The claim elides the categorical difference between what was present before harvesting and what is planted in its place. A 25-year eucalyptus plantation is not equivalent to a 400-year mixed hardwood forest. Asserting equivalence requires ignoring everything that matters ecologically.</p>

<h3>1.4 The timber supply chain: structured waste</h3>

<p>Even setting aside extraction-phase ecological damage, the timber supply chain converts raw biomass to finished objects at catastrophic inefficiency. The transformation of a standing tree into a delivered piece of furniture involves: felling and extraction, with significant carbon release from root system and soil disruption; heavy machinery transport to mill on fossil fuel-intensive extraction roads; primary milling, in which 20–40% of timber volume is lost to sawdust, edgings, and waste slab; energy-intensive kiln drying; secondary processing and grading; long-distance freight, often international; fabrication with further material loss in cutting, shaping, and joining; adhesive application and finishing; and retail distribution.</p>

<p>A chair produced by conventional timber supply chains may incorporate less than 15% of the biomass of the harvested tree as finished product. The remainder is waste, combustion fuel, or landfill. The system is not optimised for efficiency — it is optimised for the extraction of value from available biomass, which is a categorically different objective.</p>

<h3>1.5 Climate implications</h3>

<p>The climate implications of industrial timber extraction operate at multiple scales. The direct carbon release from deforestation — the conversion of standing forest biomass and soil carbon to atmospheric CO₂ — contributes approximately 10% of annual global greenhouse gas emissions. Old-growth clearance for timber and pulpwood production is a significant component of this figure.</p>

<p>Beyond direct emissions, the loss of old-growth forest removes long-term carbon sinks that are not replaceable on human timescales. An old-growth forest accumulates carbon across centuries; its removal releases that carbon rapidly and replaces it with a plantation that will accumulate a fraction of the original density in a fraction of the time before it, too, is harvested. The net effect across successive plantation rotations is not carbon neutrality — it is a persistent reduction in the standing carbon stock of the landscape.</p>

<p>The hydrological implications are equally significant. Forest systems regulate regional precipitation through evapotranspiration. Large-scale deforestation has been associated with measurable reductions in regional rainfall in multiple major forest zones. The disruption of these systems has implications for agricultural productivity across regions that depend on forest-mediated rainfall patterns.</p>

<h3>1.6 Social and community impacts</h3>

<p>Industrial logging has demonstrably damaged indigenous and local communities across every major timber-producing region. Forest-dependent communities lose livelihood, food security, and cultural continuity when old-growth systems are cleared. Traditional knowledge systems developed over generations to manage and coexist with specific forest ecosystems are rendered irrelevant by clearance. These social costs are not captured in timber industry economics.</p>

<p>Where regulatory frameworks exist to protect indigenous land tenure and forest rights, they are routinely circumvented through legal reclassification of old-growth as degraded secondary forest, and through the conversion of community tenure to commercial concession by administrative mechanisms. The global timber trade is a significant vector for organised criminality: illegal logging accounts for an estimated 15–30% of global timber trade by volume, with particularly high rates in high-biodiversity regions where enforcement capacity is limited.</p>

<p>The rural communities hosting legitimate plantation forestry operations do not uniformly benefit from its presence. Plantation operations are typically capital-intensive and employment-light relative to the land area they occupy. The displacement of mixed smallholder agriculture by plantation monoculture has contributed to rural depopulation and economic marginalisation in multiple regions.</p>

<h2>2. Form — Directed Organismal Architecture</h2>

<h3>2.1 Theoretical basis</h3>

<p>Form operates from a single premise: the geometry of a finished structural object can be encoded into the developmental programme of a living organism before growth begins. If the organism's growth trajectory is specified at the genetic level, and if the growth environment provides conditions for that trajectory to execute faithfully, the organism will grow into the finished object. The object does not need to be extracted from the organism — it is the organism.</p>

<p>This is not a post-processing approach. Form does not bend, cut, steam, or coerce wood into shapes after growth. The geometry is encoded in the sequence before the organism is planted. The organism's growth is the manufacturing process. When growth is complete, the manufacturing process is complete.</p>

<h3>2.2 Biological mechanisms</h3>

<p>Directed growth in biological systems is well-established at the cellular and tissue level. Woody perennial organisms possess endogenous growth direction mechanisms — apical dominance, gravitropism, phototropism, differential auxin transport — that already produce complex three-dimensional structures in response to environmental conditions. Form's modifications work with these mechanisms rather than against them, inserting sequence-level instructions that redirect existing developmental machinery toward specified geometric outcomes.</p>

<p>The primary targets of Form's sequence modification programme are: auxin biosynthesis and transport genes, which control differential growth rates and directional growth responses; wood formation genes governing secondary cell wall deposition, which control material density and mechanical properties at specified positions in the growing structure; programmed senescence signals in specific cell populations, which allow the termination of growth in specified regions while growth continues elsewhere; and tropistic response modifiers, which adjust the organism's responses to gravity and light stimuli to direct growth trajectories in three-dimensional space.</p>

<p>The interaction of these modified systems produces an organism whose growth trajectory follows a specified path through three-dimensional space, rather than the default upward-branching architecture of the wild-type organism. The trajectory is the design. The grown structure is the product.</p>

<h3>2.3 Prior work and scientific foundation</h3>

<p>Form's approach builds on an established scientific foundation in plant synthetic biology. Stable transgenic modification in woody perennials has been demonstrated across multiple species. Targeted manipulation of auxin transport pathways to control differential growth has been achieved at research scale. Controlled variation in wood density through manipulation of secondary cell wall deposition programmes has been published in peer-reviewed literature. Stable inheritance of modified traits through vegetative propagation — essential for maintaining design fidelity across commercial production — has been demonstrated in multiple relevant species.</p>

<p>The novel contribution of Form's programme is the integration of these individual capabilities into a unified design-to-growth pipeline: a system in which a specified object geometry can be translated into a set of sequence modifications, those modifications introduced into a planting unit, and the planting unit grown under specified environmental conditions to produce the target object. Form's current prototype results demonstrate that full-geometry specification in a woody perennial organism is feasible.</p>

<h3>2.4 Current prototype state</h3>

<p>Form's current prototype phase is producing functional objects at laboratory scale. Initial target objects have been selected for their combination of structural simplicity and commercial familiarity: a stool, a shelf bracket, and a curved panel suitable for use as a chair back. Each prototype is grown as a single organism. There are no joints. There is no post-growth processing beyond surface finishing where required by the specific object's application.</p>

<p>Growth times at current prototype scale range from 8 to 26 months depending on object complexity and target species. Current protocols are designed to maximise data collection on growth trajectory fidelity and structural integrity rather than production efficiency. Growth time compression through environmental protocol optimisation is an active research priority. A target growth time of 6–18 months for the initial commercial product range is considered achievable within the current development timeline.</p>

<p>Prototype structural testing has confirmed that objects grown under Form's protocols meet or exceed the structural performance of equivalent conventionally manufactured objects. Material properties are consistent with those of the target species under conventional growth conditions, with modifications in local density distribution where specified by the object design.</p>

<h3>2.5 Species selection</h3>

<p>Current prototype work is conducted primarily in fast-growing woody perennials with well-characterised genomes and established transformation protocols. Populus (poplar), Salix (willow), and Eucalyptus are the primary candidate species for early commercial deployment, selected for their combination of growth rate, transformation tractability, and adequate material properties. These species are capable of producing structurally sufficient material within growth cycles compatible with commercial viability.</p>

<p>Additional species with superior material properties — Quercus (oak), Juglans (walnut), Fraxinus (ash), Acer (maple) — are under investigation for premium product lines where longer growth cycles are commercially viable and where material character commands price premiums. The Form catalogue is expected to span utilitarian fast-growth objects and premium slow-growth objects, all carrying equivalent ecological credentials regardless of species.</p>

<h2>3. Pathway to Scale</h2>

<h3>3.1 The farm integration model</h3>

<p>Form's initial commercial phase is a distributed biological network, not a factory. The model mirrors the approach developed under Mammalian Biotech's Pure Culture programme: integration of Form cultivation into existing agricultural infrastructure, converting underutilised or transitioning farm land into biological growth environments.</p>

<p>The Form growth cycle is compatible with existing covered agricultural structures. Polytunnels, glasshouses, and converted livestock buildings provide the climate stability and light access required for reliable growth trajectory execution. These structures already exist across agricultural landscapes in every Form target market. They require no specialist modification for Form cultivation. The infrastructure investment has already been made by the agricultural sector. Form provides the biological programme that puts it to new use.</p>

<h3>3.2 The farm operator model</h3>

<p>Form farm operators grow to specification. Each operator receives: genetically modified planting stock configured for a specific object design; a growth environment specification covering temperature range, light regime, substrate composition, and irrigation parameters; monitoring protocols and remote technical support from Form's agronomic team; and a guaranteed offtake agreement at a fixed price per completed object.</p>

<p>The farmer's role is analogous to contract manufacturing: they provide the controlled environment and operational management; Mammalian Biotech provides the biological design, growth monitoring infrastructure, quality assurance framework, and market access. Farmers benefit from a predictable income stream independent of commodity price volatility, weather-dependent yield, and intensifying input costs. The Form growth cycle, operating within covered structures, is substantially less exposed to short-term weather variation than field agriculture. The primary operator risk is growth trajectory deviation, which the monitoring system is designed to detect and respond to early in the growth cycle.</p>

<h3>3.3 Scaling the network</h3>

<p>The Form farm network is designed to scale by geographic distribution rather than site concentration. A network of 500 small-to-medium farm operators growing to specification is more resilient, more politically viable, and more supply-chain efficient than an equivalent centralised facility. Single-site concentration creates catastrophic single points of failure. A distributed network is inherently more robust.</p>

<p>The distributed model enables regional material specialisation. Operators in appropriate climates cultivate species suited to their conditions, delivering natural variation in grain, colour, and finish that is commercially valuable and ecologically appropriate. A Form stool grown in Populus in the English Midlands will be materially distinct from one grown in Eucalyptus in southern Spain. Both are the correct object. The variation is a feature.</p>

<p>Mammalian Biotech projects the Form farm network reaching 200 operators within 36 months of commercial launch, producing a product range of 12 object types. Operator recruitment has commenced. Preliminary site assessments are underway in three regions.</p>

<h2>4. The Consumer Endpoint</h2>

<h3>4.1 The Form domestic unit</h3>

<p>The long-term endpoint for Form is direct consumer participation in biological manufacturing. The Form domestic unit — Form/H — is a compact growth environment designed for installation in a standard domestic space: a garage, a utility room, a covered outdoor area. The unit provides climate control, substrate management, irrigation, and growth monitoring within a self-contained system requiring no specialist knowledge to operate.</p>

<p>A consumer selects an object from the Form catalogue, installs a prepared planting unit — a pre-modified seedling in its substrate — and monitors growth via a companion application. The application provides real-time growth status, environmental parameter alerts, and projected completion timing. At the conclusion of the growth cycle — projected at 10–18 months for the initial home unit range — the object is complete. No assembly. Ready to use.</p>

<h3>4.2 Design and customisation</h3>

<p>The Form catalogue is not a closed specification. The companion platform allows consumers to select from pre-designed objects or to participate in a design programme that translates specified dimensional requirements into growth parameters. Not every specification is biologically feasible within a single growth cycle, and the design programme communicates constraints clearly. Within the feasible space, Form/H enables a degree of object customisation that conventional furniture manufacturing cannot economically offer at any comparable price point.</p>

<p>The long-term development roadmap includes consumer-facing design tools allowing users to specify objects within a biologically constrained parameter space, with real-time feedback on growth time, material character, and structural performance. The vision is a design environment in which the constraints are biological rather than economic — in which the question is not what can we afford to make, but what can we grow.</p>

<h3>4.3 Implications for the timber supply chain</h3>

<p>Widespread adoption of Form at both farm-network and consumer scales eliminates demand for virgin timber in the structural object market. Unlike partial substitution strategies — engineered wood products, reclaimed timber, sustainability certification schemes — Form does not reduce timber consumption at the margin. It eliminates it for the product categories it addresses. A consumer who grows their furniture does not purchase furniture made from extracted timber. A Form farm operator growing structural panels does not consume milled lumber. The demand signal that sustains industrial forestry is removed.</p>

<p>The secondary effects of this demand removal are significant. Plantation forestry, which has expanded to meet timber demand across regions where old-growth systems have been cleared, would face a structurally altered market. Land currently in plantation rotation could, under appropriate policy conditions, be managed for ecological restoration rather than timber production. The biodiversity, carbon sequestration, and hydrological functions lost to plantation expansion could begin to recover.</p>

<p>Form is not a greener version of the existing supply chain. It is a replacement for it.</p>

<h2>5. Research Programme and Outlook</h2>

<h3>5.1 Current research priorities</h3>

<p>Form's active research priorities are: expanding the target object library from three prototypes to twelve commercially viable objects; compressing growth timelines through optimised environmental protocols; developing robust quality assurance systems for growth trajectory verification at scale; and initiating the design and prototyping of the Form/H domestic unit.</p>

<p>Parallel to the object development programme, Form is conducting fundamental research on the long-term genetic stability of the modified sequence set across multiple growth cycles and vegetative propagation events. Commercial production viability depends on consistent growth trajectory fidelity across generations of planting stock. Demonstrating this fidelity is a prerequisite for commercial launch.</p>

<h3>5.2 Farm network development</h3>

<p>Farm network partner recruitment is underway. Mammalian Biotech is in preliminary discussions with agricultural operators across three regions, with formal partnership agreements expected within 18 months. Farm site preparation protocols — covering substrate specification, structure modification guidelines, and monitoring system installation — are in development. Operator training programmes covering growth environment management, trajectory monitoring, and quality assurance procedures are being designed in parallel.</p>

<h3>5.3 Regulatory pathway</h3>

<p>Form's genetic modification programme operates within applicable regulatory frameworks in its current research jurisdiction. Commercial deployment of genetically modified organisms in covered agricultural environments requires regulatory approval specific to each jurisdiction of deployment. Containment within covered structures reduces the regulatory complexity associated with open-environment release, and Form's initial commercial deployment model is designed around contained cultivation to manage this regulatory pathway. Mammalian Biotech is engaged in preliminary regulatory dialogue in two target markets.</p>

<h3>5.4 Development timeline</h3>

<p><strong>Months 1–12:</strong> Expanded prototype library targeting 12 object types; growth protocol optimisation for reduced cycle time; Form/H initial design specification.</p>

<p><strong>Months 12–24:</strong> Farm network partner recruitment targeting 50 operators; site preparation and operator training programme development; Form/H prototype build and internal environmental testing.</p>

<p><strong>Months 24–36:</strong> Commercial launch of farm network targeting 200 operators across 12 object types; Form/H field trial with closed consumer cohort of 50 units; expanded species programme for premium catalogue development.</p>

<p><strong>Months 36–48:</strong> Form/H commercial launch; expanded farm network targeting 500 operators; expanded catalogue targeting 30 object types; preliminary open-environment regulatory submissions in lead markets.</p>

<h2>6. Conclusion</h2>

<p>The global timber industry is a structurally inefficient, ecologically destructive, and in significant part illegally operated system that persists because no viable alternative at commercial scale has previously existed. The industry has responded to criticism with certification schemes, sustainability commitments, and plantation expansion programmes. None of these have meaningfully reduced the rate of old-growth loss or addressed the fundamental inefficiency of the extraction-to-product supply chain.</p>

<p>Form is a structural alternative, not a modification of the existing system. Directed organismal architecture — encoding structural geometry into biological developmental programmes — eliminates timber extraction, eliminates the milling and fabrication supply chain, and replaces them with a distributed biological network that produces finished structural objects as organisms. The product is the organism. The manufacturing process is growth.</p>

<p>The ecological implications of Form's full-scale deployment are not marginal improvements on a damaged status quo. They are the removal of the demand signal that sustains industrial forestry. Old-growth forests are not cut down because people enjoy cutting down forests. They are cut down because there is a market for what the timber produces. Remove the market. The forests stop falling.</p>

<p>The path to that outcome runs through a working prototype, a network of farm operators, and a domestic growth unit. All three are in active development. Form is not a distant aspiration. It is an active research programme with a defined delivery timeline and prototype results that confirm the feasibility of the approach.</p>

<p>Mammalian Biotech is building the system that replaces the chainsaw with a seed.</p>"""

    # Check for existing pages
    existing = api_get("pages/?filter=slug:form,slug:form-paper&fields=id,slug")["pages"]
    existing_slugs = {p["slug"] for p in existing}

    if "form" not in existing_slugs:
        print("Creating Form summary page...")
        create_page(
            "Form",
            "form",
            SUMMARY_HTML,
            excerpt="Directed growth of woody perennial organisms into finished structural objects. No extraction. No milling. No joinery."
        )
        print(f"  ✓ {GHOST_URL}/form/")
    else:
        print("Form summary page already exists, skipping.")

    if "form-paper" not in existing_slugs:
        print("Creating Form research paper...")
        create_page(
            "Form: Directed Organismal Architecture as a Response to the Global Timber Extraction Crisis",
            "form-paper",
            PAPER_HTML,
            custom_template="page-pure-culture-paper",
            excerpt="Encoding structural geometry into biological developmental programmes to eliminate industrial forestry and deliver distributed, scalable production of structural objects"
        )
        print(f"  ✓ {GHOST_URL}/form-paper/")
    else:
        print("Form paper already exists, skipping.")

    # Update projects page Form link
    print("Updating Projects page Form link...")
    proj_data = api_get("pages/?filter=slug:projects&formats=html")["pages"]
    if proj_data:
        proj = proj_data[0]
        old_html = proj["html"]
        new_html = (old_html
            .replace('href="http://localhost:2370/tag/form/"', 'href="/form/"')
            .replace('href="/tag/form/"', 'href="/form/"'))
        if new_html != old_html:
            update_page_html(proj["id"], proj["updated_at"], new_html)
            print("  ✓ Updated to /form/")
        else:
            print("  Already correct or link not found in expected form")

    print("\nAll done.")

if __name__ == "__main__":
    main()
