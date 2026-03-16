"""
Dashboard SuperTienda CR
========================

Este archivo contiene las funciones de calculo y los 6 pasos
que usted debe completar para construir un dashboard con Streamlit.

Para ejecutar: streamlit run app.py
Dependencias: pip install streamlit pandas

Archivos necesarios:
- app.py (este archivo)
- supertienda_cr.csv (dataset proporcionado, debe estar en la misma carpeta)
"""

import streamlit as st
import pandas as pd


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║                                                                         ║
# ║                 SECCION DE CALCULOS — NO MODIFICAR                      ║
# ║                                                                         ║
# ║  Aqui se encuentran las funciones que usted va a utilizar en los        ║
# ║  pasos de mas abajo. Lea los comentarios de cada una para entender      ║
# ║  que retorna y como usarla.                                             ║
# ║                                                                         ║
# ╚═══════════════════════════════════════════════════════════════════════════╝


def calcular_resumen(df: pd.DataFrame) -> dict:
    """
    Calcula un resumen general de los datos.

    Retorna un diccionario con:
        "ventas"   -> float, suma total de ventas
        "ganancia" -> float, suma total de ganancia
        "ordenes"  -> int, cantidad de ordenes unicas
    """
    return {
        "ventas": round(df["Ventas"].sum(), 2),
        "ganancia": round(df["Ganancia"].sum(), 2),
        "ordenes": df["ID_Orden"].nunique(),
    }


def ventas_por_mes(df: pd.DataFrame) -> pd.DataFrame:
    """
    Agrupa las ventas por mes.

    Retorna un DataFrame con columnas: Año_Mes, Ventas
    Ordenado de manera cronologica.
    """
    df = df.copy()
    df["Año_Mes"] = pd.to_datetime(df["Fecha_Orden"]).dt.to_period("M").astype(str)
    return (
        df.groupby("Año_Mes")["Ventas"].sum()
        .reset_index().sort_values("Año_Mes")
        .round(2)
    )


def ventas_por_categoria(df: pd.DataFrame) -> pd.DataFrame:
    """
    Agrupa las ventas por categoria de producto.

    Retorna un DataFrame con columnas: Categoria, Ventas
    """
    return (
        df.groupby("Categoria")["Ventas"].sum()
        .reset_index().sort_values("Ventas", ascending=False)
        .round(2)
    )


def ventas_por_region(df: pd.DataFrame) -> pd.DataFrame:
    """
    Agrupa las ventas por region geografica.

    Retorna un DataFrame con columnas: Region, Ventas
    """
    return (
        df.groupby("Region")["Ventas"].sum()
        .reset_index().sort_values("Ventas", ascending=False)
        .round(2)
    )


def filtrar_datos(df, años=None, categorias=None, regiones=None):
    """
    Filtra el DataFrame segun los parametros indicados.
    Si un parametro es None, no aplica ese filtro.

    Parametros:
        df: DataFrame original
        años: lista de enteros, por ejemplo [2023, 2024]
        categorias: lista de strings, por ejemplo ["Tecnologia"]
        regiones: lista de strings, por ejemplo ["Central"]

    Retorna un DataFrame filtrado.
    """
    resultado = df.copy()
    if años:
        resultado = resultado[resultado["Año"].isin(años)]
    if categorias:
        resultado = resultado[resultado["Categoria"].isin(categorias)]
    if regiones:
        resultado = resultado[resultado["Region"].isin(regiones)]
    return resultado


def obtener_opciones(df: pd.DataFrame) -> dict:
    """
    Retorna un diccionario con las opciones unicas para los filtros.

    Llaves: "años", "categorias", "regiones"
    Cada una contiene una lista ordenada.
    """
    return {
        "años": sorted(df["Año"].unique().tolist()),
        "categorias": sorted(df["Categoria"].unique().tolist()),
        "regiones": sorted(df["Region"].unique().tolist()),
    }


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║                                                                         ║
# ║                SU TRABAJO EMPIEZA AQUI — 6 PASOS                       ║
# ║                                                                         ║
# ║  Complete cada paso en orden. Se recomienda ejecutar el dashboard       ║
# ║  despues de cada paso para verificar que funcione antes de avanzar.     ║
# ║                                                                         ║
# ╚═══════════════════════════════════════════════════════════════════════════╝


# =============================================================================
# PASO 1: Configurar la pagina y cargar los datos
# =============================================================================
#
# En este paso usted debe hacer tres cosas:
#
# a) Configurar la pagina con st.set_page_config(). Esto define el titulo
#    de la pestaña del navegador y el ancho del dashboard.
#    Ejemplo:
#       st.set_page_config(page_title="Mi Dashboard", layout="wide")
#
# b) Cargar el archivo CSV usando pd.read_csv() y guardarlo en una
#    variable llamada 'df'. El archivo se llama "supertienda_cr.csv".
#    Ejemplo:
#       df = pd.read_csv("supertienda_cr.csv")
#
# c) Agregar una columna de año al DataFrame. Esto es necesario para
#    que los filtros del paso 6 funcionen. Convierta primero la columna
#    Fecha_Orden a tipo fecha y luego extraiga el año:
#       df["Fecha_Orden"] = pd.to_datetime(df["Fecha_Orden"])
#       df["Año"] = df["Fecha_Orden"].dt.year
#
# Documentacion:
#   st.set_page_config: https://docs.streamlit.io/develop/api-reference/configuration/st.set_page_config
#   pd.read_csv: https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html
#
# ---------------------------------------------------------------------------
# BITACORA — Paso 1
# Antes de escribir codigo, responda: Que entiende usted por "cargar
# un archivo CSV"? Ha trabajado antes con archivos de este tipo?
# Despues de completar el paso, anote: Que sucede cuando ejecuta
# streamlit run app.py? Que ve en el navegador?
# ---------------------------------------------------------------------------
# RESPUESTAS BITACORA PASO 1

# Antes:
# Cargar un archivo CSV significa importar un archivo que contiene datos
# organizados en filas y columnas para poder analizarlos con Python.
# Sí he trabajado antes con archivos CSV utilizando la librería pandas, en el proyecto!.

# Después:
# Cuando ejecuto el comando streamlit run app.py, se abre una página en
# el navegador donde aparece el dashboard, en esa página se muestran
# gráficos, métricas y tablas con los datos del archivo.

st.set_page_config(page_title="Dashboard SuperTienda CR", layout="wide")

df = pd.read_csv("supertienda_cr.csv")

df["Fecha_Orden"] = pd.to_datetime(df["Fecha_Orden"])
df["Año"] = df["Fecha_Orden"].dt.year

# CODIGO PASO 6 (FILTROS)

opciones = obtener_opciones(df)

st.sidebar.title("Filtros")

años_sel = st.sidebar.multiselect("Año", opciones["años"])
cats_sel = st.sidebar.multiselect("Categoria", opciones["categorias"])
regs_sel = st.sidebar.multiselect("Region", opciones["regiones"])

df_filtrado = filtrar_datos(
    df,
    años=años_sel or None,
    categorias=cats_sel or None,
    regiones=regs_sel or None,
)
# =============================================================================
# PASO 2: Titulo y resumen general (KPIs)
# =============================================================================
#
# Aqui usted debe mostrar el titulo del dashboard y los numeros principales.
#
# a) Use st.title() para colocar un titulo. El texto queda a su criterio.
#
# b) Llame a calcular_resumen(df) para obtener el diccionario con los totales.
#    Guarde el resultado en una variable, por ejemplo:
#       resumen = calcular_resumen(df)
#
# c) Cree columnas con st.columns(3) y dentro de cada una use st.metric()
#    para mostrar las ventas totales, la ganancia total y el total de ordenes.
#
#    Ejemplo:
#       col1, col2, col3 = st.columns(3)
#       col1.metric("Ventas Totales", f"${resumen['ventas']:,.0f}")
#       col2.metric("Ganancia Total", f"${resumen['ganancia']:,.0f}")
#       col3.metric("Ordenes", resumen['ordenes'])
#
# Documentacion: https://docs.streamlit.io/develop/api-reference/data/st.metric
#
# ---------------------------------------------------------------------------
# BITACORA — Paso 2
# Antes: Que es un KPI? Si no lo sabe, busquelo antes de continuar.
# Despues: Que hace la f antes de las comillas en f"${resumen['ventas']:,.0f}"?
# Que pasa si quita el :,.0f?
# ---------------------------------------------------------------------------
# RESPUESTAS BITACORA PASO 2

# Antes:
# Un KPI (Key Performance Indicator) es un indicador clave de rendimiento
# que se utiliza para medir el desempeño de un proceso o negocio.

# Después:
# La letra f antes de las comillas indica que es un f-string, que permite
# insertar variables dentro del texto. Si se quita :,.0f los números se
# mostrarían sin formato, sin separador de miles ni redondeo.

st.title("Dashboard de Ventas - SuperTienda CR")

resumen = calcular_resumen(df_filtrado)

col1, col2, col3 = st.columns(3)

col1.metric("Ventas Totales", f"${resumen['ventas']:,.0f}")
col2.metric("Ganancia Total", f"${resumen['ganancia']:,.0f}")
col3.metric("Ordenes", resumen["ordenes"])

# =============================================================================
# PASO 3: Grafico de ventas por mes
# =============================================================================
#
# En este paso usted va a mostrar como se comportan las ventas a lo largo
# del tiempo mediante un grafico de linea.
#
# a) Llame a ventas_por_mes(df) y guarde el resultado.
#
# b) Use st.subheader() para ponerle un titulo a esta seccion.
#
# c) Use st.line_chart() para crear el grafico.
#    Necesita indicar cual columna va en el eje X y cual en el eje Y:
#       st.line_chart(datos, x="Año_Mes", y="Ventas")
#
# Documentacion: https://docs.streamlit.io/develop/api-reference/charts/st.line_chart
#
# ---------------------------------------------------------------------------
# BITACORA — Paso 3
# Antes: Para que sirve un grafico de linea? En que situaciones lo usaria?
# Despues: Observando el grafico, puede identificar algun patron en las
# ventas? Se venden mas en ciertos meses?
# ---------------------------------------------------------------------------
# RESPUESTAS BITACORA PASO 3

# Antes:
# Un gráfico de línea se utiliza para mostrar cambios o tendencias a lo
# largo del tiempo, es útil para analizar cómo evolucionan las ventas
# o cualquier otra variable con el paso del tiempo o algun periodo de tiempo.

# Después:
# Al observar el gráfico se pueden identificar patrones en las ventas.
# Algunos meses pueden tener más ventas que otros, lo que puede indicar
# temporadas de mayor demanda.

datos_mes = ventas_por_mes(df_filtrado)

st.subheader("Ventas por Mes")

st.line_chart(datos_mes, x="Año_Mes", y="Ventas")

# =============================================================================
# PASO 4: Graficos de barras por categoria y por region
# =============================================================================
#
# Aqui va a mostrar dos graficos de barras uno al lado del otro.
# Para eso se usan columnas de Streamlit.
#
# a) Cree dos columnas:
#       izq, der = st.columns(2)
#
# b) Dentro de la columna izquierda, llame a ventas_por_categoria(df)
#    y muestre el resultado con st.bar_chart():
#       with izq:
#           st.subheader("Ventas por Categoria")
#           st.bar_chart(datos_cat, x="Categoria", y="Ventas")
#
# c) Repita lo mismo en la columna derecha con ventas_por_region(df).
#
# Documentacion: https://docs.streamlit.io/develop/api-reference/charts/st.bar_chart
#
# ---------------------------------------------------------------------------
# BITACORA — Paso 4
# Antes: Que diferencia hay entre un grafico de barras y uno de linea?
# Cuando conviene usar cada uno?
# Despues: Cual categoria vende mas? Le sorprende el resultado?
# ---------------------------------------------------------------------------
# RESPUESTAS BITACORA PASO 4

# Antes:
# Un gráfico de barras se usa para comparar diferentes categorías o
# grupos, a diferencia, un gráfico de línea se utiliza para mostrar
# tendencias a lo largo del tiempo.

# Después:
# La categoría que vende más es la que aparece con la barra más alta
# en el gráfico. Esto permite identificar cuáles productos generan
# mayores ventas.

izq, der = st.columns(2)

with izq:
    st.subheader("Ventas por Categoria")
    datos_cat = ventas_por_categoria(df_filtrado)
    st.bar_chart(datos_cat, x="Categoria", y="Ventas")

with der:
    st.subheader("Ventas por Region")
    datos_reg = ventas_por_region(df_filtrado)
    st.bar_chart(datos_reg, x="Region", y="Ventas")

# =============================================================================
# PASO 5: Tabla de datos
# =============================================================================
#
# Muestre una tabla con los datos del DataFrame para que el usuario
# pueda explorarlos directamente.
#
# a) Use st.subheader() para darle un titulo.
#
# b) Use st.dataframe() para mostrar la tabla:
#       st.dataframe(df, use_container_width=True, hide_index=True)
#
# Documentacion: https://docs.streamlit.io/develop/api-reference/data/st.dataframe
#
# ---------------------------------------------------------------------------
# BITACORA — Paso 5
# Antes: Para que podria ser util mostrar los datos crudos en un dashboard?
# Despues: Haga clic en el encabezado de alguna columna en la tabla.
# Que sucede? Que utilidad le ve a esa funcionalidad?
# ---------------------------------------------------------------------------
# RESPUESTAS BITACORA PASO 5

# Antes:
# Mostrar los datos crudos en un dashboard permite a los usuarios
# explorar la información directamente y revisar detalles específicos
# que no aparecen en los gráficos.

# Después:
# Cuando hago clic en el encabezado de una columna, la tabla se ordena
# automáticamente según esa columna, esto ayuda a analizar los datos
# de forma más rápida y organizada.

st.subheader("Datos de Ventas")

st.dataframe(df_filtrado, use_container_width=True, hide_index=True)

# =============================================================================
# PASO 6: Filtros en el sidebar
# =============================================================================
#
# Este es el paso mas complejo. Hasta ahora el dashboard muestra todos
# los datos. Aqui usted va a agregar filtros en la barra lateral para
# que el usuario pueda seleccionar que datos quiere ver.
#
# a) Obtenga las opciones disponibles:
#       opciones = obtener_opciones(df)
#
# b) Cree los filtros en el sidebar con st.sidebar.multiselect():
#       años_sel = st.sidebar.multiselect("Año", opciones["años"])
#       cats_sel = st.sidebar.multiselect("Categoria", opciones["categorias"])
#       regs_sel = st.sidebar.multiselect("Region", opciones["regiones"])
#
# c) Aplique los filtros con filtrar_datos():
#       df_filtrado = filtrar_datos(
#           df,
#           años=años_sel or None,
#           categorias=cats_sel or None,
#           regiones=regs_sel or None,
#       )
#    Nota: 'años_sel or None' retorna None cuando la lista esta vacia,
#    lo que le dice a la funcion que no filtre por ese campo.
#
# d) Ahora viene la parte importante: vuelva a los pasos 2, 3, 4 y 5,
#    y cambie 'df' por 'df_filtrado' en cada llamada a las funciones.
#    De esta manera, cuando el usuario seleccione un filtro, todos los
#    numeros y graficos se van a actualizar automaticamente.
#
# IMPORTANTE: Este paso requiere reorganizar el codigo. Los filtros
# deben ir ANTES de los pasos 2-5 para que df_filtrado exista cuando
# se usen las funciones. Piense en el orden de ejecucion.
#
# Documentacion: https://docs.streamlit.io/develop/api-reference/widgets/st.multiselect
#
# ---------------------------------------------------------------------------
# BITACORA — Paso 6
# Antes: En sus propias palabras, por que cree que los filtros deben ir
# antes de los graficos en el codigo? Que pasaria si van despues?
# Despues: Seleccione un año en el filtro. Se actualizaron los graficos?
# Si no, que tuvo que cambiar para que funcionara?
# Reflexion final: Que fue lo mas dificil de toda la asignacion? Que
# fue lo que mas le gusto? Como aplicaria un dashboard en otro contexto?
# ---------------------------------------------------------------------------
# RESPUESTAS BITACORA PASO 6

# Antes:
# Los filtros deben ir antes de los gráficos porque primero se deben
# seleccionar los datos que se quieren analizar y luego los gráficos
# utilizan esos datos filtrados.

# Después:
# Al seleccionar un año o categoría en los filtros, los gráficos y
# métricas se actualizan automáticamente.

# Reflexión final:
# Lo más difícil fue entender el orden del código, porque fue muy confuso el orden del paso 6 o más interesante
# fue ver cómo el dashboard cambia cuando se aplican filtros.