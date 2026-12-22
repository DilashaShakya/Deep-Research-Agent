import os

import gradio as gr
from dotenv import load_dotenv
from research_manager import ResearchManager
from styles import CSS, JS, EXAMPLES, HEADER_HTML, HEAD

load_dotenv(override=True)


async def run(query: str):
    async for status_update in ResearchManager().run(query):
        yield status_update


with gr.Blocks(title="Deep Research") as ui:
    gr.HTML(HEADER_HTML)

    with gr.Row(elem_classes="dr-query-row"):
        query_textbox = gr.Textbox(
            placeholder="What should we investigate?",
            show_label=False,
            container=False,
            autofocus=True,
            elem_id="dr-query",
            scale=5,
            lines=1,
            max_lines=1,
        )
        run_button = gr.Button("Investigate", variant="primary", elem_id="dr-run", scale=0)

    with gr.Column(elem_id="dr-examples-panel") as examples_panel:
        gr.HTML('<div class="dr-examples-label">Try one</div>')
        gr.Examples(examples=EXAMPLES, inputs=query_textbox, elem_id="dr-examples")

    report = gr.Markdown(elem_id="dr-report", visible=False)

    def begin_investigation(query: str):
        if not (query or "").strip():
            return gr.update(), gr.update()
        return gr.update(visible=False), gr.update(visible=True)

    run_button.click(
        begin_investigation,
        inputs=query_textbox,
        outputs=[examples_panel, report],
    ).then(run, inputs=query_textbox, outputs=report)
    query_textbox.submit(
        begin_investigation,
        inputs=query_textbox,
        outputs=[examples_panel, report],
    ).then(run, inputs=query_textbox, outputs=report)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 7860))
    ui.launch(
        css=CSS,
        js=JS,
        head=HEAD,
        server_name="0.0.0.0",
        server_port=port,
    )
