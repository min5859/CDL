import streamlit as st

class TabDifyApp:
    def __init__(self):
        # Dify 앱의 URL을 여기에 입력하세요.
        self.dify_app_url = "http://console.dify.samaungds.net/chat/kgzj1uukw8k1h1au"

    def render(self):
        st.header("Dify App")

        if self.dify_app_url:
            try:
                st.components.v1.iframe(self.dify_app_url, height=800, scrolling=True)
            except Exception as e:
                st.error(f"Dify 앱을 로드하는 중 오류가 발생했습니다: {e}")
                st.markdown(f"Dify 앱을 직접 열려면 [여기를 클릭하세요]({self.dify_app_url}).", unsafe_allow_html=True)
        else:
            st.warning("Dify 앱 URL이 설정되지 않았습니다.")