# AI IT Helpdesk Evaluation Results

## 1. Ticket Classification Evaluation

The ticket classification model was evaluated using a held-out
30% test set containing 30 tickets across five categories:

- Account/Access
- Hardware
- Network
- Security
- Software

### Results

- Accuracy: 73.33%
- Weighted Precision: 80.50%
- Weighted Recall: 73.33%
- Weighted F1-score: 73.16%

The Software category achieved 100% recall, while Account/Access
and Network achieved 100% precision.

Most classification errors occurred between related support
categories such as Account/Access, Security, Hardware, and Software.

---

## 2. RAG Retrieval Evaluation

The RAG retrieval system was evaluated using five representative
IT support queries:

1. Wi-Fi connectivity
2. Password reset
3. VPN connectivity
4. Printer troubleshooting
5. Security incident

Each query was mapped to one expected knowledge-base document.

### Results

- Precision@1: 1.00
- Recall@1: 1.00
- Precision@2: 0.50
- Recall@2: 1.00

At K=1, the correct knowledge-base document was retrieved for all
five queries.

At K=2, the correct document was still retrieved for every query,
resulting in perfect recall. Precision decreased because the second
retrieved document was not considered relevant in the evaluation set.

---

## 3. LLM Response Evaluation

The LLM recommendation component was evaluated using five
representative IT support scenarios:

1. Wi-Fi connectivity issue
2. Password reset request
3. VPN connection problem
4. Printer offline issue
5. Suspicious email security incident

Each recommendation was manually evaluated on a 1-to-5 scale using
four criteria:

- Correctness
- Relevance
- Groundedness
- Usefulness

### Rating Scale

- 1 = Very poor
- 2 = Poor
- 3 = Acceptable
- 4 = Good
- 5 = Excellent

### Results

- Average Correctness: 4.60 / 5
- Average Relevance: 5.00 / 5
- Average Groundedness: 4.40 / 5
- Average Usefulness: 4.60 / 5

Most generated recommendations were strongly aligned with the
retrieved knowledge-base documents and directly addressed the
support ticket.

The security incident example received a lower groundedness score
because the generated recommendation included an instruction to
delete the suspicious email, while the knowledge-base guidance
recommended preserving the email for review.

This demonstrates an important limitation of LLM-generated
recommendations and supports the use of a human-in-the-loop review
process before recommendations are accepted.

---

## 4. System Performance Evaluation

System response time was measured during the same five LLM test cases.

### Results

- Average RAG Retrieval Latency: 0.05 seconds
- Average LLM Generation Latency: 1.76 seconds
- Average Total Recommendation Latency: 1.82 seconds

The RAG retrieval component added very little latency to the overall
recommendation process.

Most of the response time came from local LLM generation using Ollama.

An average total response time of approximately 1.82 seconds was
acceptable for the current prototype and provided a responsive
experience for IT helpdesk recommendations.

---

## 5. Overall Interpretation

The evaluation results show that the AI IT Helpdesk system successfully
combines machine learning classification, retrieval-augmented
generation, and local LLM-based troubleshooting recommendations.

The classification model achieved 73.33% accuracy on the held-out
test set. This is a reasonable baseline result given the relatively
small dataset of 100 support tickets.

The RAG retrieval system performed strongly. At K=1, it retrieved the
correct knowledge-base document for every evaluation query, resulting
in Precision@1 and Recall@1 scores of 1.00.

The decrease in Precision@2 shows that retrieving additional documents
can introduce less relevant context. For the current small knowledge
base, retrieving a small number of highly relevant documents is therefore
more appropriate.

The LLM generated highly relevant and useful troubleshooting
recommendations, with an average relevance score of 5.00 out of 5
and an average groundedness score of 4.40 out of 5.

The security evaluation also demonstrated that an LLM can occasionally
generate guidance that is not fully supported by the retrieved
knowledge base. This reinforces the importance of the system's
Approve, Edit, and Reject workflow, which allows IT staff to review
AI-generated recommendations before they are accepted.

Overall, the evaluation indicates that the prototype provides a
functional end-to-end AI helpdesk workflow while also demonstrating
the practical limitations of machine learning and generative AI
systems.