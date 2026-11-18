import ollama


MODEL_NAME = "llama3.2"


def generate_solution(
    title,
    description,
    category,
    priority,
    documents
):
    if not documents:
        return {
            "recommendation": (
                "No relevant knowledge-base information was found. "
                "Additional investigation is required."
            ),
            "sources": [],
        }

    context_parts = []

    for document in documents:
        source = document.get("source", "Unknown source")
        text = document.get("text", "")

        context_parts.append(
            f"""
Knowledge Base File: {source}

{text}
"""
        )

    context = "\n".join(context_parts)

    prompt = f"""
You are an IT helpdesk support assistant.

Generate a concise troubleshooting recommendation for the support ticket.

STRICT RULES:
- Use only information explicitly provided in the Knowledge Base Context.
- Do not invent company policies, credentials, tools, identity verification methods,
  employee IDs, password managers, password generators, system details,
  escalation teams, or procedures that are not stated in the context.
- Do not refer to SOURCE 1, SOURCE 2, source numbers, or numbered citations.
- Do not include a Sources section in the recommendation.
- The application displays the source filenames separately.
- Do not use Markdown formatting such as **bold**, # headings, or bullet symbols.
- Use a simple numbered list.
- Only recommend escalation if escalation is explicitly supported by the context.
- If the context does not provide enough information, state:
  "Additional investigation is required."
- Do not ask follow-up questions.
- Do not say "Please let me know."
- Keep the recommendation professional, concise, and practical.

Ticket Title:
{title}

Ticket Description:
{description}

Predicted Category:
{category}

Predicted Priority:
{priority}

Knowledge Base Context:
{context}

Return only the numbered troubleshooting recommendation.
"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    recommendation = response["message"]["content"]

    sources = list(
        dict.fromkeys(
            document["source"]
            for document in documents
            if document.get("source")
        )
    )

    return {
        "recommendation": recommendation,
        "sources": sources,
    }