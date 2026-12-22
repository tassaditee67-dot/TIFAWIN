
import streamlit as st
import io
import json
import re
from contextlib import redirect_stdout

from compiler.lexer import lexer
from compiler.parser import parse
from compiler.semantic import analyze
from compiler.interpreter import interpret


# ==================================
# CONFIGURATION
# ==================================

st.set_page_config(
    page_title="TIFAWIN",
    page_icon="ⵣ",
    layout="wide"
)


# ==================================
# STYLE
# ==================================

st.markdown("""
<style>
.main-title {
    text-align: center;
    font-size: 45px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: #888;
}
</style>
""", unsafe_allow_html=True)


# ==================================
# HEADER
# ==================================

st.markdown(
    '<div class="main-title">ⵣ TIFAWIN</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Mini Interactive Programming Language</div>',
    unsafe_allow_html=True
)

st.markdown("""
### Azul fell-akem! ❤️

Bienvenue dans **TIFAWIN**.

TIFAWIN est un mini langage de programmation interactif
basé sur la langue kabyle, les emojis et les expressions des émotions.
""")

st.divider()


# ==================================
# GENERATE PROGRAM
# ==================================

def create_program(isem, leɛmer, teɣzi, ussan, lḥal):

    isem = json.dumps(str(isem), ensure_ascii=False)

    return f'''
🚀

👤 isem = {isem}
🎂 leɛmer = {leɛmer}
📏 teɣzi = {teɣzi}
📅 ussan = {ussan}
💭 lḥal = {lḥal}

❓ lḥal == 😊
    🖨️ "Azul a Tassa! Ferḥeɣ yid-m!"
🔄 lḥal == 😢
    🖨️ "Ur tettḥezzin ara, ad yili lxir!"
🔄 lḥal == 😡
    🖨️ "Sber, ad yefru wayen yecban!"

❓ leɛmer >= 18
    🖨️ "Tessawḍeḍ ɣer temẓi n tmeɣri!"
🔄
    🖨️ "Mazal-ik d tameẓyant!"

🖨️ "Isem-im: " + isem
🖨️ "Leɛmer-im: " + leɛmer
🖨️ "Teɣzi: " + teɣzi
🖨️ "Ussan: " + ussan

🎁
    🖨️ "Ass-a d ass amaynut!"

🛑
'''


# ==================================
# EMOTION EFFECTS
# ==================================

def show_emotion(mood):

    if mood == "😊":

        st.success("😊 Lḥal: Ferḥan !")
        st.balloons()

    elif mood == "😢":

        st.info("😢 Lḥal: Ḥzin !")
        st.snow()

    elif mood == "😡":

        st.error("😡 Lḥal: Gronḍan !")

        st.markdown("""
        <div style="
            text-align:center;
            font-size:70px;
            animation: fire 0.6s infinite alternate;
        ">
            🔥🔥🔥
        </div>

        <style>
        @keyframes fire {
            from {
                transform: scale(1);
                opacity: 0.7;
            }
            to {
                transform: scale(1.3);
                opacity: 1;
            }
        }
        </style>
        """, unsafe_allow_html=True)


# ==================================
# USER INTERFACE
# ==================================

st.header("💻 TIFAWIN Interface")

mode = st.radio(
    "Choisir le mode d'utilisation :",
    ["Formulaire", "Code TIFAWIN"],
    horizontal=True
)

code = ""

if mode == "Formulaire":

    st.subheader("👤 Iḍrisen n useqdac")

    col1, col2 = st.columns(2)

    with col1:

        isem = st.text_input(
            "Isem (Nom) :",
            value="Tassa"
        )

        leɛmer = st.number_input(
            "Leɛmer (Âge) :",
            min_value=0,
            max_value=120,
            value=20
        )

    with col2:

        teɣzi = st.number_input(
            "Teɣzi (Taille) :",
            min_value=0.0,
            max_value=3.0,
            value=1.65,
            step=0.01
        )

        ussan = st.number_input(
            "Ussan (Jours) :",
            min_value=0,
            value=7
        )

    mood = st.selectbox(
        "💭 Lḥal (État d'esprit) :",
        ["😊", "😢", "😡"]
    )

    code = create_program(
        isem,
        leɛmer,
        teɣzi,
        ussan,
        mood
    )

else:

    st.subheader("✍️ Aru Tangalt TIFAWIN")

    default_code = create_program(
        "Tassa", 20, 1.65, 7, "😊"
    )

    code = st.text_area(
        "TIFAWIN Code :",
        value=default_code,
        height=400
    )


# ==================================
# SOURCE CODE
# ==================================

with st.expander("📄 Voir le code TIFAWIN"):

    st.code(code, language="text")

st.download_button(
    label="📥 Télécharger le code",
    data=code,
    file_name="programme_tifawin.txt",
    mime="text/plain"
)


# ==================================
# COMPILATION
# ==================================

st.divider()

st.header("⚙️ Compilation")

if st.button(
    "🚀 Exécuter TIFAWIN",
    type="primary",
    use_container_width=True
):

    execution = {
        "success": False,
        "stage": "",
        "tokens": None,
        "tree": None,
        "symbols": None,
        "semantic_logs": "",
        "output": "",
        "error": ""
    }

    stage = "Analyse lexicale"

    try:

        if not code.strip():
            raise ValueError("Le programme est vide.")

        if mode == "Formulaire" and not isem.strip():
            raise ValueError("Le nom ne peut pas être vide.")

        # 1. LEXICAL ANALYSIS

        tokens = lexer(code)
        execution["tokens"] = tokens

        # 2. SYNTAX ANALYSIS

        stage = "Analyse syntaxique"

        tree = parse(tokens)
        execution["tree"] = tree

        # 3. SEMANTIC ANALYSIS

        stage = "Analyse sémantique"

        semantic_logs = io.StringIO()

        with redirect_stdout(semantic_logs):
            symbols = analyze(tree)

        execution["symbols"] = symbols
        execution["semantic_logs"] = semantic_logs.getvalue()

        # 4. INTERPRETER

        stage = "Interprétation"

        output = io.StringIO()

        with redirect_stdout(output):
            interpret(tree)

        execution["output"] = output.getvalue()
        execution["success"] = True

    except Exception as error:

        execution["stage"] = stage
        execution["error"] = (
            f"{type(error).__name__}: {error}"
        )

    st.session_state["execution"] = execution


# ==================================
# DISPLAY RESULTS
# ==================================

if "execution" in st.session_state:

    execution = st.session_state["execution"]

    tab1, tab2, tab3 = st.tabs([
        "📊 Compilation",
        "🔍 Détails",
        "🖨️ Résultat"
    ])

    with tab1:

        st.subheader("Étapes de compilation")

        stages = [
            "Analyse lexicale",
            "Analyse syntaxique",
            "Analyse sémantique",
            "Interprétation"
        ]

        if execution["success"]:

            for item in stages:
                st.success(f"✅ {item} : OK")

            # DETECT EMOTION

            match = re.search(
                r"💭\s*lḥal\s*=\s*(😊|😢|😡)",
                code
            )

            if match:
                detected_mood = match.group(1)
                show_emotion(detected_mood)

        else:

            failed_stage = execution["stage"]

            for item in stages:

                if item == failed_stage:
                    st.error(f"❌ {item} : ÉCHEC")
                    break

                st.success(f"✅ {item} : OK")

            st.error("Erreur détectée :")
            st.code(execution["error"])

    with tab2:

        st.subheader("🔍 Analyse détaillée")

        if execution["tokens"] is not None:

            with st.expander("Tokens"):

                for token in execution["tokens"]:

                    st.write({
                        "Type": getattr(token, "type", ""),
                        "Value": getattr(token, "value", ""),
                        "Line": getattr(token, "line", "")
                    })

        if execution["tree"] is not None:

            with st.expander("🌳 Arbre syntaxique (AST)"):

                st.write(execution["tree"])

        if execution["symbols"] is not None or execution["semantic_logs"]:

            with st.expander("📚 Analyse sémantique"):

                if execution["semantic_logs"]:
                    st.text(execution["semantic_logs"])

                if execution["symbols"] is not None:
                    st.write("Table des symboles :")
                    st.write(execution["symbols"])

    with tab3:

        st.subheader("🖨️ Résultat du programme")

        if execution["success"]:

            if execution["output"].strip():

                st.code(
                    execution["output"],
                    language="text"
                )

            else:

                st.info(
                    "Le programme a été exécuté sans sortie."
                )

        else:

            st.warning(
                "Le programme n'a pas été exécuté complètement."
            )


# ==================================
# FOOTER
# ==================================

st.divider()

st.markdown("""
<div style="text-align:center">

<h3>ⵣ TIFAWIN</h3>

<p>Kabyle + Emoji Programming Language</p>

<p>Azul fell-awen ❤️</p>

</div>
""", unsafe_allow_html=True)
          