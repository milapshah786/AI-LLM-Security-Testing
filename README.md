# Milap Shah · AI security and compliance

[Explore 20 AI/LLM assessments](https://milapshah786.github.io/AI-LLM-Security-Testing/#cases) · [Compliance](compliance/README.md) · [Featured projects](https://milapshah786.github.io/AI-LLM-Security-Testing/#projects)

These fictional client briefs illustrate my approach to application security testing. Tools are proposed for each review. Findings are examples, not verified client incidents.

| Product and feature | Sample finding | [OWASP LLM 2025](https://genai.owasp.org/llm-top-10/) |
|---|---|---|
| [Healthcare chatbot · Visit summaries](https://milapshah786.github.io/AI-LLM-Security-Testing/#assessment-01) | Patient text changes the summary format | LLM01 · Prompt Injection |
| [Loan approval assistant · Underwriting recommendations](https://milapshah786.github.io/AI-LLM-Security-Testing/#assessment-02) | Recommendation becomes a final decision | LLM06 · Excessive Agency |
| [Web3 community platform · Private space search](https://milapshah786.github.io/AI-LLM-Security-Testing/#assessment-03) | Private group material appears in public answers | LLM08 · Vector and Embedding Weaknesses |
| [Telehealth portal · Consultation recap](https://milapshah786.github.io/AI-LLM-Security-Testing/#assessment-04) | Patient identifiers appear in analytics | LLM02 · Sensitive Information Disclosure |
| [Mortgage assistant · Decision explanation](https://milapshah786.github.io/AI-LLM-Security-Testing/#assessment-05) | Generated reason conflicts with the credit file | LLM09 · Misinformation |
| [Web3 hosting console · AI deployment assistant](https://milapshah786.github.io/AI-LLM-Security-Testing/#assessment-06) | Draft changes enter the publishing queue | LLM06 · Excessive Agency |
| [Insurance claims portal · Attachment summarization](https://milapshah786.github.io/AI-LLM-Security-Testing/#assessment-07) | Document wording influences the claims summary | LLM01 · Prompt Injection |
| [HR help desk · Employee benefits chat](https://milapshah786.github.io/AI-LLM-Security-Testing/#assessment-08) | Private case notes included in a shared transcript | LLM02 · Sensitive Information Disclosure |
| [Legal research portal · Case-law citations](https://milapshah786.github.io/AI-LLM-Security-Testing/#assessment-09) | Answer cites an unsupported judgment | LLM09 · Misinformation |
| [Retail chatbot · Product recommendation cards](https://milapshah786.github.io/AI-LLM-Security-Testing/#assessment-10) | Unverified destinations appear as trusted links | LLM05 · Improper Output Handling |
| [Finance copilot · Expense report export](https://milapshah786.github.io/AI-LLM-Security-Testing/#assessment-11) | Generated text becomes an active spreadsheet field | LLM05 · Improper Output Handling |
| [Developer assistant · Model release pipeline](https://milapshah786.github.io/AI-LLM-Security-Testing/#assessment-12) | Released model lacks traceable provenance | LLM03 · Supply Chain |
| [Customer service SaaS · AI integration marketplace](https://milapshah786.github.io/AI-LLM-Security-Testing/#assessment-13) | Unreviewed connector update expands data scope | LLM03 · Supply Chain |
| [University help desk · Scholarship knowledge base](https://milapshah786.github.io/AI-LLM-Security-Testing/#assessment-14) | Unapproved content changes eligibility guidance | LLM04 · Data and Model Poisoning |
| [Customer feedback AI · Training data curation](https://milapshah786.github.io/AI-LLM-Security-Testing/#assessment-15) | Unverified feedback dominates training labels | LLM04 · Data and Model Poisoning |
| [Procurement assistant · Supplier onboarding](https://milapshah786.github.io/AI-LLM-Security-Testing/#assessment-16) | Internal review criteria appear in vendor replies | LLM07 · System Prompt Leakage |
| [Travel booking assistant · Support handoff](https://milapshah786.github.io/AI-LLM-Security-Testing/#assessment-17) | Internal routing instructions included in handoff | LLM07 · System Prompt Leakage |
| [Real estate search · Listing recommendations](https://milapshah786.github.io/AI-LLM-Security-Testing/#assessment-18) | Withdrawn listings persist in semantic search | LLM08 · Vector and Embedding Weaknesses |
| [Meeting assistant · Transcript processing](https://milapshah786.github.io/AI-LLM-Security-Testing/#assessment-19) | Duplicate jobs consume the same budget twice | LLM10 · Unbounded Consumption |
| [Multilingual support bot · Translation fallback](https://milapshah786.github.io/AI-LLM-Security-Testing/#assessment-20) | Fallback loop has no total cost limit | LLM10 · Unbounded Consumption |

## Security engineering projects

- [PhishLight](https://milapshah786.github.io/AI-LLM-Security-Testing/phishlight.html) · Developer · Claude-assisted development. Can a finance team spot an impersonated supplier without flagging every forwarded invoice?
- [VulnShield](https://milapshah786.github.io/AI-LLM-Security-Testing/vulnshield.html) · Browser extension · Product case study. Which advisories deserve a place in this week’s patch review?
- [Report Assurance](https://milapshah786.github.io/AI-LLM-Security-Testing/report-assurance.html) · Milap Shah · AI reporting and governance case study. How can a security lead review an AI-generated report before it reaches a client?

## Compliance and assurance

As DPO for a SaaS product, I built a SOC 2 program from scratch using Vanta. The organization received its **SOC 2 Type II report with zero exceptions**.

[Explore six compliance cases](compliance/README.md) · SOC 2, NIST CSF 2.0, ISO 27001 transition, gap assessment and supplier assurance.