# Cordero et al. 2026: Developing Effective and Value-Aligned AI Tools for Journalists

## Bibliographic Info
- **Authors:** José Miguel Cordero, Theresa Henn, Frederik Holtel, José Á. Sánchez Gómez, Diego Arenas, Andrea Šipka, Sebastian Vollmer (the first four marked as contributing equally)
- **Year:** 2026 in print (*Journalism Practice* 20(9), 2776-2795); published online 27 February 2025. The local PDF is the issue version, 21 pages: p. 1 is the Taylor & Francis cover sheet, and printed pages 2776-2795 are PDF pages 2-21 (printed page = PDF page + 2774). Page numbers below are PDF page indices.
- **Title:** Developing Effective and Value-Aligned AI Tools for Journalists: 12 Critical Questions to Reflect upon
- **Venue:** *Journalism Practice* (Taylor & Francis), peer-reviewed; open access, CC BY 4.0
- **DOI:** [10.1080/17512786.2025.2465894](https://doi.org/10.1080/17512786.2025.2465894)
- **Checked:** 2026-12-14. Title page of the local PDF read; Crossref record matches title, the seven authors, journal, volume 20, issue 9, pages 2776-2795 and online date.
- **Read:** whole text, by Claude (Anthropic), 2026-12-14. Figures 1-6 are images and were not read beyond their captions.

## Summary
A literature-based framing of two challenges for AI tools in journalism, effectiveness (generalizability, costs, user-friendliness, accuracy) and value alignment (journalistic values, independence, transparency, data privacy), reflected through a practice-based case: an open-source, image-based CNN prototype built with the Organized Crime and Corruption Reporting Project (OCCRP) for its document platform Aleph. The prototype filters information-rich pages and assigns one of nine document types, with a threshold for unseen classes. The authors derive twelve critical questions (Table 3) and argue that large journalistic non-profits, working with academic researchers, are best placed to build such tools. Generative models are discussed, not tested.

## Key Findings (quotes string-matched against the PDF text layer, 2026-12-14)

Effectiveness:
- p. 5: "We identify four issues related to effectiveness that impede and complicate the successful adoption of AI tools in journalism."
- p. 5: "Research indicates that ... tasks are often tailored to the specific story being reported on (Stray 2019), resulting in the development of story-specific AI tools"
- p. 5: "they inherently lack broader applicability and necessitate the collection and curation of new datasets for each story."
- p. 5: "Second, developing and implementing AI tools often involves high costs."
- p. 5: "other inputs for training sophisticated AI tools, such as computational resources and data, are expensive (Simon 2022, 1838)."
- p. 5: "AI tools specifically designed for journalists often lack user-friendly design because they are frequently developed in-house by newsrooms."
- p. 5: "These new models are highly successful in mitigating issues related to effectiveness"
- p. 5: "However, these LLMs have problems regarding a fourth issue which we call accuracy."
- p. 5: "generative AI models like ChatGPT are prone to hallucinations, i.e., often produce answers that contain outright false or misleading information"
- p. 6: "Hallucination issues are among the top reasons for newsrooms' reluctance to adopt generative AI models."
- p. 6: "vast amounts of resources are still required to adapt these technologies to satisfy the specific needs of journalistic organizations."

Value alignment:
- p. 6: "We identify four issues pertaining to journalistic values, collectively termed value"
- p. 6: "it is crucial to recognize that AI systems are not value-neutral, as they inherently embody their designers' and developers' value ... biases, and perspectives."
- p. 6: "research indicates that these journalistic values can often be compromised in the context of AI models due to biased training data."
- p. 6: "Since the output of generative AI models resembles human-written text, biases in the underlying data can have serious implications, as detecting these biases can be challenging"
- p. 6: "Second and relatedly, tool ownership and independence are crucial issues related to the adoption of AI tools in journalism."
- p. 7: "when tools are not owned by journalistic organizations, changes in the models and tools do not have to be reviewed and approved by journalists, effectively leaving them out of control (Simon 2023)."
- p. 7: "Third, the literature raises the concern that AI tools are often ... that lack transparency"
- p. 7: "This issue is inherent to various machine learning techniques, such as deep learning, and is particularly pronounced for LLMs like ChatGPT"
- p. 7: "Only when source code is accessible and organizations can independently inspect an AI tool's internal architecture is it possible to effectively assess whether it aligns with journalistic values."
- p. 7: "The fourth issue centers around data privacy and confidentiality."
- p. 7: "the data or queries shared with online AI tools are often preserved and exploited by the companies that own them"
- p. 8: "journalistic AI tools must have a clear guideline on which data may be preserved for retraining"
- p. 8: "Thus, no AI tool fully embodies the ideal features of" (effectiveness; the word breaks across a line in the PDF)
- p. 9: "given OCCRP's use of highly sensitive data, integrating AI tools from external providers like Google or OpenAI into their pipeline raises confidentiality and privacy concerns."

The twelve critical questions (Table 3, p. 17; grouping by sub-issue as in the table: 1 generalizability, 2-3 costs, 4 user-friendliness, 5-6 accuracy, 7-8 journalistic values, 9-10 independence, 11 transparency, 12 data privacy):
- p. 17: "1. Is the AI tool applicable to multiple contexts?"
- p. 17: "2. Are there open-source datasets, AI models, or software provided by, for instance, journalistic organizations that can be used to build or enhance the AI tool?"
- p. 17: "3. Can a crowd-sourced approach be applied to enhance the quality and quantity of the data used for training the AI tool?"
- p. 17: "4. Is the AI tool designed in a user-friendly way, making it useful for users with different levels of technical skills?"
- p. 17: "5. Does the AI tool consistently produce reliable and accurate results in line with journalistic standards?"
- p. 17: "6. Are there technical or human safeguards in place for the AI tool that minimize erroneous results, and, to the extent possible, mitigate their impact?"
- p. 17: "7. Does the AI tool reflect journalistic values such as reporting accuracy, relevance, and diversity?"
- p. 17: "8. Were journalists involved and consulted in the development process?"
- p. 17: "9. To what extent do journalists and newsrooms own the AI tool they use (data, code, infrastructure)?"
- p. 17: "10. How are journalists affected by changes to components that they do not own?"
- p. 17: "11. Is the AI tool's source code publicly available and well-documented, making it easy to understand and open to scrutiny?"
- p. 17: "12. Have precautions been taken to prevent or mitigate the risk of the model sharing sensitive information from users with actors external to the journalistic organization?"
- p. 18: "these questions can be used to evaluate the usefulness of existing AI tools and their alignment with journalistic values."

How they evaluated their own classifier:
- p. 9: "For our AI tool prototype, we chose an image-based classification approach."
- p. 10: "a language-based classification approach may only provide reliable classifications for documents in the languages most present in the training data"
- p. 10: "resize the page image to a consistent pixel ... of 227 × 227."
- p. 11: "we define an information-poor page as a page containing long blocks of text or near-empty pages"
- p. 11: "All other pages, like a person's bank details, are considered information-rich"
- p. 11: "nine different document types useful for the journalistic community: bank ... company registries, contracts, court documents, gazettes, invoices, passports, receipts, and shipping receipts."
- p. 11: "contrasting each page's highest score to a threshold value that controls for the quality of our classified document type"
- p. 12: "through several rounds of open coding, we developed a document taxonomy describing the characteristic visual features of each document type."
- p. 12: "we manually selected 100 documents per type from the original data provided by OCCRP."
- p. 12: "we received 900 information-rich pages (100 pages per document type) and 1233 information-poor pages."
- p. 12: "The RVL-CDIP dataset contains scans of 400,000 document pages, divided into 16 document types."
- p. 13: "EfficientNetB4 model architecture, as it performed best among the five architectures we considered."
- p. 13: "The remaining 40% of each dataset is used for testing and validation."
- p. 14: "With the EfficientNetB4 architecture we obtain an overall accuracy of 91.71%."
- p. 14: "However, we observe disparate accuracy results depending on the document class (see Table 2)."
- p. 14: "are classified accurately in only about 41 out of 100 cases." (contracts)
- Table 2 (p. 14), accuracy in % per class: bank statements 83.33, contracts 41.37, company registries 83.33, court documents 83.33, gazettes 86.67, invoices 70.00, other 100.00, passports 86.67, receipts 96.67, shipping receipts 90.00. The caption says "nine document classes"; the table has ten rows, including "Other".
- p. 14: "the overall performance is comparable with previous results in this context (e.g., Afzal et al. 2017), our AI tool generates sound results useful for investigative journalists."

On their own tool, against the two challenges:
- p. 15: "Our prototype is not designed to generate text and, therefore, does not experience hallucinations."
- p. 15: "our integrated classification threshold serves as a ... for our prototype, filtering out data that it cannot classify based on its training set."
- p. 15: "One promising avenue could be a crowdsourced ... approach."
- p. 16: "By keeping journalists in the loop, the responsibility for ... decisions is shared rather than resting solely with developers"
- p. 16: "as our prototype is open-source, it can be set up on a local machine."
- p. 18: "it seems promising to create a document classifier based on large language models able to handle multiple types of inputs"
- p. 18: "note that this would raise several of the concerns related to value alignment outlined in this paper (being non-transparent and dependent on a large tech firm)."
- p. 18: "Our objective in this study was not to create a competitive product"

## Use for work on automated news labelling (reading, not the authors' words)
1. **A named, citable checklist.** Twelve questions on two axes, offered by the authors for evaluating existing tools as well as building new ones (p. 18). A methods paper can answer them one by one as a related-work or discussion device.
2. **The tension it names applies to hosted language models.** The authors say an LLM-based classifier might be accurate and cheap but would raise transparency and dependence concerns (p. 18).
3. **Hallucination is framed as the generative failure mode.** Their classifier escapes it by being discriminative; a language model that emits labels against a codebook is closer to their case than to free text generation, but still uses generative models. That distinction is this reading's, not the paper's.
4. **Question 6 (technical or human safeguards) and question 8 (journalists consulted)** are the closest to a written codebook with human audit; the paper's own safeguard is a confidence threshold for unseen classes.
5. **The evaluation is a weak template.** Labels come from the authors' own open-coded taxonomy; who labelled is not stated beyond "we"; no inter-rater agreement, no precision, recall or F1, and no breakdown of the 40% "testing and validation" split. Only accuracy is reported, overall 91.71% and per class (contracts 41.37%). The paper's evaluation supports a contrast, not a model to copy.

## Limits for use
A single prototype and a single partner organisation; image-based document typing, not text labelling of news. The critical questions come from the literature and the authors' experience, not from an empirical test. Accuracy is the only metric; the test set's size and composition are not given; labels are not checked for agreement. Data are restricted (available on request with OCCRP's permission).
