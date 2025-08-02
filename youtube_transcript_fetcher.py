from youtube_transcript_api import YouTubeTranscriptApi
import pandas as pd

df = pd.read_excel("video_links.xlsx") # load the excel file
print(df) #print dataframe

def get_video_id(url):  #extracts the video ID from a youtube URL
    return url.split("v=")[-1]   # split at 'v=' and take what comes after

api = YouTubeTranscriptApi()
df["Transcript"] = "" #make a new column

for index, row in df.iterrows():
    video_url = row["Video_URL"]
    video_id = get_video_id(video_url)
    try:
        transcript = api.fetch(video_id, languages=['en'])
        complete_text = " ".join([snippet.text for snippet in transcript]) # Join all text chunks into one string
        df.at[index, "Transcript"] = complete_text
        print(f"Fetched for {video_id}")
    except Exception as e:
        print(f"Error for {video_id}: {e}")
df.to_excel("video_links_with_transcripts.xlsx", index=False)
print("Transcripts saved to video_links_with_transcripts.xlsx")

