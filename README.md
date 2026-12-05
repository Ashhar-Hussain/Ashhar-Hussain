<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img alt="Ashhar Hussain — Machine Learning Engineer and Researcher" src="assets/banner-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://orcid.org/0009-0009-1568-9852"><img alt="ORCID" src="https://img.shields.io/badge/ORCID-0009--0009--1568--9852-A6CE39?style=flat-square&logo=orcid&logoColor=white"/></a>
  <a href="mailto:asharhussain.csit@uokajk.edu.pk"><img alt="Email" src="https://img.shields.io/badge/Email-asharhussain.csit%40uokajk.edu.pk-1D3B6E?style=flat-square&logo=gmail&logoColor=white"/></a>
  <img alt="Location" src="https://img.shields.io/badge/Based%20in-Pakistan-01411C?style=flat-square"/>
  <img alt="Open to" src="https://img.shields.io/badge/Open%20to-ML%20%2F%20AI%20roles%20%C2%B7%20funded%20research-C8952E?style=flat-square"/>
</p>

I build machine-learning models and then try hard to break them. My research is about what happens after the benchmark: models that score 99% and then miss more than a third of real fires under distribution shift, INT8 compression that is lossless in-domain and lossy in the field, and evaluation protocols that can tell the difference. Lately I have been working on generative models: diffusion and flow matching from scratch, LoRA and DreamBooth on Stable Diffusion, and what fast inference really costs. I am also measuring how LLMs handle Urdu: cultural bias, whether they understand what Urdu speakers mean rather than only what they say, and whether a compressed model that looks lossless in English stays lossless in Urdu.

Researcher at the Department of Computer Science & IT, University of Kotli (AJ&K). The portfolio projects below ship as executed notebooks you can rerun on a free Colab runtime, the paper repositories hold the code behind J1 and J2, and the live demos open in any browser.

### Project gallery

<table>
<tr><td width="50%"><a href="https://github.com/Ashhar-Hussain/urdu-quant-fidelity"><img src="assets/projects/urdu-quant-fidelity.jpg" alt="Is 8-bit lossless in Urdu? Quantization in English, Urdu script and Roman Urdu"></a></td><td width="50%"><a href="https://github.com/Ashhar-Hussain/intent-routing-llm"><img src="assets/projects/intent-routing-llm.jpg" alt="Small models or LLMs for a bank chatbot? Intent routing with a confidence cascade"></a></td></tr>
<tr><td width="50%"><a href="https://github.com/Ashhar-Hussain/ami-edge-shift"><img src="assets/projects/ami-edge-shift.jpg" alt="Insect camera traps: does 8-bit compression hurt new regions most?"></a></td><td width="50%"><a href="https://github.com/Ashhar-Hussain/urdu-pragmatics-pilot"><img src="assets/projects/urdu-pragmatics.jpg" alt="Urdu pragmatics pilot: do LLMs understand what Urdu speakers mean?"></a></td></tr>
<tr><td width="50%"><a href="https://github.com/Ashhar-Hussain/urdu-cultural-bias-small-llms"><img src="assets/projects/urdu-cultural-bias.jpg" alt="Cultural bias of small open LLMs in Urdu"></a></td><td width="50%"><a href="https://github.com/Ashhar-Hussain/Evaluation-Code"><img src="assets/projects/wildfire-under-shift.jpg" alt="Explainable and TinyML wildfire detection under distribution shift"></a></td></tr>
<tr><td width="50%"><a href="https://github.com/Ashhar-Hussain/genai-diffusion-lab"><img src="assets/projects/dreambooth-lora-fast-inference.jpg" alt="DreamBooth-LoRA on Stable Diffusion 1.5 and fast inference"></a></td><td width="50%"><a href="https://github.com/Ashhar-Hussain/genai-diffusion-lab"><img src="assets/projects/flow-matching-vs-ddpm.jpg" alt="Flow matching vs DDPM, built from scratch"></a></td></tr>
<tr><td width="50%"><a href="https://github.com/Ashhar-Hussain/rag-retrieval-ablation"><img src="assets/projects/rag-retrieval-ablation.jpg" alt="RAG retrieval ablation with a local LLM"></a></td><td width="50%"><a href="https://github.com/Ashhar-Hussain/gharchive-spark-lakehouse"><img src="assets/projects/gharchive-spark-lakehouse.jpg" alt="GH Archive Spark lakehouse with a data contract"></a></td></tr>
<tr><td width="50%"><a href="https://github.com/Ashhar-Hussain/retail-analytics-sql"><img src="assets/projects/online-retail-bi.jpg" alt="Online Retail II: SQL analytics, Power BI and Tableau"></a></td><td width="50%"><a href="https://github.com/Ashhar-Hussain/bank-marketing-decision-ml"><img src="assets/projects/bank-marketing-decisions.jpg" alt="Bank marketing: leakage-free validation and profit-based calls"></a></td></tr>
<tr><td width="50%"><a href="https://invoice-receipt-extractor.netlify.app"><img src="assets/projects/invoice-extractor.jpg" alt="Invoice and receipt extractor: PDFs and photos to Excel"></a></td><td width="50%"><a href="https://lead-autopilot.netlify.app"><img src="assets/projects/lead-autopilot.jpg" alt="Lead Autopilot: sorts customer messages and drafts priced replies"></a></td></tr>
<tr><td width="50%"><a href="https://support-agent-tools.netlify.app"><img src="assets/projects/ai-support-agent.jpg" alt="AI support agent with tools and guardrails"></a></td><td width="50%"><a href="https://greenleaf-clinic-assistant.netlify.app"><img src="assets/projects/greenleaf-clinic-assistant.jpg" alt="Greenleaf Clinic Assistant: answers patient questions from clinic documents"></a></td></tr>
</table>

### Featured work

| Project | What | Key result | Stack |
|---|---|---|---|
| [**urdu-quant-fidelity**](https://github.com/Ashhar-Hussain/urdu-quant-fidelity) | 8-bit and 4-bit Qwen2.5 compared with their 16-bit originals on the same 900 Belebele questions in English, Urdu script and Roman Urdu | At 8 bits accuracy moves at most 2.3 points, yet 3.6–5.3× more answers change in Urdu than in English; at 4 bits Urdu script loses about twice the accuracy English does | transformers · bitsandbytes · Qwen2.5 · L4 |
| [**intent-routing-llm**](https://github.com/Ashhar-Hussain/intent-routing-llm) | Seven ways to route bank-chatbot messages across 77 intents: fine-tuned encoders, QLoRA-tuned LLMs, prompting with retrieval and a confidence cascade | Fine-tuned ModernBERT, QLoRA-tuned Qwen2.5 and retrieval-prompted Qwen2.5-7B reach 93.3–93.7%; with typos the encoders lose 5 points and the LLMs under 2; the cascade reaches 93.1% while 75% of messages stay on a model 250× cheaper | PyTorch · PEFT (QLoRA) · ModernBERT · Qwen2.5 · MLflow |
| [**ami-edge-shift**](https://github.com/Ashhar-Hussain/ami-edge-shift) | FP32 vs INT8 MobileNetV2 on AMI-Traps insect crops, trained in North-Eastern America and tested in Western Europe and Central America | INT8 changes 0.5% of predictions at home but 1.6–3.1% in new regions; one of three seeds collapsed (81.6% → 37.1% in Central America); 3.5× smaller and about 6× faster | PyTorch · INT8 PTQ · Colab L4 |
| [**urdu-pragmatics-pilot**](https://github.com/Ashhar-Hussain/urdu-pragmatics-pilot) | 150 new Urdu items across five pragmatic phenomena (deixis, speech acts, implicature, social pragmatics, coherence), checked by native speakers, and three open LLMs scored in two option orders | 85–88% of the models' errors are literal readings (33% by chance); implicature is hardest at 30–63% | transformers · Qwen3 / Qwen2.5 / Phi-4-mini · L4 bf16 |
| [**urdu-cultural-bias-small-llms**](https://github.com/Ashhar-Hussain/urdu-cultural-bias-small-llms) | Camellia's Urdu cultural-bias test re-run on six small open Qwen models, scoring the same entities in Urdu and in English | A Pakistani setting lowers the preference for Western entities by 23–31 points in English but by at most 2.7 in Urdu: the models react to the cultural cue almost only in English | transformers · Qwen2.5 / Qwen3 / Qwen3.5 · CPU bf16 |
| [**genai-diffusion-lab**](https://github.com/Ashhar-Hussain/genai-diffusion-lab) | Flow matching vs DDPM from scratch, LoRA vs full fine-tuning, DreamBooth-LoRA on SD 1.5, and what fast inference costs | DreamBooth-LoRA: rank 4 at 250 steps balances subject vs prompt fidelity in a 1.5 MB adapter; on a T4, DPM-Solver++ 15 is 9.2× faster than fp32 with no CLIP-T loss, LCM-LoRA 32.6× at a measurable cost | PyTorch · diffusers · peft · Colab T4 |
| [**rag-retrieval-ablation**](https://github.com/Ashhar-Hussain/rag-retrieval-ablation) | Retrieval scored separately from generation: BM25, dense, hybrid, re-ranking, local LLM | Re-ranking lifts Recall@1 from 0.77 to 0.89 on 1,000 questions, yet a 0.5 B local LLM gains only +0.03 F1 (not significant); misses become wrong answers, never refusals | sentence-transformers · Qwen2.5 · SQuAD |
| [**docs-qa-rag-api**](https://github.com/Ashhar-Hussain/docs-qa-rag-api) | RAG question-answering service: upload PDFs or Markdown, ask a question, get a short answer with numbered sources; any OpenAI-compatible LLM, or none | Hybrid retrieval (BGE + BM25) puts the answer passage in the top 5 for 25 of 26 test questions; one-command Docker setup, 10 offline tests, CI | FastAPI · LangChain · Qdrant · Docker |
| [**Evaluation-Code**](https://github.com/Ashhar-Hussain/Evaluation-Code) | Code for paper J1: explainable wildfire detection under distribution shift | 6 models at 97.9–99.0% in-domain all lose ~24 points on an independent dataset | TensorFlow · Grad-CAM · SHAP |
| [**TinyMWAMNet**](https://github.com/Ashhar-Hussain/TinyMWAMNet) | Code for paper J2: INT8 quantization of microcontroller-sized detectors under shift | PTQ costs ≤1 point in-domain but up to 5.8 points under shift, mostly missed fires | LiteRT · TFLM · QAT |
| [**gharchive-spark-lakehouse**](https://github.com/Ashhar-Hussain/gharchive-spark-lakehouse) | Bronze/silver/gold PySpark pipeline with data contracts and an Airflow DAG | 1.87 M events; the contract caught a real 2026 upstream change (-97.9% volume, push events gone) and held back affected tables; Parquet 25× faster than JSON | PySpark · Parquet · DuckDB · Polars |
| [**bank-marketing-decision-ml**](https://github.com/Ashhar-Hussain/bank-marketing-decision-ml) | Leakage, regime change and profit-based decisions on UCI Bank Marketing | Leak + random split inflate ROC-AUC from 0.68 to 0.95; the model chosen on rolling windows beats LightGBM on the final period (+0.063 AUC, 95% CI 0.049–0.077) | scikit-learn · LightGBM · Optuna |
| [**retail-analytics-sql**](https://github.com/Ashhar-Hussain/retail-analytics-sql) | SQL-first analytics on a million online-retail transactions | 1.07 M lines → £19.6 M clean revenue; top 20% of customers = 77% of revenue; 7-sheet Excel pack, plus a Power BI report and a [Tableau dashboard](https://public.tableau.com/app/profile/ashhar.hussain/viz/OnlineRetailSalesDashboard_17956445189300/Overview) with matching totals | DuckDB SQL · pandas · Excel · Power BI · Tableau |

### Live demos

Built for fictional businesses to show what a client gets. Each one opens in any browser with no sign-up.

| Demo | What it does | Built with |
|---|---|---|
| [**AI Support Agent with Tools**](https://support-agent-tools.netlify.app) | A support agent that looks up orders, checks stock, starts returns, books appointments, opens tickets and hands off to a person. Guardrails live in code: order details only with the matching email, and nothing changes until the customer says yes. 38 of 38 scripted conversations pass; [source and tests](https://github.com/Ashhar-Hussain/ai-support-agent) | JavaScript · 8 tools with JSON schemas · free planner or any OpenAI-compatible LLM |
| [**Invoice & Receipt Extractor**](https://invoice-receipt-extractor.netlify.app) | Turns invoice and receipt PDFs or phone photos into Excel rows: vendor, invoice number, dates, line items, tax and totals. Every document gets a math check, which also repairs OCR misreads and shows each fix. 366 of 366 fields right on 42 test documents; [source and tests](https://github.com/Ashhar-Hussain/invoice-extractor) | JavaScript · pdf.js · Tesseract OCR · dependency-free Excel writer |
| [**Greenleaf Clinic Assistant**](https://greenleaf-clinic-assistant.netlify.app) | Answers patient questions only from the clinic's 29 documents, shows the source under every answer and declines when no document covers the question. Correct on all 40 test questions; runs free in the browser with no API key | JavaScript · BM25 · MiniLM (transformers.js) · reciprocal rank fusion |
| [**Lead Autopilot**](https://lead-autopilot.netlify.app) | Sorts customer messages into seven types, pulls out details such as dates and budget, scores urgency and drafts a priced reply for a person to approve; the same steps as a free JSON API. Covered by 41 automated tests | JavaScript · Netlify Functions |
| [**Online Retail Sales Dashboard**](https://online-retail-sales-dashboard.netlify.app) | Revenue, orders and customers over time, cohort retention, RFM segments, top markets and product pairs from 1,003,340 cleaned order lines | DuckDB SQL · Python · SVG charts in JavaScript |
| [**Online Retail Sales on Tableau Public**](https://public.tableau.com/app/profile/ashhar.hussain/viz/OnlineRetailSalesDashboard_17956445189300/Overview) | Overview, customer and market dashboards; the matching three-page Power BI report has 23 documented DAX measures | Tableau (LOD expressions) · Power BI · DAX · Power Query |
| [**Lemon Pail Cleaning**](https://lemon-pail-cleaning.netlify.app) | Landing page with an instant price calculator, a booking form with input checks, light and dark themes and SEO markup, in one 48 KB file | HTML · CSS · JavaScript · SVG |
| [**Hue Tubes**](https://hue-tubes.netlify.app) | Colour-sort puzzle for the web and Android. A solver checks every level, and hints follow one full solution, so pressing Hint always finishes the level. The Android app is Play-ready, with AdMob done the player-friendly way: Google's consent form first, one free hint per level, then an optional video. 330 tests in CI, which also builds the APK; [source](https://github.com/Ashhar-Hussain/hue-tubes) | JavaScript · Capacitor (Android, API 37) · AdMob · Playwright |

### Papers and manuscripts

- **[J1]** A. Hussain\*, A. Kabir, N. Ali, M. Y. Shabir, M. Rashid, Z. Mehmood. *Benchmark Accuracy Overstates the Performance of Explainable Wildfire Detection Models Under Distribution Shift.* Discover Artificial Intelligence (Springer Nature), revised submission in review. [code](https://github.com/Ashhar-Hussain/Evaluation-Code)
- **[J2]** A. Hussain\*. *Lossless In-Domain, Lossy under Shift: Post-Training Quantization Can Make Tiny Machine Learning Wildfire Detectors Miss Fires.* Engineering Applications of Artificial Intelligence (Elsevier), submitted. [code](https://github.com/Ashhar-Hussain/TinyMWAMNet) · [supplementary](https://github.com/Ashhar-Hussain/supplementary)
- **[M1]** A. Hussain et al. *MTL-LDL-SG: a lightweight multi-task network for tomato leaf disease classification, lesion segmentation and severity estimation.* Ready for submission (Elsevier).

### Research pilots

- [`VFU-StressTest`](https://github.com/Ashhar-Hussain/VFU-StressTest) — reproduction of an AAAI 2026 vertical federated unlearning method under party, trigger and relearning stress (PyTorch, 5 seeds)
- [`visual-security-pilot`](https://github.com/Ashhar-Hussain/visual-security-pilot) — learned U-Net attacks on perceptually encrypted images; SSIM predicts leakage (ρ = 0.91) but attacker training data matters
- [`Config-Drift-CPU-Pilot`](https://github.com/Ashhar-Hussain/Config-Drift-CPU-Pilot) — FP16/INT8/INT4 inference: 8-bit keeps accuracy but changes 4–7× more predictions under shift
- [`inference-timing-pilot`](https://github.com/Ashhar-Hussain/inference-timing-pilot) — neural-network latencies are autocorrelated, so independence-based timing analysis underestimates misses 1.5–2.5×
- [`TS-OOD-Pilot`](https://github.com/Ashhar-Hussain/TS-OOD-Pilot) — time-series OOD gains depend on the shift type; conformal coverage drops from 90% to 57% under amplitude shift
- [`shapelet-early-reliability`](https://github.com/Ashhar-Hussain/shapelet-early-reliability) — the most 'efficient' early classifier was the least reliable: −34.5 points at a new site
- [`fsoc-divergence-rl-demo`](https://github.com/Ashhar-Hussain/fsoc-divergence-rl-demo) — a Q-learning controller fails under unseen heavy rain; a simple envelope guard recovers 28 points

### How I work

- **Pre-specify, then run.** Shift axes, metrics and tests are fixed before the first result.
- **Seeds and statistics.** Multi-seed runs, paired bootstrap, McNemar with Holm correction; differences inside the noise are reported as such.
- **Negative results count.** If the new component does not help, the write-up says so.
- **Resumable by default.** Notebooks checkpoint to Drive and skip finished work after a disconnect.

### Toolbox

<img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white"/> <img alt="PyTorch" src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white"/> <img alt="TensorFlow" src="https://img.shields.io/badge/TensorFlow-FF6F00?style=flat-square&logo=tensorflow&logoColor=white"/> <img alt="Hugging Face" src="https://img.shields.io/badge/Hugging%20Face-FFD21E?style=flat-square&logo=huggingface&logoColor=black"/> <img alt="diffusers" src="https://img.shields.io/badge/diffusers-FF9D00?style=flat-square"/> <img alt="scikit-learn" src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white"/> <img alt="LightGBM" src="https://img.shields.io/badge/LightGBM-2E8B57?style=flat-square"/> <img alt="Apache Spark" src="https://img.shields.io/badge/Apache%20Spark-E25A1C?style=flat-square&logo=apachespark&logoColor=white"/> <img alt="DuckDB" src="https://img.shields.io/badge/DuckDB-FFF000?style=flat-square&logo=duckdb&logoColor=black"/> <img alt="SQL" src="https://img.shields.io/badge/SQL-336791?style=flat-square&logo=postgresql&logoColor=white"/> <img alt="pandas" src="https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white"/> <img alt="Power BI" src="https://img.shields.io/badge/Power%20BI-F2C811?style=flat-square&logo=powerbi&logoColor=black"/> <img alt="Tableau" src="https://img.shields.io/badge/Tableau-E97627?style=flat-square"/> <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black"/> <img alt="Docker" src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white"/> <img alt="Git" src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white"/> <img alt="Google Colab" src="https://img.shields.io/badge/Google%20Colab-F9AB00?style=flat-square&logo=googlecolab&logoColor=black"/> <img alt="TensorFlow Lite" src="https://img.shields.io/badge/TensorFlow%20Lite-FF6F00?style=flat-square&logo=tensorflow&logoColor=white"/> <img alt="LaTeX" src="https://img.shields.io/badge/LaTeX-008080?style=flat-square&logo=latex&logoColor=white"/>

### Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Ashhar-Hussain/Ashhar-Hussain/output/github-snake-dark.svg">
  <img alt="Contribution graph as a snake" src="https://raw.githubusercontent.com/Ashhar-Hussain/Ashhar-Hussain/output/github-snake.svg">
</picture>
