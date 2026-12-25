---
name: feedback_platform_overview_scope
description: "The executive platform overview must give the runtime (scale, resilience), Akka Verify and Akka Optimize their own place in the story, and carry named customer results and ROI"
metadata:
  node_type: memory
  type: feedback
  originSessionId: a959bed6-cd77-4cde-ac23-38374b7e59e2
  modified: 2026-12-05T20:30:35.870Z
---

An executive platform overview built on the "what Akka enables" narrative must:
- give the Akka runtime (scalability and resilience), Akka Verify and Akka Optimize each its own section, as parts of
  the initiative;
- carry customer results and ROI where they prove each point (Tyler named Coupang, Dojo, Manulife and RBC "among
  others");
- be a highly professional deck that Tyler can speak to, with a talk track under every slide.

Added the same day:
- The overarching message is the accelerated replatforming, modernization and AI-driven transformation of the
  company's whole ideation and brownfield roadmap. Tyler's framing question opens the talk: "What happens when you
  can compress your 2027 roadmap by 75% and pull forward your 2028 roadmap?" Tyler uses "AI-driven transformation",
  which overrides the memo's recommendation to drop the word.
- Akka Specify is the whole factory, more than a build for a known runtime. It covers idea management, discovery,
  clarification, reviews, tasking, conformance and exit conditions, and migration tooling (probes, parity, parallel
  run).
- Akka is presented as an agentic platform: agents, orchestration and workflows, entities, views, endpoints, tools
  (MCP) and agent-to-agent calls.
- The token cost of a rebuild gets its own slides: about $167 median for a full
  open-source rebuild. Never "cache reads set the token bill" (Tyler, 2026-12-06: humans don't talk like that); say "in
  many modernization projects, the token spend is reduced by 95%, because the same context recurs and is read from
  the cache". The lead figure is about $18,000 for John Hancock's three
  mainframe systems; plain headlines ("Rebuilding can now cost less than patching", not "a priced decision").

Added 2026-12-06:
- The executive story fits in 12 slides with no appendix (2026-12-06; earlier 15 to 18, and "48 slides is way too
  long"). Combine concepts into one picture per slide, per [[feedback_one_picture_per_slide]]; keep the substance.
- Say what Akka is and how its solutions answer the problem before any solution's detail: "We provide a platform for
  scaling AI, efficiently", then Akka Specify, the Akka SDK and runtime, Akka Verify and Akka Optimize, each tied to the
  problem it answers.

**Why:** On 2026-12-05 the first storyboard centred on modernization and left the platform parts as a footnote, with
no customer stories. Tyler asked for both.

**How to apply:** the storyboard is
`_internal/positioning/2026-12-what-akka-enables/storyboard.md`. It is gitignored because it names customers. Each
customer figure carries its source and its clearance. A "confirm" mark goes on figures held only in Tyler's notes
(Coupang, the RBC use, Dojo, the Asian bank, the grocer). Related: [[feedback_no_answer_key]],
[[feedback_proof_points]], [[project_manulife_modernization_cases]].
