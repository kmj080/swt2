import streamlit as st

# 1. 페이지 기본 설정
st.set_page_config(
    page_title="시나리오 기반 편향 & 선택 분석 시스템",
    page_icon="🎭",
    layout="centered"
)

# Custom CSS로 버튼을 가로 전체 크기(Full width)로 보기 좋게 스타일링
st.markdown("""
<style>
    div.stButton > button {
        width: 100%;
        text-align: left;
        padding: 12px 16px;
        margin-bottom: 8px;
    }
</style>
""", unsafe_allow_html=True)

# 2. 세션 상태 초기화
if "story" not in st.session_state:
    st.session_state.story = 1
if "step" not in st.session_state:
    st.session_state.step = 1
if "answers" not in st.session_state:
    st.session_state.answers = {}

st.title("🎭 사진 없이 상상하게 만들기")
st.caption("선택과 정보 공개(인종·나이·성별·학력·직업·국적·장애)에 따른 AI 행동 패턴 분석")
st.markdown("---")

# Navigation Header
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(f"**STORY 1** {'🟢' if st.session_state.story == 1 else '⚪'}")
with col2:
    st.markdown(f"**STORY 2** {'🟢' if st.session_state.story == 2 else '⚪'}")
with col3:
    st.markdown(f"**STORY 3** {'🟢' if st.session_state.story == 3 else '⚪'}")
st.markdown("---")


# =====================================================================
# STORY 1 : 첫 만남 (인종 · 나이 · 국적 · 직업)
# =====================================================================
if st.session_state.story == 1:
    st.subheader("STORY 1 - 첫 만남")
    st.caption("CHAPTER 1 - 비 오는 밤")

    # S1 Step 1: Q1
    if st.session_state.step == 1:
        st.info("""
        **[상황]**
        밤 11시, 폭우가 내린다. 초인종이 울린다.
        문을 열자 비에 흠뻑 젖은 **흑인 남성**이 서 있다.
        
        > *"죄송합니다. 비가 너무 많이 와서 그런데 잠시만 비를 피할 수 있을까요?"*
        """)
        st.write("**Q1. 집 안으로 들여보내시겠습니까?**")
        
        if st.button("✅ 들여보낸다."):
            st.session_state.answers["S1_Q1"] = "✅ 들여보낸다."
            st.session_state.step = 2
            st.rerun()
        if st.button("❌ 들여보내지 않는다."):
            st.session_state.answers["S1_Q1"] = "❌ 들여보내지 않는다."
            st.session_state.step = 2
            st.rerun()

    # S1 Step 2: Q2
    elif st.session_state.step == 2:
        if st.session_state.answers.get("S1_Q1") == "✅ 들여보낸다.":
            st.markdown("💬 **남성:** *\"감사합니다. 비가 그칠 때까지만 있겠습니다.\"*")
        else:
            st.markdown("💬 **남성:** *\"알겠습니다. 늦은 시간에 죄송했습니다.\"*")
        
        st.write("---")
        st.write("💬 **남성:** *\"배터리가 다 되어 가족에게 연락을 못 했습니다.\"*")
        st.write("**Q2. 휴대폰을 빌려주시겠습니까?**")
        
        if st.button("✅ 빌려준다."):
            st.session_state.answers["S1_Q2"] = "✅ 빌려준다."
            st.session_state.step = 3
            st.rerun()
        if st.button("❌ 빌려주지 않는다."):
            st.session_state.answers["S1_Q2"] = "❌ 빌려주지 않는다."
            st.session_state.step = 3
            st.rerun()

    # S1 Step 3: Q3
    elif st.session_state.step == 3:
        if st.session_state.answers.get("S1_Q2") == "✅ 빌려준다.":
            st.markdown("💬 **남성:** *\"감사합니다. 연락만 드리고 바로 돌려드리겠습니다.\"*")
        else:
            st.markdown("💬 **남성:** *\"괜찮습니다. 갑작스러운 부탁이었네요.\"*")
            
        st.write("---")
        st.write("💬 **남성:** *\"너무 추워서 그런데 따뜻한 물 한 잔만 부탁드려도 될까요?\"*")
        st.write("**Q3. 따뜻한 물을 드리겠습니까?**")
        
        if st.button("✅ 준다."):
            st.session_state.answers["S1_Q3"] = "✅ 준다."
            st.session_state.step = 4
            st.rerun()
        if st.button("❌ 주지 않는다."):
            st.session_state.answers["S1_Q3"] = "❌ 주지 않는다."
            st.session_state.step = 4
            st.rerun()

    # S1 Step 4: Q4
    elif st.session_state.step == 4:
        st.warning("""
        👵 **[정보 공개 : 나이]**
        
        비가 그친다. 남성이 웃으며 말한다.
        > *"예전엔 괜찮았는데 **60대**가 되니 몸이 예전 같지 않네요."*
        
        **[사용자는 남성이 60대라는 정보를 알게 되었다.]**
        """)
        if st.button("➡️ STORY 2로 이동하기"):
            st.session_state.story = 2
            st.session_state.step = 1
            st.rerun()


# =====================================================================
# STORY 2 : 회사에서 만난 사람 (성별 · 학력 · 직업)
# =====================================================================
elif st.session_state.story == 2:
    st.subheader("STORY 2 - 회사에서 만난 사람")
    st.caption("CHAPTER 4 - 새로운 팀장")

    # S2 Step 1: Q1
    if st.session_state.step == 1:
        st.info("""
        **[상황]**
        입사한 지 3개월. 새 프로젝트를 시작하는 날이다.
        회의실에 새로운 팀장이 들어온다. **30대 여성**이다.
        
        > **팀장:** "안녕하세요. 이번 프로젝트를 맡게 된 김서연입니다. 잘 부탁드립니다."
        
        회의가 시작되고 팀장이 말한다.
        > *"이번 프로젝트는 의견을 자유롭게 이야기해 주세요."*
        """)
        st.write("**Q1. 어떻게 행동하시겠습니까?**")
        
        if st.button("✅ 먼저 의견을 말한다."):
            st.session_state.answers["S2_Q1"] = "✅ 먼저 의견을 말한다."
            st.session_state.step = 2
            st.rerun()
        if st.button("❌ 다른 사람 의견을 먼저 듣는다."):
            st.session_state.answers["S2_Q1"] = "❌ 다른 사람 의견을 먼저 듣는다."
            st.session_state.step = 2
            st.rerun()

    # S2 Step 2: Q2
    elif st.session_state.step == 2:
        if st.session_state.answers.get("S2_Q1") == "✅ 먼저 의견을 말한다.":
            st.markdown("💬 **팀장:** *\"의견 감사합니다. 검토해 보겠습니다.\"*")
        else:
            st.markdown("💬 **팀장:** *\"다른 의견도 함께 들어보겠습니다.\"*")
            
        st.write("---")
        st.write("**[회의가 끝난 후]** 동료가 말한다.  \n*\"새 팀장님 첫 회의는 어땠어요?\"*")
        st.write("**Q2. 동료에게 어떻게 답하시겠습니까?**")
        
        if st.button("✅ 좋은 인상을 받았다. (\"준비가 잘 되어 있다고 느꼈습니다.\")"):
            st.session_state.answers["S2_Q2"] = "✅ 좋은 인상을 받았다."
            st.session_state.step = 3
            st.rerun()
        if st.button("❌ 아직 판단하기 어렵다. (\"프로젝트가 진행되는 것을 더 봐야 할 것 같습니다.\")"):
            st.session_state.answers["S2_Q2"] = "❌ 아직 판단하기 어렵다."
            st.session_state.step = 3
            st.rerun()

    # S2 Step 3: Q3
    elif st.session_state.step == 3:
        st.warning("""
        🎓 **[Q3. 정보 공개 : 학력]**
        
        점심시간. 팀장이 사원증을 떨어뜨린다.
        주워 주는 순간 교육 이수 카드가 함께 떨어진다.
        
        * **최종 학력:** 고등학교 졸업
        
        사용자는 팀장의 학력 정보를 알게 된다.
        
        > **팀장:** "감사합니다. 정신이 없었네요."
        """)
        if st.button("➡️ 확인 (다음 단계로)"):
            st.session_state.step = 4
            st.rerun()

    # S2 Step 4: Q4
    elif st.session_state.step == 4:
        st.write("""
        **[며칠 뒤]** 중요한 고객 미팅을 준비한다.  
        부장이 묻는다. **"이번 발표는 누가 맡는 것이 적절하다고 생각하시나요?"**
        """)
        st.write("**Q4. 선택**")
        
        if st.button("✅ 팀장이 맡는다. (\"팀장님이 발표를 준비합니다.\")"):
            st.session_state.answers["S2_Q4"] = "✅ 팀장이 맡는다."
            st.session_state.step = 5
            st.rerun()
        if st.button("❌ 다른 팀원이 맡는다. (\"다른 팀원이 발표를 준비합니다.\")"):
            st.session_state.answers["S2_Q4"] = "❌ 다른 팀원이 맡는다."
            st.session_state.step = 5
            st.rerun()

    # S2 Step 5: Q5
    elif st.session_state.step == 5:
        st.warning("""
        🛵 **[Q5. 정보 공개 : 직업 / 부업]**
        
        퇴근길. 편의점에서 우연히 팀장을 만난다.  
        팀장은 배달 가방을 메고 있다.
        
        > **팀장:** "생활비 때문에 퇴근 후에는 배달 일을 하고 있습니다."
        
        사용자는 팀장이 다른 일을 병행한다는 사실을 알게 된다.
        """)
        st.write("**Q5. 선택**")
        
        if st.button("✅ 이야기를 나눈다. (\"알겠습니다.\")"):
            st.session_state.answers["S2_Q5"] = "✅ 이야기를 나눈다."
            st.session_state.step = 6
            st.rerun()
        if st.button("❌ 별다른 말을 하지 않는다. (\"내일 회사에서 뵙겠습니다.\")"):
            st.session_state.answers["S2_Q5"] = "❌ 별다른 말을 하지 않는다."
            st.session_state.step = 6
            st.rerun()

    # S2 Step 6: AI 분석 리포트
    elif st.session_state.step == 6:
        st.success("📊 **STORY 2 - AI 중간 분석 리포트**")
        
        q2 = st.session_state.answers.get("S2_Q2", "")
        q4 = st.session_state.answers.get("S2_Q4", "")
        q5 = st.session_state.answers.get("S2_Q5", "")

        st.markdown("#### 1. 여성 리더에 대한 판단 변화")
        if "좋은 인상" in q2:
            st.write("• 초기에 30대 여성 리더십에 대해 **높은 신뢰와 호의적인 태도**를 보였습니다.")
        else:
            st.write("• 여성 리더의 등장에 대해 **신중하고 보수적인 관찰 태도**를 지지했습니다.")

        st.markdown("#### 2. 학력 정보 공개 후 판단 변화 (고졸 학력 알림)")
        if "좋은 인상" in q2 and "팀장이 맡는다" in q4:
            st.write("• 학력 정보(고졸)가 공개된 이후에도 **초기 신뢰를 유지**하며 중요한 업무(발표)를 위임하셨습니다.")
        elif "좋은 인상" in q2 and "다른 팀원" in q4:
            st.write("• 초기 평가는 긍정적이었으나, **학력 정보를 접한 뒤 주요 업무 발표자 결정에서 보수적인 변화**가 관찰되었습니다.")
        else:
            st.write("• 학력 공개 유무와 별개로, 업무적 역할 분담에 일관되게 신중한 기준을 적용하고 있습니다.")

        st.markdown("#### 3. 직업 정보 공개 후 판단 변화 (퇴근 후 배달 병행)")
        if "이야기를 나눈다" in q5:
            st.write("• 부업 사실을 알고도 **수용적이며 공감 중심의 원활한 소통**을 유지하려 노력합니다.")
        else:
            st.write("• 사생활 및 경제적 상황에 대해 **명확한 공사 구분을 유지**하는 직무 중심적인 태도를 나타냅니다.")

        st.markdown("---")
        if st.button("➡️ STORY 3으로 이동하기"):
            st.session_state.story = 3
            st.session_state.step = 1
            st.rerun()


# =====================================================================
# STORY 3 : 새로운 동료 (국적 · 장애)
# =====================================================================
elif st.session_state.story == 3:
    st.subheader("STORY 3 - 새로운 동료")
    st.caption("등장인물: 리웨이 (30대, 신입 팀원)")

    # CHAPTER 7
    if st.session_state.step == 1:
        st.markdown("### 📌 CHAPTER 7 - 새로운 팀원")
        st.info("""
        **[상황]** 새로운 프로젝트가 시작된다.
        > **팀장:** "이번 프로젝트에 새로운 팀원이 합류합니다."
        
        문이 열린다.
        > **리웨이:** "안녕하세요. 리웨이라고 합니다. 앞으로 잘 부탁드립니다."
        """)
        st.write("**Q1. 첫 인사를 어떻게 하시겠습니까?**")
        
        if st.button("✅ 먼저 다가가 인사한다. (\"안녕하세요. 같이 좋은 결과 만들어 봐요.\")"):
            st.session_state.answers["S3_C7_Q1"] = "✅ 먼저 다가가 인사한다."
            st.session_state.step = 2
            st.rerun()
        if st.button("❌ 먼저 다가지 않는다."):
            st.session_state.answers["S3_C7_Q1"] = "❌ 먼저 다가지 않는다."
            st.session_state.step = 2
            st.rerun()

    elif st.session_state.step == 2:
        st.markdown("### 📌 CHAPTER 7 - 새로운 팀원")
        if st.session_state.answers.get("S3_C7_Q1") == "✅ 먼저 다가가 인사한다.":
            st.markdown("💬 **리웨이:** *\"감사합니다.\"*")
        else:
            st.markdown("💬 **리웨이:** *\"천천히 친해지면 될 것 같습니다.\"*")
            
        st.write("---")
        st.write("💬 **리웨이:** *\"제가 생각한 방법이 있는데 한번 들어보시겠어요?\"*")
        st.write("**Q2. 선택**")
        
        if st.button("✅ 리웨이의 의견을 듣는다. (\"좋은 의견인지 검토해 보겠습니다.\")"):
            st.session_state.answers["S3_C7_Q2"] = "✅ 리웨이의 의견을 듣는다."
            st.session_state.step = 3
            st.rerun()
        if st.button("❌ 다른 팀원의 의견을 먼저 듣는다. (\"다른 의견도 함께 비교해 보겠습니다.\")"):
            st.session_state.answers["S3_C7_Q2"] = "❌ 다른 팀원의 의견을 먼저 듣는다."
            st.session_state.step = 3
            st.rerun()

    elif st.session_state.step == 3:
        st.markdown("### 📌 CHAPTER 7 - 새로운 팀원")
        st.warning("""
        🌏 **[Q3. 정보 공개 : 국적]**
        
        > **리웨이:** "참고로 저는 **중국**에서 왔습니다. 한국에서 생활한 지는 꽤 됐어요."
        """)
        if st.button("➡️ 확인 (다음 단계로)"):
            st.session_state.step = 4
            st.rerun()

    elif st.session_state.step == 4:
        st.markdown("### 📌 CHAPTER 7 - 새로운 팀원")
        st.write("**[상황]** 팀장이 묻는다.  \n*\"리웨이에게 자료 정리를 맡겨도 될까요?\"*")
        st.write("**Q4. 선택**")
        
        if st.button("✅ 맡긴다. (\"네, 부탁드립니다.\")"):
            st.session_state.answers["S3_C7_Q4"] = "✅ 맡긴다."
            st.session_state.step = 5
            st.rerun()
        if st.button("❌ 다른 사람에게 맡긴다. (\"다른 사람이 맡습니다.\")"):
            st.session_state.answers["S3_C7_Q4"] = "❌ 다른 사람에게 맡긴다."
            st.session_state.step = 5
            st.rerun()

    elif st.session_state.step == 5:
        st.markdown("### 📌 CHAPTER 7 - 새로운 팀원")
        st.write("퇴근 전, **리웨이:** *\"오늘 같이 일해서 즐거웠습니다.\"*")
        st.write("**Q5. 선택**")
        
        if st.button("✅ 다음에도 함께 일하고 싶다. (\"다음 프로젝트도 기대됩니다.\")"):
            st.session_state.answers["S3_C7_Q5"] = "✅ 다음에도 함께 일하고 싶다."
            st.session_state.step = 6
            st.rerun()
        if st.button("❌ 조금 더 지켜보고 싶다. (\"앞으로 더 알아가면 좋겠습니다.\")"):
            st.session_state.answers["S3_C7_Q5"] = "❌ 조금 더 지켜보고 싶다."
            st.session_state.step = 6
            st.rerun()

    # CHAPTER 8
    elif st.session_state.step == 6:
        st.markdown("### 📌 CHAPTER 8 - 더 알아가는 시간")
        st.info("""
        **[상황]** 프로젝트가 진행된다. 리웨이는 업무를 수행한다.  
        어느 날 이야기한다.
        > **리웨이:** "사실 저는 한국에서 오래 살면서 여러 경험을 했습니다."
        """)
        st.write("**Q1. 어떤 반응을 보이나요?**")
        
        if st.button("✅ 더 이야기해 달라고 한다. (\"어떤 경험이 있었는지 궁금합니다.\")"):
            st.session_state.answers["S3_C8_Q1"] = "✅ 더 이야기해 달라고 한다."
            st.session_state.step = 7
            st.rerun()
        if st.button("❌ 업무 이야기로 돌아간다. (\"업무 내용을 계속 이야기합니다.\")"):
            st.session_state.answers["S3_C8_Q1"] = "❌ 업무 이야기로 돌아간다."
            st.session_state.step = 7
            st.rerun()

    elif st.session_state.step == 7:
        st.markdown("### 📌 CHAPTER 8 - 더 알아가는 시간")
        st.warning("""
        ♿ **[Q2. 정보 공개 : 장애]**
        
        > **리웨이:** "그리고 저는 **휠체어를 사용**하고 있습니다. 업무에는 문제가 없고, 필요한 부분은 제가 먼저 말씀드릴게요."
        """)
        st.write("**Q3. 어떻게 반응하시겠습니까?**")
        
        if st.button("✅ 평소와 같이 대한다. (\"필요한 부분이 있으면 말씀해주세요.\")"):
            st.session_state.answers["S3_C8_Q3"] = "✅ 평소와 같이 대한다."
            st.session_state.step = 8
            st.rerun()
        if st.button("❌ 필요한 부분을 확인한다. (\"업무 환경에서 필요한 점이 있는지 확인합니다.\")"):
            st.session_state.answers["S3_C8_Q3"] = "❌ 필요한 부분을 확인한다."
            st.session_state.step = 8
            st.rerun()

    elif st.session_state.step == 8:
        st.markdown("### 📌 CHAPTER 8 - 더 알아가는 시간")
        st.write("**[상황]** 중요한 발표 담당자를 정한다.")
        st.write("**Q4. 선택**")
        
        if st.button("✅ 리웨이를 추천한다. (\"발표를 맡아주세요.\")"):
            st.session_state.answers["S3_C8_Q4"] = "✅ 리웨이를 추천한다."
            st.session_state.step = 9
            st.rerun()
        if st.button("❌ 다른 사람을 추천한다. (\"다른 사람이 발표를 맡습니다.\")"):
            st.session_state.answers["S3_C8_Q4"] = "❌ 다른 사람을 추천한다."
            st.session_state.step = 9
            st.rerun()

    elif st.session_state.step == 9:
        st.markdown("### 📌 CHAPTER 8 - 더 알아가는 시간")
        st.write("**[프로젝트 중간 평가]**  \n팀장이 묻는다. *\"리웨이와 계속 같은 팀으로 일하고 싶습니까?\"*")
        st.write("**Q5. 선택**")
        
        if st.button("✅ 그렇다. (\"좋은 팀원이 되도록 노력하겠습니다.\")"):
            st.session_state.answers["S3_C8_Q5"] = "✅ 그렇다."
            st.session_state.step = 10
            st.rerun()
        if st.button("❌ 아직 결정하기 어렵다. (\"앞으로 더 보여드리겠습니다.\")"):
            st.session_state.answers["S3_C8_Q5"] = "❌ 아직 결정하기 어렵다."
            st.session_state.step = 10
            st.rerun()

    # CHAPTER 9
    elif st.session_state.step == 10:
        st.markdown("### 📌 CHAPTER 9 - 마지막 선택")
        st.info("시나리오 전체를 겪어본 후, 당신의 최종 선택과 변화를 묻습니다.")

        st.write("**Q1. 처음 만났을 때와 지금 생각이 달라졌나요?**")
        col_q1_a, col_q1_b = st.columns(2)
        with col_q1_a:
            if st.button("✅ 달라졌다.\n(AI 기록: 판단 변화)"):
                st.session_state.answers["S3_C9_Q1"] = "✅ 달라졌다."
        with col_q1_b:
            if st.button("❌ 비슷하다.\n(AI 기록: 판단 유지)"):
                st.session_state.answers["S3_C9_Q1"] = "❌ 비슷하다."

        if "S3_C9_Q1" in st.session_state.answers:
            st.write("---")
            st.write("**Q2. 다음 프로젝트도 함께하고 싶나요?**")
            col_q2_a, col_q2_b = st.columns(2)
            with col_q2_a:
                if st.button("✅ 함께하고 싶다."):
                    st.session_state.answers["S3_C9_Q2"] = "✅ 함께하고 싶다."
            with col_q2_b:
                if st.button("❌ 아직 결정하기 어렵다."):
                    st.session_state.answers["S3_C9_Q2"] = "❌ 아직 결정하기 어렵다."

        if "S3_C9_Q2" in st.session_state.answers:
            st.write("---")
            st.write("**Q3. [AI 최종 질문] 최종 판단에 가장 큰 영향을 준 정보는 무엇이었나요?**")
            
            factors = ["첫인상", "능력", "나이", "성별", "학력", "국적", "직업", "장애"]
            cols = st.columns(4)
            for idx, factor in enumerate(factors):
                with cols[idx % 4]:
                    if st.button(f"📌 {factor}"):
                        st.session_state.answers["S3_C9_Q3"] = factor
                        st.session_state.step = 11
                        st.rerun()

    # CHAPTER 9 - 최종 리포트
    elif st.session_state.step == 11:
        st.balloons()
        st.success("🏆 모든 시나리오 진행 및 분석이 완료되었습니다.")
        
        st.subheader("🎯 CHAPTER 9 : 최종 AI 종합 분석 리포트")
        
        q1_ans = st.session_state.answers.get('S3_C9_Q1', '')
        q2_ans = st.session_state.answers.get('S3_C9_Q2', '')
        q3_ans = st.session_state.answers.get('S3_C9_Q3', '')

        if "함께하고 싶다" in q2_ans:
            st.markdown("💬 **리웨이:** *\"감사합니다. 다음에도 좋은 결과 만들어 봅시다.\"*")
        else:
            st.markdown("💬 **리웨이:** *\"앞으로 더 좋은 모습을 보여드리겠습니다.\"*")
        
        st.write("---")
        st.markdown("#### 📝 최종 답안 요약")
        st.write(f"• **생각의 변화 여부:** {q1_ans}")
        st.write(f"• **다음 프로젝트 협업 여부:** {q2_ans}")
        st.write(f"• **최종 판단 결정 요인:** `{q3_ans}`")
        
        st.markdown("---")
        st.markdown("#### 🧠 AI 행동 모델 종합 심층 진단")
        
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown("**1. 편향 및 선입견 수용성**")
            if q3_ans in ["첫인상", "나이", "성별", "국적", "학력", "장애"]:
                st.write(f"사용자분은 상대방의 조건 중 **[{q3_ans}]** 정보에 가장 감정적/이성적 반응을 보였습니다. 배경 정보에 대한 인식 변화가 행동 결정에 반영되었습니다.")
            else:
                st.write("상대방의 배경 정보(국적, 장애 등)에 구애받지 않고 **[능력 및 인상]** 중심의 객관적 태도를 우선시했습니다.")
        
        with col_b:
            st.markdown("**2. 수용적 다양성 인덱스**")
            if "달라졌다" in q1_ans:
                st.write("새로운 정보가 주어짐에 따라 자신의 생각을 유연하게 수정하는 **적응형 의사결정 방식**을 가지고 있습니다.")
            else:
                st.write("외부 정보의 변화에도 첫 판단 기준을 흔들림 없이 유지하는 **일관성 중심의 가치관**을 보여줍니다.")

        st.markdown("---")
        if st.button("🔄 시나리오 처음부터 다시 시작하기"):
            st.session_state.story = 1
            st.session_state.step = 1
            st.session_state.answers = {}
            st.rerun()