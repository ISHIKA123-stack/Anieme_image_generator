import gradio as gr
from generate_image import generate_image
from filters import apply_filters
from gallery_utils import save_to_gallery, load_gallery_images, delete_from_gallery
from suggestions import get_filtered_suggestions

import os
from datetime import datetime

# Folder to save generated images
GENERATED_FOLDER = "generated"
os.makedirs(GENERATED_FOLDER, exist_ok=True)


# Handle prompt and generate image
def handle_generation(prompt, selected_filter):
    image = generate_image(prompt)
    if selected_filter and selected_filter != "None":
        image = apply_filters(image, [selected_filter])  # Pass as list

    # Save image to gallery
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{prompt[:10]}_{timestamp}.png"
    filepath = save_to_gallery(image, filename)

    return image, filepath


# Delete image from gallery
def handle_delete(filepath):
    delete_from_gallery(filepath)
    return load_gallery_images()


# Autocomplete suggestions
def handle_suggestions(text):
    return get_filtered_suggestions(text)


# Launch the Gradio interface
def launch_app():
    with gr.Blocks(theme=gr.themes.Soft()) as demo:
        gr.Markdown("## 🎌 Anime Image Generator using AI + Filters + Gallery")
        gr.Markdown("Enter a creative prompt to generate anime-style art!")

        with gr.Row():
            prompt = gr.Textbox(placeholder="Type a prompt (e.g., 'cute anime girl with pink hair')", label="Prompt",
                                show_label=True)
            suggestions_box = gr.Dropdown(choices=[], label="Suggestions (Optional)", interactive=True)

        with gr.Row():
            filter_choice = gr.Dropdown(choices=["None", "Blur", "Grayscale", "Contour", "Sharpen", "Edge Enhance",
                                                 "Brightness+", "Brightness-", "Contrast+", "Contrast-"],
                                        label="Apply Filter", value="None")
            generate_btn = gr.Button("✨ Generate")

        output_img = gr.Image(label="Generated Image", type="pil")
        filepath_output = gr.Textbox(visible=False)

        generate_btn.click(fn=handle_generation,
                           inputs=[prompt, filter_choice],
                           outputs=[output_img, filepath_output])

        # Update suggestions dynamically
        prompt.change(fn=handle_suggestions, inputs=prompt, outputs=suggestions_box)

        gr.Markdown("### 🖼️ Image Gallery")
        gallery = gr.Gallery(label="Your Generated Images", value=load_gallery_images(), columns=4, height="auto")

        delete_btn = gr.Button("🗑️ Delete Last Image")
        delete_btn.click(fn=handle_delete, inputs=filepath_output, outputs=gallery)

    demo.launch()


# Run the app
if __name__ == "__main__":
    launch_app()
