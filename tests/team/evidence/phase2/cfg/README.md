# Booking control-flow evidence

The full drawing is a render of the original 69-node, 91-edge Mermaid definition for [book_appointment at lines 213–339](../../../../../backend/routes/patient.py#L213-L339). It preserves each numbered node, edge and path to the shared exit. The archive remains the master source for numbered labels and edges.

| Artifact | Use |
|---|---|
| [Original graph definition and edge list](../closure/booking-cfg.md) · [exact extracted source](booking-cfg-full.mmd) | Hand-trace the logic and reproduce the complete graph. |
| [Full Mermaid SVG](booking-cfg-full.svg) | Open directly in a browser and zoom as needed. Its size is unsuitable for a single Word page. |
| [Overview definition](booking-cfg-overview.mmd) · [SVG](booking-cfg-overview.svg) · [Word figure PNG](booking-cfg-overview.png) | Eight-node simplified overview for readable report presentation. It is not the graph used for the count. |
| [Render and source verification](render-verification.json) | Mermaid 11.12.2 official npm distribution rendered the sources in Chromium through Playwright. The verification matched all 69 SVG node IDs and 91 edge endpoint pairs against the original definition. Independent AST control-flow reconstruction matched every source-to-destination edge and its branch label under the documented convention. |
| [Genuine Sonar measures](sonar-run-46142125432-measures.json) · [CI run 46142125432](https://github.com/i243086-dotcom/Medihub-SQE/actions/runs/46142125432) | PR #19 head `d264c0c577d1fab6ad7f4f5e8210ee936814b6ef`. The scanner analyzed merge checkout `e6421e82096a12ea54cb3d96163a94aa23251b02`, and the exported `FIL` component for `backend/routes/patient.py` has cyclomatic complexity 82. |

The 23 split nodes comprise 20 explicit condition checks and three abstracted handled-exception dispatches. Each has two successors. The graph has 45 single-successor nodes and one sink. This gives **91 − 69 + 2(1) = 24**, independently **1 + 23 = 24**.

Open the complete `.mmd` definition in a Mermaid-compatible renderer for a fresh SVG. The checked-in figures were produced by the official Mermaid JavaScript renderer, not by a screenshot of a testing tool. [Hand calculation, counting conventions and official Sonar references](../../../../../docs/team/HAND_CALCULATED_CYCLOMATIC_COMPLEXITY_GUIDE.md)
