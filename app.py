import gradio as gr
from transformers import pipeline

# Loads the fine-tuned model (Ensure you download it from Colab and place it in a folder named 'model')
classifier = pipeline("text-classification", model="./model", return_all_scores=True)

def classify_take(text):
    results = classifier(text)[0]
    results = sorted(results, key=lambda x: x['score'], reverse=True)
    return f"Label: {results[0]['label']}", f"Confidence: {results[0]['score']:.2f}"

interface = gr.Interface(
    fn=classify_take,
    inputs=gr.Textbox(lines=4, placeholder="Enter a cricket comment..."),
    outputs=[gr.Textbox(label="Prediction"), gr.Textbox(label="Confidence")],
    title="TakeMeter: Cricket Discourse Classifier"
)

if __name__ == "__main__":
    interface.launch()