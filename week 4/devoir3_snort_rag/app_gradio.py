from __future__ import annotations

import pandas as pd
import gradio as gr

from src.rag_snort import SnortRAGEngine

# =========================
# LOAD DATA + ENGINE
# =========================

kb = pd.read_csv("data/snort_knowledge_base.csv")
engine = SnortRAGEngine(kb)

ARCHITECTURES = [
    "baseline",
    "rag_classic",
    "rag_rerank",
    "rag_hybrid",
    "multi_hop",
    "graph_rag",
    "agentic_rag"
]


# =========================
# MAIN FUNCTION
# =========================

def answer(query: str, architecture: str, k: int):

    pred = engine.run_architecture(
        architecture,
        query,
        k=int(k)
    )

    retrieved = "\n".join([
        f"• {doc_id}  |  similarity score = {round(score, 4)}"
        for doc_id, score in zip(
            pred.get("retrieved_ids", []),
            pred.get("retrieved_scores", [])
        )
    ])

    confidence = "N/A"

    if pred.get("retrieved_scores"):
        confidence = f"{round(pred['retrieved_scores'][0] * 100, 2)} %"

    return (
        pred["generated_rule"],
        pred["explanation"],
        retrieved,
        pred.get("prompt", ""),
        confidence
    )


# =========================
# UI
# =========================

theme = gr.themes.Soft(
    primary_hue="orange",
    secondary_hue="slate",
    neutral_hue="slate"
)

with gr.Blocks(
    theme=theme,
    title="SNORT RAG - Devoir 3"
) as demo:

    # =========================
    # HEADER
    # =========================

    gr.Markdown("""
    # SNORT Rule Generation with RAG

    ### Retrieval-Augmented Generation for Cybersecurity Rule Detection

    This project compares multiple RAG architectures for generating grounded Snort IDS rules from a cybersecurity knowledge base.

    **Implemented Architectures**
    - Baseline (No RAG)
    - Classic RAG
    - RAG with Re-ranking
    - Hybrid RAG
    - Multi-hop RAG
    - Graph RAG
    - Agentic RAG
    """)

    # =========================
    # INPUT SECTION
    # =========================

    with gr.Group():

        query = gr.Textbox(
            label="Attack Description",
            lines=4,
            placeholder="Describe the attack scenario...",
            value="Detect a TCP SYN port scan targeting a web server on port 80"
        )

        with gr.Row():

            architecture = gr.Dropdown(
                choices=ARCHITECTURES,
                value="rag_hybrid",
                label="RAG Architecture"
            )

            k = gr.Slider(
                minimum=1,
                maximum=10,
                value=5,
                step=1,
                label="Top-K Retrieved Documents"
            )

        with gr.Row():

            generate_btn = gr.Button(
                "Generate Snort Rule",
                variant="primary"
            )

            clear_btn = gr.Button(
                "Clear"
            )

    # =========================
    # EXAMPLES
    # =========================

    gr.Examples(
        examples=[
            ["Detect SQL injection over HTTP"],
            ["Detect SSH brute force attack"],
            ["Detect DNS amplification attack"],
            ["Detect SYN flood attack on port 443"],
            ["Detect FTP anonymous login attempts"],
            ["Detect TCP SYN port scan targeting a web server on port 80"]
        ],
        inputs=query,
        label="Example Queries"
    )

    # =========================
    # OUTPUTS
    # =========================

    with gr.Tabs():

        # =========================
        # GENERATED RULE
        # =========================

        with gr.Tab("Generated Rule"):

            confidence = gr.Textbox(
                label="Retrieval Confidence",
                interactive=False
            )

            rule = gr.Code(
                label="Generated Snort Rule"
            )

            explanation = gr.Textbox(
                label="Explanation",
                lines=8
            )

        # =========================
        # RETRIEVAL
        # =========================

        with gr.Tab("Retrieved Documents"):

            retrieved = gr.Textbox(
                label="Retrieved Documents",
                lines=12
            )

        # =========================
        # PROMPT
        # =========================

        with gr.Tab("Constructed Prompt"):

            prompt = gr.Textbox(
                label="Prompt Sent To Generation Pipeline",
                lines=20
            )

        # =========================
        # VISUALIZATION
        # =========================

        with gr.Tab("Embedding Visualization"):

            gr.Markdown("""
            ### t-SNE Visualization of Document Embeddings

            This visualization projects high-dimensional document embeddings into 2D space.
            """)

            gr.Image(
                value="outputs/tsne_embeddings.png",
                label="t-SNE Embedding Visualization"
            )

    # =========================
    # BUTTON ACTIONS
    # =========================

    generate_btn.click(
        fn=answer,
        inputs=[query, architecture, k],
        outputs=[
            rule,
            explanation,
            retrieved,
            prompt,
            confidence
        ]
    )

    clear_btn.click(
        lambda: ("", "", "", "", ""),
        outputs=[
            rule,
            explanation,
            retrieved,
            prompt,
            confidence
        ]
    )

# =========================
# LAUNCH
# =========================

if __name__ == "__main__":
    demo.launch()