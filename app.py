import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

st.set_page_config(page_title="NeuroScore | Perfil Neuropsicológico", layout="wide")
st.title("🧠 NeuroScore | Perfil Neuropsicológico")
st.markdown("---")

@st.cache_data
def procesar_baremos_excel(file_path):
    try:
        # Leer hojas simulando el script de R
        xls = pd.ExcelFile(file_path)
        
        def leer_normas(sheet_name, valor_name):
            df_raw = pd.read_excel(xls, sheet_name=sheet_name, header=None)
            fila_test = df_raw.iloc[1].ffill().astype(str).str.strip().tolist()
            fila_var = df_raw.iloc[2].astype(str).str.strip().tolist()
            datos = df_raw.iloc[3:].copy()
            
            bloques = []
            for j, var in enumerate(fila_var):
                if var == "EDAD":
                    col_edad = j
                    k = j + 1
                    while k < len(fila_var) and fila_var[k] != "EDAD":
                        k += 1
                    
                    cols_pruebas = list(range(col_edad + 1, k))
                    for col_p in cols_pruebas:
                        if col_p < len(fila_var) and pd.notna(fila_var[col_p]) and fila_var[col_p] != "nan":
                            prueba_name = fila_var[col_p]
                            test_name = fila_test[col_p]
                            
                            bloque = datos[[datos.columns[col_edad], datos.columns[col_p]]].copy()
                            bloque.columns = ['edad', valor_name]
                            bloque['test'] = test_name
                            bloque['prueba'] = prueba_name
                            bloques.append(bloque)
            
            df_final = pd.concat(bloques, ignore_index=True)
            df_final['edad'] = pd.to_numeric(df_final['edad'], errors='coerce')
            df_final[valor_name] = pd.to_numeric(df_final[valor_name], errors='coerce')
            return df_final.dropna(subset=['edad', valor_name])

        promedios = leer_normas("Tablas Promedio", "media")
        desvios = leer_normas("Tablas SD", "sd")
        
        # Combinar dataframes (Equivalente al left_join de R)
        normas = pd.merge(promedios, desvios, on=['test', 'edad', 'prueba'], how='left')
        normas = normas[(normas['media'].notna()) & (normas['sd'] > 0)].sort_values(by=['test', 'edad', 'prueba'])
        return normas
    except Exception as e:
        st.error(f"Error al procesar el archivo Excel: {e}")
        return None

# Intentar cargar el archivo (Asegúrate de que 'perfil_neuro.xlsx' esté subido en tu GitHub)
normas = procesar_baremos_excel("perfil_neuro.xlsx")

if normas is not None:
    # 1. BARRA LATERAL (ENTRADAS DINÁMICAS)
    st.sidebar.header("📋 Datos de Evaluación")
    
    tests_disponibles = sorted(normas['test'].unique())
    test_elegido = st.sidebar.selectbox("Prueba / Instrumento:", tests_disponibles)
    
    df_test = normas[normas['test'] == test_elegido]
    edades_disponibles = sorted(df_test['edad'].unique().astype(int))
    edad_elegida = st.sidebar.selectbox("Edad:", edades_disponibles)
    
    st.sidebar.markdown("---")
    st.sidebar.subheader("📥 Puntajes Brutos")
    
    # Filtrar pruebas disponibles para construir el formulario dinámico
    df_inputs = df_test[df_test['edad'] == edad_elegida]
    pruebas_disponibles = df_inputs['prueba'].unique()
    
    puntajes_brutos = {}
    for prueba in pruebas_disponibles:
        puntajes_brutos[prueba] = st.sidebar.number_input(f"{prueba}:", value=0.0, step=1.0)
    
    calcular = st.sidebar.button("Calcular Perfil", type="primary")
    
    # 2. SECCIÓN PRINCIPAL DE RESULTADOS
    if calcular or puntajes_brutos:
        resultados = []
        for prueba in pruebas_disponibles:
            row = df_inputs[df_inputs['prueba'] == prueba].iloc[0]
            pb = puntajes_brutos[prueba]
            media = row['media']
            sd = row['sd']
            
            # Cálculo de Z
            z = (pb - media) / sd if sd > 0 else 0.0
            
            # Interpretación clínica (Equivalente al case_when de R)
            if z <= -2: interp = "Muy bajo"
            elif z <= -1: interp = "Bajo promedio"
            elif z < 1: interp = "Promedio"
            elif z < 2: interp = "Sobre promedio"
            else: interp = "Muy alto"
            
            resultados.append({
                "Prueba": prueba, "Puntaje Bruto": pb, 
                "Media": round(media, 2), "SD": round(sd, 2), 
                "Z": round(z, 2), "Interpretación": interp
            })
            
        df_res = pd.DataFrame(resultados)
        
        # Diseño de columnas en pantalla
        col_tab, col_graf = st.columns([1, 1])
        
        with col_tab:
            st.subheader("📊 Resultados Analíticos")
            st.dataframe(df_res, use_container_width=True, hide_index=True)
            
        with col_graf:
            st.subheader("📈 Perfil de Puntuaciones Z")
            
            fig = go.Figure()
            # Líneas base de referencia clínica
            fig.add_hline(y=0, line_dash="dash", line_color="gray")
            fig.add_hline(y=-1, line_dash="dot", line_color="orange")
            fig.add_hline(y=-2, line_dash="dot", line_color="red")
            
            # Línea de perfil (Equivalente al ggplot de R)
            fig.add_trace(go.Scatter(
                x=df_res["Prueba"], y=df_res["Z"],
                mode='lines+markers',
                line=dict(color='#2b6cb0', width=3),
                marker=dict(size=10, color='#1a365d')
            ))
            
            fig.update_layout(
                yaxis=dict(range=[-4, 4], title="Puntuación Z"),
                margin=dict(l=20, r=20, t=40, b=20),
                height=500
            )
            st.plotly_chart(fig, use_container_width=True)
else:
    st.info("Por favor, asegúrate de subir el archivo 'perfil_neuro.xlsx' a la raíz de tu repositorio de GitHub.")
