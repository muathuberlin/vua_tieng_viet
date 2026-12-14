import streamlit as st

st.set_page_config(
    page_title="Đấu trường Tiếng Việt",
    page_icon="🧩",
    layout="centered"
)
question1 = [
    {
        "hoi": "Đ / o / n / á / t / n / ệ / i",
        "answer": "điện toán"
    },
    {
        "hoi": "n / h / p / h / í / t / é / P",
        "answer": "phép tính"
    },
    {
        "hoi": "c / h / ạ / m / i / V",
        "answer": "vi mạch"
    },
    {
        "hoi": "c / h / ự / T / h / t / i",
        "answer": "thực thi"
    },
    {
        "hoi": "H / g / n / u / ă / ệ / n / i",
        "answer": "hiệu năng"
    },
    {
        "hoi": "p / c / u / ậ / T / y / r",
        "answer": "truy cập"
    }
]

question2 = [
    {
        "hoi": "cây / dậy / Tỉnh / gốc / ôm",
        "answer": "Tỉnh dậy ôm gốc cây"
    },
    {
        "hoi": "Nhiều! / nhân / Số / của / Tôi: / thù",
        "answer": "Tôi: thù nhân của Số Nhiều!"
    },
    {
        "hoi": "yêu / ảo / cũng / Mến / êm / đêm / ảnh",
        "answer": "Mến yêu ảo ảnh cũng êm đềm"
    },
    {
        "hoi": "học / chợ / Đâu / lớp / hoa / biết / quanh",
        "answer": "Đâu biết chợ hoa quanh lớp học"
    },
    {
        "hoi": "chim / Thực / có / cho / cả / mình / không / tình / gì",
        "answer": "Thực tình mình không có gì cho chim cả"
    },
    {
        "hoi": "năm / mất / Suốt / chân / cái / quanh / lông / nào",
        "answer": "Suốt quanh năm nào mất cái lông chân"
    }
]

question3 = [
    {
        "hoi": "Chữ cái đầu: Q\nGợi ý: Vượt qua một giới hạn quy định hoặc một điểm làm mốc.",
        "answer": "Quá"
    },
    {
        "hoi": "Chữ cái đầu: T\nGợi ý: Động từ; làm như thật, hoặc chỉ dùng một ít hay trong thời gian ngắn.",
        "answer": "Thử"
    },
    {
        "hoi": "Chữ cái đầu: M\nGợi ý: Động từ; chuyển thành mã để truyền, xử lí hoặc lưu trữ tin.",
        "answer": "Mã hóa"
    },
    {
        "hoi": "Chữ cái đầu: S\nGợi ý: Danh từ; tình hình cụ thể của sự việc đã xảy ra.",
        "answer": "Sự thể"
    }
]

if 'start' not in st.session_state :
    st.session_state.start = False 

if not st.session_state.start :
    st.title("Vua Tiếng Việt")
    if st.button("play", type = "primary"):
        st.session_state.start = True 
        st.rerun()

if 'index' not in st.session_state :
    st.session_state.index = 0

if 'corectly' not in st.session_state :
    st.session_state.corectly = False

if "round_index" not in st.session_state:
    st.session_state.round_index = 0

if "finished" not in st.session_state:
    st.session_state.finished = False

rounds = [
    {
        "title": "VÒNG 1 — XẾP CHỮ",
        "instruction": "Sắp xếp các chữ thành từ có nghĩa.",
        "questions": question1
    },
    {
        "title": "VÒNG 2 — GHÉP TỪ THÀNH CÂU",
        "instruction": "Sắp xếp các từ thành câu có nghĩa.",
        "questions": question2
    },
    {
        "title": "VÒNG 3 — ĐOÁN TỪ",
        "instruction": "Dựa vào chữ cái đầu và gợi ý để đoán từ.",
        "questions": question3
    }
] 
current_round = rounds[st.session_state.round_index]
current_question = current_round['questions']
if st.session_state.start:
    if st.session_state.finished :
        st.success("Bạn đã trở thành vua tiếng Việt!")
    else :
       

        st.divider()
        st.subheader(current_round["title"])
        st.write(current_round["instruction"])
        st.caption(
            f"Câu {st.session_state.index + 1} / {len(current_question)}"
        )
        st.info(current_question[st.session_state.index]["hoi"])

        answer = st.text_input("Nhập đáp án của bạn vào ô bên dưới(nhớ nhập đầy đủ dấu câu nhé)", key = f'answer_{st.session_state.round_index}_{st.session_state.index}')
        
        if not st.session_state.corectly :
            if st.button('xác nhận'):
                expected = current_question[st.session_state.index]['answer']
                if answer.strip().lower() == expected.strip().lower() :
                    st.session_state.corectly = True 
                else :
                    st.error('Sai rồi, hãy thử lại nhé!')

        if st.session_state.corectly :
            st.success('Chính xác!')
            
            if st.button('câu tiếp theo'):
                if st.session_state.index < len(current_question) - 1 :
                    st.session_state.index += 1 

                elif st.session_state.round_index < len(rounds) - 1 :
                    st.session_state.round_index += 1 
                    st.session_state.index = 0

                else :
                    st.session_state.finished = True

                st.session_state.corectly = False
                st.rerun()         