import streamlit as st
import requests
import random

st.set_page_config(page_title="ZUTOMAYO 플레이리스트")
st.title("🌙 ZUTOMAYO 플레이리스트")

API_KEY="AIzaSyApu_YW_c7nrkqvOf-Av5U8JsPf0DwVbVE"
PLAYLIST_ID="PLcNHkkrxbV9kblqt3m86R5uAuAc8cgCbt"

def get_videos():
    videos=[]
    page_token=None
    while True:
        url=("https://www.googleapis.com/youtube/v3/playlistItems"+f"?part=snippet&maxResults=50&playlistId={PLAYLIST_ID}&key={API_KEY}")
        if page_token:
            url+=f"&pageToken={page_token}"
        try:
            r=requests.get(url,timeout=10)
            r.raise_for_status()
            data=r.json()
            videos.extend(data.get("items",[]))
            page_token=data.get("nextPageToken")
            if not page_token:
                break
        except Exception as e:
            st.error(f"API 호출 오류: {e}")
            break
    return videos

videos=get_videos()
st.write(f"총 {len(videos)}개의 영상이 있습니다.")
keyword=st.text_input("검색어를 입력하세요")
option=st.selectbox("정렬 방식",("최신순","오래된 순","가나다순"))
if option=="가나다순":
    videos.sort(key=lambda x:x.get("snippet",{}).get("title",""))
elif option=="오래된 순":
    videos.reverse()
if videos and st.button("🎵 랜덤 추천곡"):
    song=random.choice(videos)
    title=song.get("snippet",{}).get("title","")
    vid=song.get("snippet",{}).get("resourceId",{}).get("videoId","")
    st.success(f"오늘의 추천곡 : {title}")
    if vid:
        st.video(f"https://www.youtube.com/watch?v={vid}")
st.divider()
for item in videos:
    s=item.get("snippet",{})
    title=s.get("title","")
    if keyword and keyword.lower() not in title.lower():
        continue
    vid=s.get("resourceId",{}).get("videoId","")
    thumb=s.get("thumbnails",{}).get("medium",{}).get("url","")
    if thumb:
        st.image(thumb,width=320)
    st.write(f"### {title}")
    if vid:
        if st.button(f"영상 재생 - {title}",key=vid):
            st.video(f"https://www.youtube.com/watch?v={vid}")
        st.link_button("유튜브에서 보기",f"https://www.youtube.com/watch?v={vid}")
    st.write("---")
