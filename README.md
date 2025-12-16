# TOON-LLM Pipeline

TOON (Token-Oriented Object Notation) is a lightweight, token-efficient format for working with LLMs.  
Encode JSON into TOON, send it to an LLM, receive TOON back, and decode it — all while reducing token usage and keeping your data structured.

---

## Features

- Encode JSON data to TOON format
- Send and receive TOON with LLMs
- Decode TOON back to JSON
- Reduce LLM token usage by 30–60%
- Easy to integrate into LLM pipelines

---

## How It Works

![TOON Workflow](./toon_workflow.png)

1. **Flatten JSON** (if nested)  
2. **Encode to TOON**  
3. **Send TOON to LLM**  
4. **Receive TOON output**  
5. **Decode TOON back to JSON**  