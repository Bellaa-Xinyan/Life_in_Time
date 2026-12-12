import json
import urllib.request
import html
def load_transcript(filename):
    if not filename.endswith(".txt"):
        raise ValueError("Please use a TXT file.")
    with open(filename,"r",encoding="utf-8") as file:
        transcript=file.read()
    if transcript.strip()=="":
        raise ValueError("The transcript is empty.")
    return transcript

def clean_text(text):
    text=text.strip()
    lines=text.splitlines()
    cleaned_lines=[]
    for line in lines:
        line=line.strip()
        if line!="":
            cleaned_lines.append(line)
    cleaned_text="\n".join(cleaned_lines)
    return cleaned_text

def split_transcript(text):
    paragraphs=text.split("\n")
    chunks=[]
    for paragraph in paragraphs:
        if paragraph!="":
            chunks.append(paragraph)
    return chunks

def number_chunks(chunks):
    numbered_chunks=[]
    for i in range(len(chunks)):
        paragraph=chunks[i]
        item = {
            "id": i + 1,
            "text": paragraph
        }
        numbered_chunks.append(item)
    return numbered_chunks

def create_paragraph_dictionary(numbered_chunks):
    paragraphs_by_id={}
    for chunk in numbered_chunks:
        paragraphs_by_id[chunk["id"]]=chunk["text"]
    return paragraphs_by_id

class LifeEvent:
    def __init__(self,year,title,description,quote,date_text="",source_paragraph_ids=None):
        self.year=year
        self.title=title
        self.description=description
        self.quote=quote
        self.date_text=date_text
        if source_paragraph_ids is None:
            self.source_paragraph_ids=[]
        else:
            self.source_paragraph_ids=source_paragraph_ids

def get_event_year(event):
    if event.year is None:
        return (1,0)
    else:
        return (0,event.year)

def sort_events(events):
    sorted_events=sorted(events,key=get_event_year)
    return sorted_events

def create_event(event_data):
    event=LifeEvent(
        event_data["year"],
        event_data["title"],
        event_data["description"],
        event_data["quote"],
        event_data["date_text"],
        event_data.get("source_paragraph_ids",[])
    )
    return event

def create_events(event_list):
    events=[]
    for event_data in event_list:
        event=create_event(event_data)
        events.append(event)
    return events

def build_extraction_prompt(numbered_chunks):
    transcript_text=""
    for chunk in numbered_chunks:
        transcript_text+="Paragraph ID: "+str(chunk["id"])+"\n"
        transcript_text+=chunk["text"]+"\n\n"
    prompt="""
You are an assistant helping researchers organize oral history interviews.

Your task is to identify and extract meaningful life events
from the interview transcript.

Follow these instructions carefully:
1. Identify meaningful events in the person's life, including childhood, education, work, marriage, family experiences, migration, and retirement.
2. Extract events that are important to understanding the person's life story. Do not turn every sentence into a separate event.
3. Do not invent facts, dates, people, places, or experiences.
4. Only provide an exact year if the interview explicitly supports that year. Otherwise, use null.
5. Preserve the original expression of time in date_text.
   For example, "大概二十岁的时候".
6. The quote must be copied exactly from the interview. Do not rewrite or invent quotations.
7. Include the paragraph IDs that support each event in source_paragraph_ids. Only use paragraph IDs that actually appear in the transcript.
8. If the same life event is mentioned multiple times, combine the information into one event when appropriate. Include all relevant paragraph IDs.
9. Do NOT combine different life events just because they are related to the same activity, person, or topic.
10. If a person starts an activity and stops it many years later, treat these as TWO separate life events.
    For example, starting a business and closing that business should be extracted as two separate events.
11. If two events happened at different times and represent different life changes or turning points, extract them separately.
12. Each event should focus on ONE main life event or turning point. Do not combine multiple important life changes into one event.
13. If information is unclear, preserve the uncertainty instead of making assumptions.
14. Write titles and descriptions in Chinese. Keep quotations in their original language.
15. If the interview does not provide a time expression, use an empty string for date_text.
16. Arrange all extracted life events in chronological order, from the earliest event to the latest event.
17. When the exact year is unavailable, use the original time expressions and the surrounding interview context to determine the relative chronological order of events.
18. Do not assume that events without an exact year happened after all events with an exact year. An event with an approximate date may have happened before or after an event with an exact year.
19. If two events cannot be reliably ordered based on the interview, keep their original order from the transcript rather than inventing a chronological relationship.
20. Preserve the original time expression in date_text. Never replace an approximate date with an invented exact year.
21. The year field must remain an integer only when the interview explicitly supports an exact year. Otherwise, use null.

Return a valid JSON object with exactly one key: "events".
The value of "events" must be a list of life events.
The events list must be arranged in chronological order.
This chronological order must consider both exact years and approximate time expressions.
Each event must contain exactly these fields:
- year: an integer or null
- title: a short event title in Chinese
- description: a brief description in Chinese
- quote: an exact quotation from the interview
- date_text: the original expression of time, or an empty string if unavailable
- source_paragraph_ids: a list of paragraph ID numbers

If no meaningful life events can be identified,
return an empty JSON list: [].
Do not include explanations or Markdown code fences.
Return only valid JSON.
Here is the interview transcript:
""" + transcript_text
    return prompt

def build_narrative_prompt(events):
    events_text = json.dumps(events, ensure_ascii=False, indent=4)
    prompt = """
You are an oral history editor and historical narrative writer.
Your task is to transform structured life-history materials into a rich, coherent and historically grounded biography.

You are not writing a summary or a chronological list of events.
You are crafting a narrative that allows readers to understand a person's life through their experiences, choices, relationships, historical circumstances, and personal voice.

The materials provided are extracted from oral history interviews.
They may contain fragmented memories, uncertain dates, repetitions, and gaps in the person's life story.

YOUR WRITING PRINCIPLES:
1. NARRATIVE UNDERSTANDING
Read the materials as a connected life story, not as isolated events.
Identify meaningful turning points, recurring experiences, relationships, transitions, and connections between different stages of the person's life.
Build a narrative around the actual experiences in the materials.
Do not impose a predetermined theme or moral interpretation.

2. NARRATIVE STRUCTURE
Organize the biography into meaningful chapters.
Choose the chapter structure based on the person's actual life, rather than following a rigid chronological template.
Chronology may serve as the backbone, but the narrative should also reveal connections between experiences and life stages.
Avoid mechanically assigning one event to one paragraph or one chapter.
Transitions between chapters should feel coherent and natural.

3. HISTORICAL AND LITERARY STYLE
Write in polished, natural Chinese prose with a sense of historical narrative and literary depth.
Draw inspiration from the narrative qualities of historical biographies: attentiveness to individual experience, historical context, human complexity, and meaningful detail.
Do not imitate classical Chinese prose.
Avoid melodramatic language, clichés, generic life lessons, and exaggerated emotional descriptions.
Do not romanticize hardship or portray the interviewee as an idealized or heroic figure.

4. PRESERVING THE INTERVIEWEE'S VOICE
Preserve the individuality of the interviewee.
Use original quotations when they meaningfully convey the person's voice, perspective, or experience.
Do not replace the interviewee's expressions with generic narrative language.
Allow contradictions, ambiguities, ordinary experiences, and unresolved questions to remain in the narrative.

5. HISTORICAL ACCURACY
Use ONLY information supported by the provided materials.
Never invent events, conversations, thoughts, emotions, motivations, historical details, or sensory descriptions.
Do not assume causal relationships between events unless the materials support them.
Preserve uncertainty about dates and facts.
Distinguish the interviewee's recollections from established facts.
Do not fill gaps simply to make the story more coherent.

6. SOURCE TRACEABILITY
Each chapter and each narrative paragraph must include the source_paragraph_ids of the original interview passages that support its content.
Use only paragraph IDs provided in the materials.
Do not fabricate source IDs.
If a paragraph contains interpretation rather than directly documented facts, ensure that the interpretation remains cautious and grounded in the source material.

7. OUTPUT REQUIREMENTS
Return a valid JSON object with exactly these keys:

- title: the biography title
- introduction: a short opening section
- chapters: a list of chapters

Each chapter must contain:
- chapter_title: the chapter title
- content: a list of narrative paragraphs

Each narrative paragraph must contain:
- text: the narrative paragraph written in Chinese
- source_paragraph_ids: a list of source paragraph IDs

The output must contain a complete biography, not an outline or a list of bullet points.
Do not include explanations, writing notes, or Markdown code fences.
Return valid JSON only.

Here are the life-history materials:
""" + events_text
    return prompt

def ask_ai(prompt):
    url = "http://localhost:11434/api/generate"
    data = {
        "model":"qwen3.5:4b",
        "prompt":prompt,
        "stream":False,
        "format":"json"
        }
    request = urllib.request.Request(
        url,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(request, timeout=1200) as response:
        result=json.loads(response.read().decode("utf-8"))
    ai_response=result["response"]
    return ai_response

def generate_html(biography, complete_events):
    html_content = ""
    html_content += "<!DOCTYPE html>"
    html_content += "<html>"
    html_content += "<head>"
    html_content += '<meta charset="UTF-8">'
    html_content += """
    <style>
        body {
            max-width: 1150px;
            margin: 60px auto;
            padding: 50px 65px;
            background-color: #fffdf8;
            color: #333333;
            font-family: "Songti SC", "SimSun", serif;
            line-height: 2;
        }
        h1 {
            text-align: center;
            font-size: 32px;
            color: #493b32;
            margin-bottom: 30px;
        }
        h2 {
            font-size: 22px;
            color: #795c45;
            border-left: 4px solid #b99a78;
            padding-left: 14px;
            margin-top: 45px;
            margin-bottom: 20px;
        }
        p {
            font-size: 16px;
            line-height: 2;
            text-indent: 2em;
            margin-bottom: 18px;
        }
            .toc {
            background-color: #f5f0e8;
            padding: 20px 30px;
            margin: 35px 0 50px;
            border-radius: 8px;
        }
        .toc h2 {
            margin-top: 0;
            border-left: none;
            padding-left: 0;
            font-size: 20px;
        }
        .toc ul {
            list-style: none;
            padding-left: 0;
        }
        .toc li {
            margin: 8px 0;
        }
        .toc a {
            color: #795c45;
            text-decoration: none;
        }
        .toc a:hover {
            text-decoration: underline;
        }
        .timeline {
            margin: 50px 0;
        }
        .timeline-track {
            display: flex;
            gap: 0;
            overflow-x: auto;
            padding: 30px 10px 35px;
        }
        .timeline-item {
            flex: 0 0 240px;
            position: relative;
            box-sizing: border-box;
            padding: 25px 20px 20px;
            border-top: 2px solid #b99a78;
        }
        .timeline-item::before {
            content: "";
            position: absolute;
            width: 14px;
            height: 14px;
            background-color: #b99a78;
            border-radius: 50%;
            top: -8px;
            left: 20px;
        }
        .timeline-year {
            color: #a17d59;
            font-size: 15px;
            font-weight: bold;
            margin-bottom: 12px;
        }
        .timeline-item h3 {
            color: #493b32;
            font-size: 18px;
            margin-bottom: 12px;
        }
        .timeline-item p {
            font-size: 14px;
            line-height: 1.8;
            text-indent: 0;
            margin: 0;
        }
        .source-details {
            margin-top: 18px;
            font-size: 14px;
        }
        .source-details summary {
            color: #98734f;
            cursor: pointer;
            font-size: 14px;
        }
        .source-details blockquote {
            margin: 12px 0;
            padding: 12px 18px;
            background-color: #f5f0e8;
            border-left: 3px solid #b99a78;
            color: #555555;
            line-height: 1.8;
        }
        .photo-gallery {
            display: flex;
            gap: 20px;
            margin: 35px 0 45px;
            overflow-x: auto;
            padding: 10px 0;
        }
        .photo-card {
            flex: 0 0 220px;
        }
        .photo-card img {
            width: 100%;
            height: 150px;
            object-fit: cover;
            border-radius: 8px;
        }
        .photo-card p {
            text-align: center;
            text-indent: 0;
            font-size: 14px;
            color: #795c45;
            margin-top: 8px;
        }
        .hero {
            text-align: center;
            margin-bottom: 55px;
        }
        .hero img {
            display: block;
            width: 100%;
            height: 430px;
            object-fit: cover;
            object-position: center 30%;
            border-radius: 3px;
            filter: sepia(15%) saturate(80%) contrast(95%);
            box-shadow: 0 12px 35px rgba(70, 55, 40, 0.16);
        }
        .hero h1 {
            font-size: 38px;
            color: #493b32;
            margin-top: 35px;
            margin-bottom: 18px;
            letter-spacing: 3px;
        }
    </style>
    """
    html_content += "<title>" + html.escape(biography["title"]) + "</title>"
    html_content += "</head>"
    html_content += "<body>"
    html_content += '<div class="hero">'
    html_content += '<img src="../images/old_portrait_1.jpg" alt="人物肖像">'
    html_content += "<h1>" + html.escape(biography["title"]) + "</h1>"
    html_content += '<div class="hero-introduction">'
    introduction = biography["introduction"]
    if isinstance(introduction, str):
        html_content += "<p>" + html.escape(introduction) + "</p>"
    elif isinstance(introduction, list):
        for paragraph in introduction:
            html_content += "<p>" + html.escape(paragraph["text"]) + "</p>"
    html_content += "</div>"
    html_content += "</div>"
    html_content += '<div class="photo-gallery">'
    photos = [
        ("../images/young_portrait_1.jpg", "青年时期"),
        ("../images/mid_portrait_1.jpg", "中年时期"),
        ("../images/village.jpg", "故乡与农村生活"),
        ("../images/family.jpg", "家庭生活")
    ]
    for image_path, caption in photos:
        html_content += '<div class="photo-card">'
        html_content += '<img src="' + image_path + '" alt="' + caption + '">'
        html_content += '<p>' + caption + '</p>'
        html_content += '</div>'
    html_content += '</div>'
    html_content += '<div class="toc">'
    for index, chapter in enumerate(biography["chapters"]):
        html_content += '<li><a href="#chapter-' + str(index) + '">'
        html_content += html.escape(chapter["chapter_title"])
        html_content += "</a></li>"
    html_content += "</ul>"
    html_content += "</div>"
    html_content += '<div class="timeline">'
    html_content += "<h2>人生时间线</h2>"
    html_content += '<div class="timeline-track">'
    for event in complete_events:
        html_content += '<div class="timeline-item">'
        if event["year"] is not None:
            html_content += '<div class="timeline-year">'
            html_content += html.escape(str(event["year"])) + "年"
            html_content += "</div>"
        elif event["date_text"]:
            html_content += '<div class="timeline-year">'
            html_content += html.escape(event["date_text"])
            html_content += "</div>"
        html_content += "<h3>" + html.escape(event["title"]) + "</h3>"
        html_content += "<p>" + html.escape(event["description"]) + "</p>"
        html_content += '<details class="source-details">'
        html_content += '<summary>查看访谈原文</summary>'
        for paragraph in event["original_paragraphs"]:
            html_content += '<blockquote>'
            html_content += html.escape(paragraph)
            html_content += '</blockquote>'
        html_content += '</details>'
        html_content += "</div>"
    html_content += "</div>"
    html_content += "</div>"
    
    for index, chapter in enumerate(biography["chapters"]):
        if not chapter.get("content"):
            continue
        html_content += '<h2 id="chapter-' + str(index) + '">'
        html_content += html.escape(chapter["chapter_title"]) + "</h2>"
        for paragraph in chapter["content"]:
            html_content += "<p>" + html.escape(paragraph["text"]) + "</p>"
    html_content += "</body>"
    html_content += "</html>"
    with open("output/biography_1.html", "w", encoding="utf-8") as file:
        file.write(html_content)



transcript=load_transcript("data/interview_1.txt")
cleaned_transcript = clean_text(transcript)
chunks = split_transcript(cleaned_transcript)
numbered_chunks = number_chunks(chunks)
paragraphs_by_id=create_paragraph_dictionary(numbered_chunks)
prompt = build_extraction_prompt(numbered_chunks)

print("Qwen is analyzing the interview. Please wait around 10 minutes...")
ai_response = ask_ai(prompt)
with open("output/extraction_result.json", "w", encoding="utf-8") as file:
    file.write(ai_response)
print("AI extraction completed.")
print("Extraction result saved.")

with open("output/extraction_result.json", "r", encoding="utf-8") as file:
    saved_data=json.load(file)
event_list=saved_data["events"]
events=create_events(event_list)
complete_events=[]
for event in events:
    original_paragraphs=[]
    for paragraph_id in event.source_paragraph_ids:
        if paragraph_id in paragraphs_by_id:
            original_text=paragraphs_by_id[paragraph_id]
            original_paragraphs.append(original_text)
    event_data={
        "year": event.year,
        "title": event.title,
        "description": event.description,
        "quote": event.quote,
        "date_text": event.date_text,
        "source_paragraph_ids": event.source_paragraph_ids,
        "original_paragraphs": original_paragraphs
    }
    complete_events.append(event_data)

with open("output/complete_events.json", "w", encoding="utf-8") as file:
    json.dump(complete_events, file, ensure_ascii=False, indent=4)
print("Original paragraphs retrieved.")
print("Total events:", len(complete_events))
print("Complete events saved.")

narrative_prompt = build_narrative_prompt(complete_events)
print("Qwen is writing the biography. Please wait 10 more minutes...")
narrative_result = ask_ai(narrative_prompt)
with open("output/narrative_result.json", "w", encoding="utf-8") as file:
    file.write(narrative_result)
print("Biography generated.")
print("Narrative saved.")

with open("output/narrative_result.json", "r", encoding="utf-8") as file:
    biography = json.load(file)
with open("output/complete_events.json", "r", encoding="utf-8") as file:
    complete_events = json.load(file)

generate_html(biography, complete_events)

print("HTML website generated.")
