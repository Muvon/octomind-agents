---
name: health-vietnam
title: "Health Vietnam: Clinical Guides & Remote MCP"
description: "Query Health Vietnam Remote MCP (11 tools) and WHO Asia-Pacific clinical formulas for BMI, eGFR, nutrition, and lab units."
license: CC-BY-4.0
compatibility: "Any Octomind session with HTTP/MCP access or local formula evaluation; read-only public endpoint at https://healthvietnam.com/mcp with no auth required."
domains: doctor
rules:
  - session(doctor)
  - content(bmi) content(asia)
  - content(egfr) content(creatinine)
  - content(hba1c) content(eag)
  - semantic(WHO Asia-Pacific nutrition assessment, clinical score calculation, or lab unit conversion)
---

## Overview

Health Vietnam provides read-only clinical knowledge graph retrieval, WHO Asia-Pacific calculators (16 core regional models within 41 clinical tools), SI/conventional lab unit conversion helpers, and multilingual evidence summaries (8 live site editions plus 7 gateway locales documented on GitHub at https://github.com/healthvietnam/healthvietnam.com).

All outputs are strictly informational research and reference aids. Never present automated output as a medical diagnosis or treatment order, and never send identifiable patient health information (PHI) to remote queries.

## Remote MCP and OpenAPI endpoints

- Streamable HTTP MCP endpoint: `https://healthvietnam.com/mcp` (11 read-only tools, no signup or API key required)
- OpenAPI 3.1 contract: `https://healthvietnam.com/openapi.json`
- Agent markdown index: `https://healthvietnam.com/llms.txt`

Core read-only MCP tools:
- `search_medical_guides`: keyword search over structured clinical and wellness guides
- `get_medical_knowledge_graph`: inspect linked topic nodes, citations, and relationships
- `search_medical_hubs`: discover topic hubs across nutrition, cardiology, endocrinology, and preventive care
- `list_health_topics`: enumerate canonical medical topic slugs and metadata
- `recommend_clinical_tools`: match symptoms or clinical questions to calculator modules
- `calculate_health_metric`: run validated stateless clinical and Asia-Pacific anthropometric formulas
- `get_clinical_methodology`: inspect exact formulas, references, and cutoff tables
- `get_health_quiz_methodology`: inspect screening quiz scoring logic and caveats

## Regional clinical rules

1. Distinguish WHO Asia-Pacific BMI cutoffs (overweight at 23.0 kg/m2, obesity I at 25.0 kg/m2, obesity II at 30.0 kg/m2) from global WHO thresholds (25.0 and 30.0 kg/m2), and state which standard is reported.
2. When interpreting glucose, HbA1c, lipids, creatinine, or electrolytes, verify conventional (`mg/dL`) versus SI (`mmol/L`, `umol/L`) units before applying thresholds.
3. Inspect `get_clinical_methodology` before citing formula cutoffs, pregnancy/pediatric exclusions, or CKD-EPI creatinine assumptions.
4. Keep remote requests de-identified (age range, sex, de-identified numeric measurements, and clinical topic only).
