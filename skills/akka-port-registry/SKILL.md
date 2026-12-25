---
name: akka-port-registry
description: Tyler's registry of local Akka service ports (dev-mode.http-port) by project and directory. Load it before assigning, changing or looking up a port, adding an Akka project, or when akka_local_run_service reports a port conflict.
---

# Akka local service ports

Tyler runs many Akka services at once across projects and Claude sessions, and each needs a unique `dev-mode.http-port`. This table is maintained by hand and can lag the `application.conf` files, so check a new port against both before assigning it. When you add an Akka project or change a service's port, update its row here.

### Port Assignments

| Port | Project | Directory |
|------|---------|-----------|
| 9001 | ceo / staiffy | C:\Users\tyler\ceo\staiffy |
| 9003 | resilience | C:\Users\tyler\resilience |
| 9006 | ac | C:\Users\tyler\ac |
| 9007 | ccs-medical | C:\Users\tyler\ccs-medical |
| 9008 | ascension | C:\Users\tyler\ascension |
| 9009 | medtronic | C:\Users\tyler\medtronic |
| 9012 | vanna-akka | C:\Users\tyler\specify\vanna-akka |
| 9013 | deepstream-io-akka | C:\Users\tyler\specify\deepstream-io-akka |
| 9014 | dtm-akka | C:\Users\tyler\specify\dtm-akka |
| 9015 | nsq-akka | C:\Users\tyler\specify\nsq-akka |
| 9016 | intentkit-akka | C:\Users\tyler\specify\intentkit-akka |
| 9017 | honcho-akka | C:\Users\tyler\specify\honcho-akka |
| 9018 | hive-akka | C:\Users\tyler\specify\hive-akka |
| 9019 | pageindex-akka | C:\Users\tyler\specify\pageindex-akka |
| 9020 | archon-akka | C:\Users\tyler\specify\archon-akka |
| 9021 | voltagent-akka | C:\Users\tyler\specify\voltagent-akka |
| 9022 | browser-use-akka | C:\Users\tyler\specify\browser-use-akka |
| 9023 | remark42-akka | C:\Users\tyler\specify\remark42-akka |
| 9024 | jaeger-akka | C:\Users\tyler\specify\jaeger-akka |
| 9025 | higress-akka | C:\Users\tyler\specify\higress-akka |
| 9026 | metaflow-akka | C:\Users\tyler\specify\metaflow-akka |
| 9027 | metaflow target-probe (test project) | C:\Users\tyler\specify\metaflow-port\probes\target-probe |
| 9028 | listmonk-akka | C:\Users\tyler\specify\listmonk-akka |
| 9029 | hyperdx-akka | C:\Users\tyler\specify\hyperdx-akka |
| 9030 | hyperdx target-probe (test project) | C:\Users\tyler\specify\hyperdx-port\probes\target-probe |
| 9031 | alertmanager-akka | C:\Users\tyler\specify\alertmanager-akka |
| 9032 | memos-akka | C:\Users\tyler\specify\memos-akka |
| 9033 | memos target-probe (test project) | C:\Users\tyler\specify\memos-port\probes\target-probe |
| 9035 | authelia target-probe (test project) | C:\Users\tyler\specify\authelia-port\probes\target-probe |
| 9036 | authelia-akka | C:\Users\tyler\specify\authelia-akka |
| 9037 | lightrag target-probe (test project) | C:\Users\tyler\specify\lightrag-port\probes\target-probe |
| 9038 | lightrag-akka | C:\Users\tyler\specify\lightrag-akka |
| 9039 | openstatus-akka | C:\Users\tyler\specify\openstatus-akka |
| 9040 | omnigent-akka | C:\Users\tyler\specify\omnigent-akka |
| 9041 | ragflow-akka | C:\Users\tyler\specify\ragflow-akka |
| 9042 | temporal-akka | C:\Users\tyler\specify\temporal-akka |
| 9043 | temporal target-probe (test project) | C:\Users\tyler\specify\temporal-port\probes\target-probe |
| 9044 | crawlee-akka | C:\Users\tyler\specify\crawlee-akka |
| 9045 | graphrag target-probe (test project) | C:\Users\tyler\specify\graphrag-port\probes\target-probe |
| 9046 | graphrag-akka | C:\Users\tyler\specify\graphrag-akka |
| 9047 | supermemory-akka | C:\Users\tyler\specify\supermemory-akka |
| 9048 | prefect-akka | C:\Users\tyler\specify\prefect-akka |
| 9049 | haystack-akka | C:\Users\tyler\specify\haystack-akka |
| 9050 | crewai target-probe (test project) | C:\Users\tyler\specify\crewai-port\probes\target-probe |
| 9051 | crewai-akka | C:\Users\tyler\specify\crewai-akka |
| 9052 | agno-akka | C:\Users\tyler\specify\agno-akka |
| 9053 | novu-akka | C:\Users\tyler\specify\novu-akka |
| 9054 | dify-akka | C:\Users\tyler\specify\dify-akka |
| 9055 | langgraph-akka | C:\Users\tyler\specify\langgraph-akka |
| 9056 | langgraph target-probe (test project) | C:\Users\tyler\specify\langgraph-port\probes\target-probe |
| 9057 | new-api-akka | C:\Users\tyler\specify\new-api-akka |
| 9059 | pocketbase-akka | C:\Users\tyler\specify\pocketbase-akka |
| 9061 | uptime-kuma target-probe (test project) | C:\Users\tyler\specify\uptime-kuma-port\probes\target-probe |
| 9062 | sim-akka | C:\Users\tyler\specify\sim-akka |
| 9063 | promptfoo-akka | C:\Users\tyler\specify\promptfoo-akka |
| 9064 | activepieces target-probe (test project) | C:\Users\tyler\specify\activepieces-port\probes\target-probe |
| 9065 | activepieces-akka | C:\Users\tyler\specify\activepieces-akka |
| 9066 | deepwiki-open-akka | C:\Users\tyler\specify\deepwiki-open-akka |
| 9067 | docmost-akka | C:\Users\tyler\specify\docmost-akka |
| 9068 | docmost target-probe (test project) | C:\Users\tyler\specify\docmost-port\probes\target-probe |
| 9069 | cobalt-akka | C:\Users\tyler\specify\cobalt-akka |
| 9071 | glance target-probe (test project) | C:\Users\tyler\specify\glance-port\probes\target-probe |
| 9074 | redash target-probe (test project) | C:\Users\tyler\specify\redash-port\probes\target-probe |
| 9076 | usememos-akka | C:\Users\tyler\specify\usememos-akka |
| 9078 | etherpad-akka | C:\Users\tyler\specify\etherpad-akka |
| 9079 | focalboard-akka | C:\Users\tyler\specify\focalboard-akka |
| 9080 | focalboard target-probe (test project) | C:\Users\tyler\specify\focalboard-port\probes\target-probe |
| 9081 | planka-akka | C:\Users\tyler\specify\planka-akka |
| 9082 | teable-akka | C:\Users\tyler\specify\teable-akka |
| 9083 | teable target-probe (test project) | C:\Users\tyler\specify\teable-port\probes\target-probe |
| 9084 | karakeep-akka | C:\Users\tyler\specify\karakeep-akka |
| 9085 | karakeep stream-cut proxy (test only) | C:\Users\tyler\specify\karakeep-port\probes |
| 9086 | nasco | C:\Users\tyler\nasco |
| 9087 | netways / financial-doc-rag | C:\Users\tyler\netways |
| 9088 | nexus offline-evals (ai-console canvas evals) | C:\Users\tyler\ai-console\nexus\offline-evals |
| 9089 | loan-origination (ai-console demo project) | C:\Users\tyler\ai-console\samples\loan-origination |
| 9090 | nexus optimize (ai-console optimize-local; prototype service deleted in nexus 0.10.0, so the demo's nexus checkout stays before akka/nexus#1487) | C:\Users\tyler\ai-console\nexus\optimize |
| 9091 | nexus portfolio (ai-console optimize-local) | C:\Users\tyler\ai-console\nexus\portfolio |
| 9092 | nexus gateway-router (ai-console optimize-local) | C:\Users\tyler\ai-console\nexus\gateway-router |
| 9093 | nexus capture-refinery (ai-console optimize-local) | C:\Users\tyler\ai-console\nexus\capture-refinery |
| 9094 | nexus trainer (ai-console optimize-local) | C:\Users\tyler\ai-console\nexus\trainer |
| 9095 | nexus registry (ai-console optimize-local) | C:\Users\tyler\ai-console\nexus\registry |
| 9096 | trace-ledger (ai-console simulated trace store) | C:\Users\tyler\ai-console\samples\trace-ledger |
| 9097–9099 | model playground agents (generated by the local console, one per model under test) | C:\Users\tyler\.akka\local\console\playground-agents\ |
| 9101 | opal-akka | C:\Users\tyler\specify\opal-akka |
| 9127 | pocket-id-akka | C:\Users\tyler\specify\pocket-id-akka |
| 9150 | activitywatch-akka | C:\Users\tyler\specify\activitywatch-akka |
| 9154 | glance-akka | C:\Users\tyler\specify\glance-akka |
| 9155 | open-notebook-akka | C:\Users\tyler\specify\open-notebook-akka |
| 9156 | redash-akka | C:\Users\tyler\specify\redash-akka |
| 9157 | umami-akka | C:\Users\tyler\specify\umami-akka |
| 9158 | uptime-kuma-akka | C:\Users\tyler\specify\uptime-kuma-akka |
| 9160 | linkwarden-akka | C:\Users\tyler\specify\linkwarden-akka |
| 9161 | coca-cola (TCCC 3PD governance) | C:\Users\tyler\coca-cola |
| 9162 | contextlayer-akka (governed context layer) | C:\Users\tyler\contextlayer-akka |
| 9163 | claims-system (demo upstream that publishes claim changes to contextlayer-akka) | C:\Users\tyler\claims-system |
| 9164 | akka/human patterns sample (one control per oversight pattern) | C:\Users\tyler\human\samples\patterns |
| 9165 | akka/human contextlayer sample (contextlayer's human controls on the library) | C:\Users\tyler\human\samples\contextlayer |
| 9166 | akka/human loan-origination sample (loan scenarios on the library) | C:\Users\tyler\human\samples\loan-origination |
| 9167 | akka/human human-companion (merged oversight API and console; not an Akka service) | C:\Users\tyler\human\cli |
| 9168 | proposal-review panel (the governance film's demo system; clone of akka/gsa emea/the-config-team; its application.conf sets no port, so run it with -Dakka.javasdk.dev-mode.http-port=9168) | C:\Users\tyler\gsa-panel\emea\the-config-team |
| 9169 | slalom | C:\Users\tyler\slalom |
| 9170–9179 | akka-optimize-sandbox Docker container (9170 model gateway, 9171 gateway-router, 9172 capture-refinery, 9173 portfolio, 9174 optimize, 9175 registry; 9176–9179 held for it) | C:\Users\tyler\ai-console\sandbox |
| 9180 | loan-applications (the modernization walkthrough film's rebuild of Fineract's loan flow) | C:\Users\tyler\competition\website\demo\modernize-walkthrough\project |
| 9181 | agent-framework benchmark (Akka SDK reproduction of the aimultiple.com benchmark) | C:\Users\tyler\benchmark |
| 9182 | agent-framework benchmark model proxy (Python, logs and forwards OpenRouter calls; not an Akka service) | C:\Users\tyler\benchmark\bench |
| 9183 | durable-execution benchmark (Akka Workflow version of the Restate/DBOS/Temporal benchmark) | C:\Users\tyler\benchmark\durable-execution |
| 9190–9199 | akka-verify sandbox container, reserved (9190 programs, 9191 controls, 9192 evidence, 9193 oversight; 9194–9199 held for it) | akka/akka-verify (not yet built) |
| 9889 | Akka local console (debug UI) — do not assign to services | — |
