import streamlit as st
import pandas as pd
from openai import OpenAI
from dotenv import load_dotenv
import os
import hashlib

load_dotenv(override=True)

st.set_page_config(
    page_title="Most Important Variables",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&display=swap');

:root {
    --stone: #858F99;
    --deep: #39464D;
    --pink: #CF8EAC;
    --cookie: #B69B6D;
    --cream: #E9E8DA;
}

/* Gradientowe tło */
.stApp {
    background:
        radial-gradient(at 0% 0%, #858F9960, transparent 50%),
        radial-gradient(at 100% 0%, #CF8EAC45, transparent 45%),
        radial-gradient(at 100% 100%, #B69B6D60, transparent 50%),
        #E9E8DA;
    background-attachment: fixed;
}

/* Typografia */
html, body, .stApp, p, label, input, button,
h1, h2, h3, h4 {
    font-family: 'Inter', sans-serif !important;
    color: #39464D;
}

h1 {
    font-size: 44px !important;
    font-weight: 300 !important;
    letter-spacing: -2px;
}

h2, h3 {
    font-weight: 400 !important;
    letter-spacing: -0.5px;
}

/* Główny kontener */
.block-container {
    max-width: 1150px;
    padding-top: 4rem;
    padding-bottom: 4rem;
}

[data-testid="stHeader"] {
    background: transparent;
}

/* Karty metryk */
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #B69B6D90, #FFFFFF50);
    backdrop-filter: blur(20px);
    border: 1px solid #FFFFFF90;
    border-radius: 24px;
    padding: 24px;
    box-shadow: 0 12px 32px #39464D12;
    transition: transform 0.25s ease;
}

[data-testid="stHorizontalBlock"] > [data-testid="stColumn"]:nth-child(2) [data-testid="stMetric"] {
    background: linear-gradient(135deg, #CF8EAC90, #FFFFFF50);
}

[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
}

[data-testid="stMetricValue"] {
    font-size: 42px !important;
    font-weight: 300 !important;
    letter-spacing: -2px;
}

[data-testid="stMetricLabel"] p {
    font-size: 13px !important;
    letter-spacing: 1px;
    text-transform: uppercase;
}

/* Szklane panele */
[data-testid="stFileUploaderDropzone"],
[data-testid="stExpander"],
[data-testid="stDataFrame"],
[data-testid="stPlotlyChart"] {
    background: #FFFFFF35;
    backdrop-filter: blur(20px);
    border: 1px solid #FFFFFF80;
    border-radius: 22px;
    padding: 16px;
    box-shadow: 0 8px 30px #39464D0D;
}

/* Pole wgrywania pliku */
[data-testid="stFileUploaderDropzone"] {
    border: 1px dashed #858F99;
    padding: 28px;
}

/* Podgląd danych */
[data-testid="stExpander"] summary {
    background: transparent;
    border-radius: 16px;
}

/* Przyciski */
.stButton > button {
    background: linear-gradient(135deg, #39464D, #65747D) !important;
    color: #E9E8DA !important;
    border: 1px solid #FFFFFF40 !important;
    border-radius: 16px;
    padding: 16px 28px;
    width: 100%;
    box-shadow: 0 8px 20px #39464D25;
    transition: all 0.25s ease;
}

.stButton > button p {
    color: #E9E8DA !important;
    font-weight: 500 !important;
}

.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 12px 28px #39464D40;
}

/* Pola wyboru */
[data-baseweb="select"] > div {
    background: #FFFFFF45 !important;
    border: 1px solid #FFFFFF90 !important;
    border-radius: 14px !important;
}

/* Neutralne komunikaty */
[data-testid="stAlert"] [data-baseweb="notification"]:is([kind="info"], [kind="positive"]),
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentInfo"]),
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentSuccess"]) {
    background: #BFCED480 !important;
    border: 1px solid #FFFFFF80 !important;
    border-radius: 16px !important;
    backdrop-filter: blur(12px);
}

[data-testid="stAlertContentInfo"] p,
[data-testid="stAlertContentSuccess"] p {
    color: #39464D !important;
    font-size: 14px !important;
}

/* Sekcja AI */
[data-testid="stHeading"]:has(h3[id*="interpretacja"]) {
    background: linear-gradient(135deg, #CF8EAC80, #FFFFFF40);
    border: 1px solid #FFFFFF80;
    padding: 20px;
    border-radius: 20px;
}

/* Linie oddzielające sekcje */
hr {
    border-color: #39464D20 !important;
}

</style>
""", unsafe_allow_html=True)

if "analysis_results" not in st.session_state:
    st.session_state.analysis_results = None

if "analysis_key" not in st.session_state:
    st.session_state.analysis_key = None

st.title("Most Important Variables")
st.markdown("Odkryj, które zmienne mają największe znaczenie dla przewidywanego wyniku.")

uploaded_file = st.file_uploader(
    "Wgraj plik CSV",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    col1, col2 = st.columns(2)

    col1.metric("Liczba rekordów", df.shape[0])
    col2.metric("Liczba zmiennych", df.shape[1])
    if len(df) > 5000:
        st.info(
            "Ze względu na wydajność aplikacji model jest trenowany "
            "na losowej próbce maksymalnie 5000 rekordów."
        )

    with st.expander("Podgląd danych"):
        st.dataframe(df.head(10))

    target = st.selectbox(
        "Wybierz zmienną docelową (target)",
        df.columns
    )

    current_key = (
        hashlib.sha256(uploaded_file.getvalue()).hexdigest(),
        target
    )

    if st.session_state.analysis_key != current_key:
        st.session_state.analysis_results = None
        st.session_state.analysis_key = current_key

    if pd.api.types.is_numeric_dtype(df[target]) and df[target].nunique() > 20:
        problem_type = "regression"
        st.success("Wykryty rodzaj problemu: Regresja")
    else:
        problem_type = "classification"
        st.success("Wykryty rodzaj problemu: Klasyfikacja")

    st.divider()

    st.subheader("Trenowanie modelu")

    if st.button("Znajdź najlepszy model", type="primary"):

        with st.spinner("Trwa trenowanie i porównywanie modeli..."):

            model_df = df.dropna(subset=[target])

            if len(model_df) > 5000:
                model_df = model_df.sample(
                    n=5000, random_state=42
                )

            if problem_type == "regression":
                from pycaret.regression import RegressionExperiment

                experiment = RegressionExperiment()

                experiment.setup(
                    data=model_df,
                    target=target,
                    session_id=42,
                    fold=3,
                    n_jobs=1,
                    verbose=False
                )

                best_model = experiment.compare_models(
                    include=["lr", "dt", "rf"],
                    sort="MAE"
                )

            else:
                from pycaret.classification import ClassificationExperiment

                experiment = ClassificationExperiment()

                experiment.setup(
                    data=model_df,
                    target=target,
                    session_id=42,
                    fold=3,
                    n_jobs=1,
                    verbose=False
                )

                best_model = experiment.compare_models(
                    include=["lr", "dt", "rf"],
                    sort="F1"
                )

            results = experiment.pull()

            st.success("Trenowanie zakończone!")

            st.subheader("Porównanie modeli")
            st.dataframe(results)

            st.subheader("Najlepszy model")
            st.write(type(best_model).__name__)

            st.divider()
            st.subheader("Najważniejsze zmienne")

            from sklearn.inspection import permutation_importance
            import plotly.express as px

            pipeline = experiment.get_config("pipeline")

            X_test = experiment.get_config("X_test")
            y_test = experiment.get_config("y_test_transformed")

            X_test_transformed = pipeline.transform(X_test)

            importance = permutation_importance(
                best_model,
                X_test_transformed,
                y_test,
                scoring="neg_mean_absolute_error" if problem_type == "regression" else (
                    "f1" if df[target].nunique() == 2 else "f1_weighted"
                ),
                n_repeats=3,
                random_state=42
            )

            importance_df = pd.DataFrame({
                "Zmienna": X_test_transformed.columns,
                "Ważność": importance.importances_mean
            }).sort_values("Ważność", ascending=False)

            fig = px.bar(
                importance_df.head(15),
                x="Ważność",
                y="Zmienna",
                orientation="h",
                color="Ważność",
                color_continuous_scale=["#858F99", "#858F99"]
            )

            fig.update_layout(
                yaxis=dict(autorange="reversed"),
                coloraxis_showscale=False,
                xaxis_title="Wzrost MAE" if problem_type=="regression" else "Spadek F1",
                yaxis_title="Zmienna",
                paper_bgcolor="#E9E8DA",
                plot_bgcolor="#E9E8DA",
                font=dict(family="Inter", color="#39464D")
            )

            st.plotly_chart(fig, use_container_width=True)
            st.session_state.analysis_results = {
                "results": results,
                "best_model": type(best_model).__name__,
                "importance_df": importance_df,
                "fig": fig,
                "ai_description": None
            }

            st.divider()
            st.subheader("🤖 Interpretacja wyników przez AI")

            with st.spinner("AI analizuje wyniki..."):
                try:
                    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

                    response = client.chat.completions.create(
                        model="gpt-4o-mini",
                        messages=[
                            {
                                "role": "system",
                                                                "content": f"""
                                Zmienna docelowa: {target}
                                Rodzaj problemu: {problem_type}
                                Najlepszy model: {type(best_model).__name__}

                                Wyniki porównania modeli:
                                {results.to_string()}

                                Najważniejsze zmienne:
                                {importance_df.head(10).to_string(index=False)}

                                Wyjaśnij:
                                1. Które zmienne są najważniejsze?
                                2. Jak interpretować ich ważność?
                                3. Jak skuteczny jest najlepszy model?
                                4. Jakie są ograniczenia analizy?
                                5. Jakie praktyczne wnioski można wyciągnąć?

                                Niezrównoważenie klas omawiaj wyłącznie
                                w przypadku klasyfikacji.

                                W regresji ważność oznacza wzrost MAE
                                po losowym przemieszaniu wartości zmiennej.
                                W klasyfikacji oznacza spadek metryki F1
                                lub F1 weighted.

                                Ujemna ważność jest możliwa i oznacza,
                                że po przemieszaniu wartości zmiennej
                                jakość predykcji się poprawiła.

                                Znak ważności nie określa kierunku
                                wpływu zmiennej na wynik.

                                Nie utożsamiaj ważności zmiennych
                                z zależnością przyczynowo-skutkową.
                                Nie wyciągaj wniosków, których dane
                                nie potwierdzają.
                                W przypadku danych medycznych nie
                                formułuj zaleceń diagnostycznych
                                ani terapeutycznych.
                                """
                            }
                        ]
                    )

                    st.session_state.analysis_results["ai_description"] = response.choices[0].message.content

                    st.markdown(st.session_state.analysis_results["ai_description"])

                except Exception as e:
                    st.error(f"Błąd interpretacji AI: {e}")
    elif st.session_state.analysis_results is not None:

        saved = st.session_state.analysis_results

        st.success("Wyświetlam zapisane wyniki analizy.")

        st.subheader("Porównanie modeli")
        st.dataframe(saved["results"])

        st.subheader("Najlepszy model")
        st.write(saved["best_model"])

        st.divider()
        st.subheader("Najważniejsze zmienne")
        st.plotly_chart(saved["fig"], use_container_width=True)

        st.divider()
        st.subheader("🤖 Interpretacja wyników przez AI")

        if saved["ai_description"] is not None:
            st.markdown(saved["ai_description"])
        else:
            st.warning("Interpretacja AI jest niedostępna.")