import gradio as gr
from chatbot import get_match_info, data


# ============================================================
# FAQ RESPONSE
# ============================================================

def get_answer(question):

    try:
        result = get_match_info(question)

        answer = result["answer"]
        score = float(result["score"])
        index = result["index"]

        # Matched FAQ
        if index is not None and index >= 0:
            matched_question = str(
                data.iloc[index]["question"]
            )
        else:
            matched_question = "No suitable FAQ found."

        confidence = score * 100

        # Confidence status
        if score >= 0.70:
            status = "🟢 High confidence"
        elif score >= 0.50:
            status = "🟡 Medium confidence"
        elif score >= 0.30:
            status = "🟠 Low confidence"
        else:
            status = "🔴 Very low confidence"

        response = f"""
{answer}

---

🎯 **Match Confidence:** {confidence:.2f}%  
{status}

📌 **Matched FAQ:**  
{matched_question}
"""

        return response

    except Exception as e:

        print("Error:", e)

        return (
            "Sorry, I couldn't process your question.\n\n"
            "Please try asking your question in a different way."
        )


# ============================================================
# CHAT RESPONSE
# ============================================================

def respond(message, history):

    if not message or not message.strip():
        return history or [], ""

    message = message.strip()

    try:

        result = get_match_info(message)

        answer = result["answer"]

        confidence = result["confidence"]

        confidence_text = (
            f"\n\n🎯 **Match Confidence: "
            f"{confidence * 100:.2f}%**"
        )

        answer = answer + confidence_text

    except Exception as e:

        print("CHATBOT ERROR:")
        print(e)

        answer = (
            "Sorry, I couldn't process your question.\n\n"
            "Please try again."
        )

    if history is None:
        history = []

    history.append({
        "role": "user",
        "content": message
    })

    history.append({
        "role": "assistant",
        "content": answer
    })

    return history, ""

# ============================================================
# CLEAR CHAT
# ============================================================

def clear_chat():
    return []


# ============================================================
# SUGGESTION
# ============================================================
def ask_suggestion(question, history):

    if history is None:
        history = []

    try:

        result = get_match_info(question)

        answer = result["answer"]

        confidence = result["confidence"]

        answer = (
            answer
            + f"\n\n🎯 **Match Confidence: "
            f"{confidence * 100:.2f}%**"
        )

    except Exception as e:

        print("SUGGESTION ERROR:")
        print(e)

        answer = (
            "Sorry, I couldn't process your question."
        )

    history.append({
        "role": "user",
        "content": question
    })

    history.append({
        "role": "assistant",
        "content": answer
    })

    return history

# ============================================================
# CSS
# ============================================================

css = """

/* ============================================================
   GLOBAL
============================================================ */

body {
    margin: 0 !important;
    background: #ffffff !important;
}

.gradio-container {
    max-width: 100% !important;
    padding: 0 !important;
}


/* ============================================================
   SIDEBAR
============================================================ */

#sidebar {
    background: #f7f7f8 !important;
    border-right: 1px solid #e5e5e5 !important;
    min-height: 100vh !important;
    padding: 18px 12px !important;
}


/* ============================================================
   LOGO
============================================================ */

.logo {
    display: flex;
    align-items: center;
    gap: 11px;
    padding: 10px;
    margin-bottom: 18px;
}

.logo-icon {
    width: 43px;
    height: 43px;

    border-radius: 13px;

    background: linear-gradient(
        135deg,
        #6366f1,
        #8b5cf6
    );

    display: flex;
    align-items: center;
    justify-content: center;

    color: white;

    font-size: 21px;

    box-shadow:
        0 5px 15px
        rgba(99, 102, 241, 0.25);
}

.logo-text {
    font-size: 17px;
    font-weight: 700;
    color: #202123;
}


/* ============================================================
   NEW CHAT
============================================================ */

#new-chat {
    width: 100% !important;

    min-height: 43px !important;

    border-radius: 11px !important;

    border: 1px solid #dddddd !important;

    background: #ffffff !important;

    color: #333333 !important;

    font-weight: 600 !important;

    box-shadow: none !important;
}

#new-chat:hover {
    background: #eeeeff !important;

    border-color: #6366f1 !important;

    color: #4f46e5 !important;
}


/* ============================================================
   MENU TITLE
============================================================ */

.menu-title {
    font-size: 10px;

    color: #999999;

    font-weight: 700;

    letter-spacing: 0.7px;

    margin: 25px 10px 8px;

    text-transform: uppercase;
}


/* ============================================================
   SIDEBAR BUTTON
============================================================ */

.side-button {
    width: 100% !important;

    border: none !important;

    background: transparent !important;

    color: #555555 !important;

    text-align: left !important;

    border-radius: 9px !important;

    padding: 10px 12px !important;

    margin-bottom: 2px !important;

    font-size: 13px !important;

    box-shadow: none !important;

    transition: 0.2s ease !important;
}

.side-button:hover {
    background: #eeeeff !important;

    color: #4f46e5 !important;

    transform: translateX(2px);
}


/* ============================================================
   HEADER
============================================================ */

#header {
    height: 62px;

    border-bottom: 1px solid #eeeeee;

    padding: 0 28px;

    display: flex;

    align-items: center;

    justify-content: space-between;

    background: rgba(255,255,255,0.96);
}

.header-left {
    display: flex;

    align-items: center;

    gap: 10px;
}

.header-title {
    font-size: 16px;

    font-weight: 700;

    color: #202123;
}

.header-subtitle {
    font-size: 11px;

    color: #999999;
}

.online {
    color: #22c55e;

    font-size: 12px;

    font-weight: 600;
}


/* ============================================================
   WELCOME
============================================================ */

#welcome {
    text-align: center;

    padding: 38px 20px 12px;
}

.welcome-icon {
    width: 70px;

    height: 70px;

    margin: auto;

    border-radius: 22px;

    background: linear-gradient(
        135deg,
        #6366f1,
        #8b5cf6
    );

    display: flex;

    align-items: center;

    justify-content: center;

    color: white;

    font-size: 32px;

    box-shadow:
        0 12px 30px
        rgba(99, 102, 241, 0.25);
}

.welcome-title {
    font-size: 30px;

    font-weight: 750;

    margin-top: 17px;

    color: #202123;

    letter-spacing: -0.5px;
}

.welcome-description {
    color: #777777;

    font-size: 14px;

    margin-top: 7px;
}


/* ============================================================
   SUGGESTIONS
============================================================ */

#suggestions {
    max-width: 900px !important;

    margin: 20px auto !important;

    padding: 0 18px !important;
}

.suggestion-btn {
    min-height: 76px !important;

    background: #ffffff !important;

    border: 1px solid #e6e6e6 !important;

    border-radius: 14px !important;

    text-align: left !important;

    color: #202123 !important;

    box-shadow:
        0 2px 8px
        rgba(0,0,0,0.03) !important;

    transition: 0.2s ease !important;
}

.suggestion-btn:hover {
    background: #fafaff !important;

    border-color: #6366f1 !important;

    transform: translateY(-2px);

    box-shadow:
        0 7px 18px
        rgba(99,102,241,0.10) !important;
}


/* ============================================================
   CHAT
============================================================ */

#chatbot {
    max-width: 920px !important;

    margin: auto !important;

    height: 390px !important;

    overflow-y: auto !important;

    padding: 12px 22px !important;

    border-radius: 14px !important;
}


/* ============================================================
   CHAT MESSAGE AREA
============================================================ */

#chatbot .message {
    font-size: 14px !important;

    line-height: 1.6 !important;
}


/* ============================================================
   INPUT AREA
============================================================ */

#input-area {
    max-width: 920px !important;

    margin: auto !important;

    padding: 12px 18px 6px !important;

    position: relative !important;

    z-index: 9999 !important;
}


/* ============================================================
   MESSAGE BOX
============================================================ */

#message-box {
    pointer-events: auto !important;

    position: relative !important;

    z-index: 10000 !important;
}

#message-box textarea {
    pointer-events: auto !important;

    cursor: text !important;

    position: relative !important;

    z-index: 10001 !important;

    border-radius: 17px !important;

    border: 1px solid #d8d8d8 !important;

    background: #ffffff !important;

    color: #222222 !important;

    font-size: 15px !important;

    padding: 14px 16px !important;

    box-shadow:
        0 3px 15px
        rgba(0,0,0,0.06) !important;

    transition: 0.2s ease !important;
}

#message-box textarea:focus {
    border-color: #6366f1 !important;

    box-shadow:
        0 0 0 3px
        rgba(99,102,241,0.12),
        0 4px 18px
        rgba(0,0,0,0.06) !important;
}


/* ============================================================
   SEND
============================================================ */

#send-button {
    pointer-events: auto !important;

    position: relative !important;

    z-index: 10001 !important;

    background: linear-gradient(
        135deg,
        #6366f1,
        #7c3aed
    ) !important;

    color: white !important;

    border-radius: 14px !important;

    min-width: 56px !important;

    min-height: 52px !important;

    font-size: 18px !important;

    border: none !important;

    box-shadow:
        0 6px 15px
        rgba(99,102,241,0.25) !important;

    transition: 0.2s ease !important;
}

#send-button:hover {
    transform: translateY(-1px);

    box-shadow:
        0 8px 20px
        rgba(99,102,241,0.30) !important;
}


/* ============================================================
   FOOTER
============================================================ */

.footer {
    text-align: center;

    color: #a0a0a0;

    font-size: 10px;

    padding: 7px;
}


/* ============================================================
   MOBILE
============================================================ */

@media (max-width: 700px) {

    #sidebar {
        display: none !important;
    }

    #suggestions {
        display: none !important;
    }

    #header {
        padding: 0 15px;
    }

    #chatbot {
        height: 430px !important;

        padding: 5px !important;
    }

    .welcome-title {
        font-size: 24px;
    }

    .welcome-description {
        font-size: 13px;
    }

    #input-area {
        padding: 8px !important;
    }

    #send-button {
        min-width: 48px !important;
    }
}

"""


# ============================================================
# APPLICATION
# ============================================================

with gr.Blocks(
    title="FAQ AI Assistant"
) as demo:

    with gr.Row():

        # ====================================================
        # SIDEBAR
        # ====================================================

        with gr.Column(
            elem_id="sidebar",
            scale=0,
            min_width=240
        ):

            # LOGO

            gr.HTML("""
                <div class="logo">

                    <div class="logo-icon">
                        🤖
                    </div>

                    <div class="logo-text">
                        FAQ AI Assistant
                    </div>

                </div>
            """)


            # NEW CHAT

            new_chat = gr.Button(
                "＋  New Chat",
                elem_id="new-chat"
            )


            # =================================================
            # FAQ CATEGORIES
            # =================================================

            gr.HTML("""
                <div class="menu-title">
                    FAQ CATEGORIES
                </div>
            """)


            admission_side = gr.Button(
                "🎓  Admissions",
                elem_classes="side-button"
            )

            courses_side = gr.Button(
                "📚  Courses",
                elem_classes="side-button"
            )

            fees_side = gr.Button(
                "💰  Fees",
                elem_classes="side-button"
            )

            placement_side = gr.Button(
                "💼  Placements",
                elem_classes="side-button"
            )

            exam_side = gr.Button(
                "📝  Examinations",
                elem_classes="side-button"
            )

            hostel_side = gr.Button(
                "🏠  Hostel",
                elem_classes="side-button"
            )


            # =================================================
            # AI TECHNOLOGY
            # =================================================

            gr.HTML("""
                <div class="menu-title">
                    AI TECHNOLOGY
                </div>
            """)


            nlp_side = gr.Button(
                "🧠  NLP",
                elem_classes="side-button"
            )

            tfidf_side = gr.Button(
                "📊  TF-IDF",
                elem_classes="side-button"
            )

            cosine_side = gr.Button(
                "🔍  Cosine Similarity",
                elem_classes="side-button"
            )


        # ====================================================
        # MAIN
        # ====================================================

        with gr.Column(scale=1):

            # HEADER

            gr.HTML("""
                <div id="header">

                    <div class="header-left">

                        <div class="header-title">
                            FAQ Assistant
                        </div>

                        <div class="header-subtitle">
                            AI-powered FAQ system
                        </div>

                    </div>

                    <div class="online">
                        ● Online
                    </div>

                </div>
            """)


            # WELCOME

            gr.HTML("""
                <div id="welcome">

                    <div class="welcome-icon">
                        ✨
                    </div>

                    <div class="welcome-title">
                        How can I help you?
                    </div>

                    <div class="welcome-description">
                        Ask questions about admissions,
                        courses, fees, placements and more.
                    </div>

                </div>
            """)


            # =================================================
            # SUGGESTIONS
            # =================================================

            with gr.Row(
                elem_id="suggestions"
            ):

                admission_btn = gr.Button(
                    "🎓 Admissions\nHow can I apply for admission?",
                    elem_classes="suggestion-btn"
                )

                courses_btn = gr.Button(
                    "📚 Courses\nWhat courses are offered?",
                    elem_classes="suggestion-btn"
                )

                placement_btn = gr.Button(
                    "💼 Placements\nIs placement assistance available?",
                    elem_classes="suggestion-btn"
                )


            # =================================================
            # CHATBOT
            # =================================================

            chatbot = gr.Chatbot(
                elem_id="chatbot",
                show_label=False
            )


            # =================================================
            # INPUT
            # =================================================

            with gr.Row(
                elem_id="input-area"
            ):

                message = gr.Textbox(
                    placeholder="Message FAQ AI Assistant...",

                    show_label=False,

                    lines=1,

                    max_lines=5,

                    interactive=True,

                    autofocus=True,

                    elem_id="message-box",

                    scale=8
                )

                send = gr.Button(
                    "➤",

                    elem_id="send-button",

                    scale=1
                )


            # FOOTER

            gr.HTML("""
                <div class="footer">

                    FAQ AI Assistant •
                    NLP •
                    TF-IDF •
                    Cosine Similarity

                </div>
            """)


    # ========================================================
    # CHAT EVENTS
    # ========================================================

    message.submit(
        respond,

        inputs=[
            message,
            chatbot
        ],

        outputs=[
            chatbot,
            message
        ]
    )


    send.click(
        respond,

        inputs=[
            message,
            chatbot
        ],

        outputs=[
            chatbot,
            message
        ]
    )


    # ========================================================
    # NEW CHAT
    # ========================================================

    new_chat.click(
        clear_chat,

        outputs=chatbot
    )


    # ========================================================
    # TOP SUGGESTIONS
    # ========================================================

    admission_btn.click(
        lambda history:
            ask_suggestion(
                "How can I apply for admission?",
                history
            ),

        inputs=chatbot,

        outputs=chatbot
    )


    courses_btn.click(
        lambda history:
            ask_suggestion(
                "What courses are offered?",
                history
            ),

        inputs=chatbot,

        outputs=chatbot
    )


    placement_btn.click(
        lambda history:
            ask_suggestion(
                "Is placement assistance available?",
                history
            ),

        inputs=chatbot,

        outputs=chatbot
    )


    # ========================================================
    # SIDEBAR FAQ
    # ========================================================

    admission_side.click(
        lambda history:
            ask_suggestion(
                "How can I apply for admission?",
                history
            ),

        inputs=chatbot,

        outputs=chatbot
    )


    courses_side.click(
        lambda history:
            ask_suggestion(
                "What courses are offered?",
                history
            ),

        inputs=chatbot,

        outputs=chatbot
    )


    fees_side.click(
        lambda history:
            ask_suggestion(
                "What are the course fees?",
                history
            ),

        inputs=chatbot,

        outputs=chatbot
    )


    placement_side.click(
        lambda history:
            ask_suggestion(
                "Is placement assistance available?",
                history
            ),

        inputs=chatbot,

        outputs=chatbot
    )


    exam_side.click(
        lambda history:
            ask_suggestion(
                "What information is available about examinations?",
                history
            ),

        inputs=chatbot,

        outputs=chatbot
    )


    hostel_side.click(
        lambda history:
            ask_suggestion(
                "Is hostel accommodation available?",
                history
            ),

        inputs=chatbot,

        outputs=chatbot
    )


    # ========================================================
    # AI TECHNOLOGY
    # ========================================================

    nlp_side.click(
        lambda history:
            ask_suggestion(
                "What is Natural Language Processing?",
                history
            ),

        inputs=chatbot,

        outputs=chatbot
    )


    tfidf_side.click(
        lambda history:
            ask_suggestion(
                "What is TF-IDF?",
                history
            ),

        inputs=chatbot,

        outputs=chatbot
    )


    cosine_side.click(
        lambda history:
            ask_suggestion(
                "What is cosine similarity?",
                history
            ),

        inputs=chatbot,

        outputs=chatbot
    )


# ============================================================
# LAUNCH
# ============================================================

if __name__ == "__main__":

    demo.launch(
        css=css
    )