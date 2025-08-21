# app.py

import gradio as gr
from generate_image import generate_image

def launch_app():
    iface = gr.Interface(
        fn=generate_image,
        inputs="text",
        outputs="image",
        title="Anime Image Generator",
        description="Enter a prompt to generate anime-style images."
    )
    iface.launch()
