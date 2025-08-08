import gradio as gr
import requests

def match_api(resume_file, jd_text):
    url = "http://127.0.0.1:8000/match/"
    files = {'resume': resume_file}
    data = {'job_desc': jd_text, 'username': 'demo_user'}
    response = requests.post(url, files=files, data=data)
    return f"Match Score: {response.json()['similarity'] * 100:.2f}%"

gr.Interface(
    fn=match_api,
    inputs=[
        gr.File(label="Upload Resume (.txt only)"),
        gr.Textbox(label="Paste Job Description", lines=6)
    ],
    outputs="text",
    title="Resume to JD Matcher",
).launch()
