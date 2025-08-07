# analyzers.py
import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def run_analysis(task, transcript):
    if task == "headlines":
        return generate_headlines(transcript)
    elif task == "quotes":
        return generate_quotes(transcript)
    elif task == "blog":
        return draft_blog_post(transcript)
    elif task == "takes":
        return extract_hot_takes(transcript)
    elif task == "schema":
        return generate_schema(transcript)
    else:
        return "Unknown task."

def generate_headlines(transcript):
    prompt = f"""
You are a digital editor. Read the following transcript and generate 3 spicy, clickable headlines that could appear in Google Discover:

Transcript:
{transcript}

Return the headlines only, no explanations.
"""
    return complete(prompt)

def generate_quotes(transcript):
    prompt = f"""
You are a social media strategist. Read the transcript and extract 3 short, bold quotes that would perform well on X (Twitter). They should be eye-catching and ideally under 280 characters:

Transcript:
{transcript}
"""
    return complete(prompt)

def draft_blog_post(transcript):
    prompt = f"""
Write a blog post based on this podcast transcript. Summarize the key ideas in a professional, informative tone. The post should be about 600-800 words long:

Transcript:
{transcript}
"""
    return complete(prompt)

def extract_hot_takes(transcript):
    prompt = f"""
Identify 3 hot takes or strong opinions expressed in the transcript that would make good standalone stories or short-form content:

Transcript:
{transcript}
"""
    return complete(prompt)

def generate_schema(transcript):
    prompt = f"""
Based on this transcript, generate a JSON-LD NewsArticle schema object for a blog post derived from the content. Fill in headline, description, articleBody, and relevant keywords:

Transcript:
{transcript}
"""
    return complete(prompt)

def complete(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are a helpful content strategist."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )
    return response.choices[0].message.content.strip()
