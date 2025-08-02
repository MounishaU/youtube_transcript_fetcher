from youtube_transcript_api import YouTubeTranscriptApi
api = YouTubeTranscriptApi()
transcript = api.fetch('QhTPzc1QRas', ['en'])
print(transcript)
