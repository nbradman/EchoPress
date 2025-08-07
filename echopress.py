# EchoPress Flask App (Simplified for Timestamping)

from flask import Flask, request, render_template_string, send_file
import os

from transcriber import transcribe_file, transcribe_youtube
from utils.file_helpers import save_transcript_as_txt

app = Flask(__name__)
transcript_cache = {}

HTML_TEMPLATE = '''
<!doctype html>
<title>EchoPress</title>
<h1>Upload Audio/Video or Paste YouTube URL</h1>
<form method=post enctype=multipart/form-data>
  <input type=file name=file>
  <input type=text name=url placeholder="YouTube URL">
  <input type=submit value=Transcribe>
</form>

{% if transcript %}
  <h2>Transcript with Timestamps</h2>
  <form action="/download" method="get">
    <button type="submit">Download Transcript (.txt)</button>
  </form>
  <pre>{{ transcript }}</pre>
{% endif %}
'''

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        file = request.files.get('file')
        youtube_url = request.form.get('url')

        if file:
            transcript = transcribe_file(file)
        elif youtube_url:
            transcript = transcribe_youtube(youtube_url)
        else:
            return render_template_string(HTML_TEMPLATE, transcript=None)

        transcript_cache['content'] = transcript
        return render_template_string(HTML_TEMPLATE, transcript=transcript)

    return render_template_string(HTML_TEMPLATE, transcript=None)

@app.route('/download')
def download_txt():
    if 'content' not in transcript_cache:
        return "No transcript available", 404

    return send_file(
        save_transcript_as_txt(transcript_cache['content']),
        as_attachment=True,
        download_name="transcript.txt"
    )

if __name__ == '__main__':
    app.run(debug=True)

