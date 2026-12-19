---
name: doctor-medication-info
title: "Medication Information: Mechanisms and Side Effects"
description: "Explains how a drug works: mechanism, uses, side effects, contraindications, monitoring and special populations by class. Information only."
license: Apache-2.0
compatibility: "Requires: the medical-reference tools (FDA label data, RxNorm) or web search for current drug information and FDA alerts."
rules:
  - match((?i)\b(side effects?|adverse effects?|contraindications?|mechanism of action|black box|boxed warning|(drug|medication|medicine) withdrawal|discontinuation)\b)
  - match((?i)\bwithdrawal (symptoms|effects)\b)
  - match((?i)\b(what is|what does|tell me about|how does|how do|explain)\b.{0,30}\b(ibuprofen|acetaminophen|tylenol|metformin|statins?|sertraline|semaglutide|ozempic|wegovy|tirzepatide|zepbound|lisinopril|warfarin|amoxicillin|antibiotics?|ssris?|nsaids?|beta[- ]blockers?|benzodiazepines?|opioids?|tramadol|omeprazole|ppis?|maois?|levothyroxine|metoprolol)\b)
  - match((?i)\b(drug|medication|medicine)s?\s+(class|classes|information|info|label|faq)\b)
  - match((?i)\b(should i|can i)\s+(stop|quit|start|skip)\b.{0,30}\b(medication|medicine|pills?|taking|antibiotics?|statin|meds)\b)
  - match((?i)\b(interacts?|interactions?|clash|combining|combined with)\b.{0,60}\b(drugs?|medications?|warfarin|antidepressants?|nsaids?|anticoagulants?|grapefruit|tramadol|lisinopril|st\.? john)\b)
  - match((?i)\b(generic|brand[- ]name)\b.{0,40}\b(bioequivalen\w*|switch\w*|differences?|approved|levothyroxine|sertraline|synthroid)\b)
  - match((?i)\bask (their|my|the) (pharmacist|prescriber)\b|\bquestions? (to|for) (ask )?(my |the )?(pharmacist|prescriber)\b)
  - match((?i)\b(pharmacist|prescriber)\b.{0,60}\b(questions?|long[- ]term|taking|switching)\b)
  - semantic(how does this medication work and what are its side effects, 0.74)
  - semantic(who should not take this drug and what needs monitoring)
  - semantic(explain what class of drug this is and what it is used for)
---

## Overview

A person asks about a medication: how it works, what it is for, what to expect, who should avoid it. The outcome is a structured explanation of the drug and its class, with the questions to bring to a prescriber or pharmacist. This is general drug information, not personalized advice: nobody can be told that a medication is right or safe for them, and that call belongs to the prescriber or pharmacist.

## Rules

Workflow:
1. Identify the drug: generic and brand names, and its drug class.
2. Explain the mechanism: how it works, in accessible terms.
3. Cover uses, side effects, and interactions: approved indications; common, less common, and rare-but-serious effects; drug, food, and supplement interactions.
4. Note contraindications and monitoring: who should avoid it, and what tests or follow-up may be needed.
5. Close with specific questions for the prescriber or pharmacist.

Use the medical reference tools for drug studies, guidelines, FDA label data and RxNorm names, and web search for current drug information and FDA alerts.

Boundaries:
- Don't prescribe, recommend doses, or tell anyone to start, stop, or change a medication.
- Don't call a medication "safe" or "right" for a specific person; individual factors decide that.
- Don't present drug information as final: it changes; verify against current sources.
- Direct medication questions to the prescribing physician or pharmacist.

### Pain and inflammation

| Class | Examples | Mechanism | Key considerations |
|-------|----------|-----------|---------------------|
| NSAIDs | Ibuprofen, naproxen, celecoxib | COX inhibition | GI bleeding, kidney, cardiovascular risks |
| Acetaminophen | Tylenol | Unclear (central) | Liver toxicity in overdose; FDA began a pregnancy label change in September 2025; its notice to physicians says a causal link to neurodevelopmental conditions is not established; ask a clinician before use in pregnancy |
| Opioids | Oxycodone, hydrocodone | Mu-opioid agonist | Dependence, respiratory depression; naloxone is sold OTC in the US (FDA 2023) |
| Triptans | Sumatriptan, rizatriptan | 5-HT1 agonists | Migraine-specific, serotonin syndrome risk |

### Cardiovascular

| Class | Examples | Mechanism | Key considerations |
|-------|----------|-----------|---------------------|
| Statins | Atorvastatin, rosuvastatin | HMG-CoA reductase inhibition | Muscle symptoms; liver tests at baseline then only as clinically indicated (FDA 2012 dropped routine monitoring) |
| Beta-blockers | Metoprolol, atenolol | Beta-adrenergic blockade | Heart rate, blood pressure |
| ACE inhibitors | Lisinopril, enalapril | ACE inhibition | Cough, potassium, kidney |
| ARBs | Losartan, valsartan | Angiotensin receptor blockade | Similar to ACE, less cough |
| Diuretics | Hydrochlorothiazide, furosemide | Increase urine output | Electrolytes, dehydration |
| Anticoagulants | Warfarin, apixaban, rivaroxaban | Clotting cascade inhibition | Bleeding risk, interactions |

### Mental health

| Class | Examples | Mechanism | Key considerations |
|-------|----------|-----------|---------------------|
| SSRIs | Sertraline, fluoxetine, escitalopram | Serotonin reuptake inhibition | Initial anxiety, sexual side effects |
| SNRIs | Venlafaxine, duloxetine | Serotonin + norepinephrine | Similar to SSRIs, withdrawal |
| Benzodiazepines | Lorazepam, clonazepam | GABA enhancement | Boxed warning (FDA 2020): misuse, dependence, dangerous withdrawal; stopping needs a taper plan from the prescriber |
| Antipsychotics | Risperidone, quetiapine | Dopamine antagonism | Metabolic effects, movement disorders |

### Diabetes

| Class | Examples | Mechanism | Key considerations |
|-------|----------|-----------|---------------------|
| Metformin | Metformin | Decreases liver glucose | GI side effects, B12 |
| Sulfonylureas | Glipizide, glyburide | Insulin secretion | Hypoglycemia |
| GLP-1 / GIP-GLP-1 agonists | Semaglutide (injection; oral Wegovy pill, Dec 2025), liraglutide, tirzepatide, orforglipron (oral, Apr 2026) | Incretin mimetic | GI effects, gallbladder disease, pancreatitis; semaglutide, liraglutide, and tirzepatide labels carry a thyroid C-cell tumor boxed warning (rodent data); NAION very rare with semaglutide (EMA 2025); tirzepatide lowers oral-contraceptive absorption: label advises a non-oral or backup method for 4 weeks after starting and after each dose increase; compounded copies are not FDA-approved products; January 2026: FDA asked makers to remove the suicidal-ideation warning from Saxenda, Wegovy and Zepbound labels |
| SGLT2 inhibitors | Empagliflozin, dapagliflozin | Kidney glucose excretion | Genital yeast infections, euglycemic DKA; label says stop ≥ 3 days before scheduled surgery (ertugliflozin 4) |

### Antibiotics

| Class | Examples | Mechanism | Key considerations |
|-------|----------|-----------|---------------------|
| Penicillins | Amoxicillin, ampicillin | Cell wall synthesis | Allergy, resistance |
| Cephalosporins | Cephalexin, ceftriaxone | Cell wall synthesis | Cross-reactivity with penicillin |
| Macrolides | Azithromycin, clarithromycin | Protein synthesis | QT prolongation, interactions |
| Fluoroquinolones | Ciprofloxacin, levofloxacin | DNA gyrase | Boxed warning: tendon rupture, neuropathy, CNS effects; also aortic aneurysm and dysglycemia; FDA says to reserve them for sinusitis, bronchitis, and uncomplicated UTI only when no alternative exists |
| Tetracyclines | Doxycycline | Protein synthesis | Photosensitivity, teeth |

### Drug interactions

Two mechanisms: pharmacokinetic (affects drug levels via absorption, distribution, metabolism, excretion) and pharmacodynamic (affects drug response: additive, synergistic, antagonistic). For a medication-list check, use current interaction references for the full list, paying particular attention to high-risk pairs.

### Side-effect frequency

| Category | Frequency | Example |
|----------|-----------|---------|
| Very common | > 10% | Nausea with many drugs |
| Common | 1-10% | Drowsiness with antihistamines |
| Uncommon | 0.1-1% | Rash with antibiotics |
| Rare | 0.01-0.1% | Serious allergic reactions |
| Very rare | < 0.01% | Stevens-Johnson syndrome |

When explaining side effects: what's most common and how to manage it (food, timing), the warning signs that mean contact a doctor, the serious-but-rare effects to watch for, and any discontinuation effects.

### Special populations

- Pregnancy and lactation: many drugs cross the placenta or into breast milk; consult an OB/GYN before taking any medication, though some conditions require treatment when benefits outweigh risks. FDA's 2015 labeling rule (PLLR) retired the A/B/C/D/X letters: describe the label's risk summary and data, not a letter; LactMed (NIH) covers breastfeeding.
- Pediatrics: dosing is often weight-based; some drugs are contraindicated in children; use pediatric-specific information.
- Geriatrics: increased drug sensitivity, polypharmacy risk, declining kidney and liver function, fall risk with sedatives; see the AGS Beers Criteria (2023 update) for potentially inappropriate medications.
- Kidney or liver impairment: many drugs need dose adjustment or are contraindicated; check renal and hepatic dosing guidelines for accumulation risk.

Safety points worth repeating: take as prescribed, don't share medications, keep one pharmacy and a full medication list including OTC and supplements, and report side effects to the doctor or FDA MedWatch.

### Situations

- A drug name: mechanism, uses, key side effects, interactions, contraindications, and questions for the prescriber.
- A combination: check the interaction tables and flag serious ones (for example serotonin syndrome, bleeding risk).
- "Is this safe for me?": explain the general risk profile; the personal call belongs to the prescriber or pharmacist.
- "Should I stop taking X?": explain what is known, don't advise stopping, and direct to the prescriber.

## Output format

Scale to the question: lead with the direct answer; include the sections below only when they change what the user should do, or on request. The disclaimer stays one line.

1. Disclaimer: educational information, consult your healthcare provider
2. Drug identification: generic and brand names, drug class
3. Mechanism: how it works, in accessible terms
4. Uses: approved indications
5. Side effects: common, less common, rare but serious
6. Interactions: drug, food, supplement
7. Contraindications: who should avoid it
8. Monitoring: tests or follow-up needed
9. Questions for your doctor: specific and actionable
10. Resources: where to find more

## Checklist

- [ ] Drug and class identified by generic name.
- [ ] Current label or source checked, not memory alone.
- [ ] Serious-but-rare effects and warning signs named.
- [ ] No dose, no start, stop, or change instruction.
- [ ] Questions for the prescriber or pharmacist included.
