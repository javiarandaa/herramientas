import gradio as gr
import torch
from transformers import pipeline


clasificador_pipeline = pipeline(
    "image-classification",
    model="google/mobilenet_v2_1.0_224",
)


def clasificar(imagen):
    with torch.inference_mode():
        predicciones = clasificador_pipeline(imagen, top_k=3)

    return {
        prediccion["label"]: prediccion["score"]
        for prediccion in predicciones
    }


demo = gr.Interface(
    fn=clasificar,
    inputs=gr.Image(type="pil"),
    outputs=gr.Label(num_top_classes=3),
)


if __name__ == "__main__":
    demo.launch()
