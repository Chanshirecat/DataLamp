import streamlit as st
from clusterStates_dots import generate_map

st.set_page_config(
    page_title="Computational Pipeline",
    page_icon="🐴",
    layout="centered",
)

SVG_FILENAME = "HorsePopulationMap.svg"
PNG_FILENAME = "HorsePopulationMap.png"

@st.dialog("How the App works")
def show_info_dialog():
    st.write(
        "This pipeline automates the Data-to-Physicalization Workflow across four main stages:\n\n"
        "1. **Data Ingestion:** Ingests the 2017 Bureau of Land Management (BLM) dataset.\n"
        "2. **Data Cleaning:** Filters missing values and standardizes attributes.\n"
        "3. **Spatial Merging:** Joins tabular population data with regional boundaries.\n"
        "4. **Cartographic Mapping:** Renders proportional population dot grids and US maps."
    )

@st.dialog("About This Application")
def show_about_dialog():
    st.write(
        "**3D Data Physicalization Lamp Pipeline**\n\n"
        "Developed as part of a Bachelor thesis project in Creative Computing.\n\n"
        "The app shows the computational pipeline for the translation of complex geospatial population datasets into a 2D map of the United States, showing the Wild Horse and Burro Population in North America."
    )

header_col1, header_col2, header_col3 = st.columns([6, 1, 1])
with header_col1:
    st.title("3D Data Physicalization Lamp - Pipeline")
with header_col2:
    if st.button("ℹ️ Info", help="How the App works"):
        show_info_dialog()
with header_col3:
    if st.button("About", help="Project Background"):
        show_about_dialog()

st.sidebar.header("Map Configuration")

color_palette = st.sidebar.selectbox(
    "Map Color Palette", ["Viridis (Density)", "Plasma", "Magma"]
)
canvas_size = st.sidebar.selectbox(
    "Export / Canvas Format",
    ["18x12 Lamp Artboard", "A4 Landscape (11.7 x 8.27 in)", "1080p HD (16 x 9 in)"]
)
dot_scale = st.sidebar.slider(
    "Population Dot Size Scale", min_value=0.5, max_value=2.0, value=1.0, step=0.1
)

st.sidebar.divider()
include_state_boundaries = st.sidebar.checkbox("Render US State Boundaries", value=True)
include_state_labels = st.sidebar.checkbox("Show State Names", value=True)

palette_choice = color_palette.split()[0].lower()

generation_ok = False
svg_path = None
png_path = None

with st.spinner("Updating cartographic map..."):
    try:
        svg_path, png_path = generate_map(
            selected_palette=palette_choice,
            show_state_borders=include_state_boundaries,
            show_state_labels=include_state_labels,
            size_preset=canvas_size,
            dot_scale_factor=dot_scale,
            save_png=True,
        )
        generation_ok = True
    except Exception as e:
        st.error(f"Pipeline execution failed: {e}")

if generation_ok:
    st.success("Map updated successfully!")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="Palette", value=color_palette.split()[0])
with col2:
    st.metric(label="Canvas", value=canvas_size.split()[0])
with col3:
    st.metric(label="State Labels", value="Visible" if include_state_labels else "Hidden")

st.divider()
st.subheader("Generated 2D Map Output")

if png_path and png_path.exists():
    st.image(str(png_path), caption="Generated Cartographic 2D Map", width="stretch")
elif svg_path and svg_path.exists():
    st.image(str(svg_path), caption="Generated Cartographic 2D Map", width="stretch")
else:
    st.info("Adjust settings in the sidebar to generate the map preview.")

svg_data = svg_path.read_bytes() if (svg_path and svg_path.exists()) else b""
png_data = png_path.read_bytes() if (png_path and png_path.exists()) else b""

dl_col1, dl_col2 = st.columns(2)
with dl_col1:
    st.download_button(
        label="Download Map (.SVG)",
        data=svg_data,
        file_name=SVG_FILENAME,
        mime="image/svg+xml",
        disabled=not bool(svg_data),
        width="stretch",
    )
with dl_col2:
    st.download_button(
        label="Download Map (.PNG)",
        data=png_data,
        file_name=PNG_FILENAME,
        mime="image/png",
        disabled=not bool(png_data),
        width="stretch",
    )