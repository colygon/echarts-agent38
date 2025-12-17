"""
Streamlit ECharts Demo with CrewAI Integration
Enhanced with AI-powered visualization recommendations
"""

import inspect
import textwrap
import os

import streamlit as st
from dotenv import load_dotenv

from demo_echarts import ST_DEMOS
from demo_pyecharts import ST_PY_DEMOS

# Load environment variables
load_dotenv()

# Initialize session state for CrewAI features
if 'crew_enabled' not in st.session_state:
    st.session_state.crew_enabled = os.getenv("OPENAI_API_KEY") is not None
if 'crew_results' not in st.session_state:
    st.session_state.crew_results = None


def check_crewai_available():
    """Check if CrewAI is properly configured"""
    try:
        from crewai_agents import VisualizationCrew
        api_key = os.getenv("OPENAI_API_KEY")
        return api_key is not None
    except ImportError:
        return False


def render_crewai_features():
    """Render CrewAI-powered features in the sidebar"""
    st.sidebar.markdown("---")
    st.sidebar.header("AI Assistant")

    crew_available = check_crewai_available()

    if not crew_available:
        st.sidebar.warning("Set OPENAI_API_KEY to enable AI features")
        st.sidebar.info("CrewAI agents can provide visualization recommendations and insights")
        return

    st.sidebar.success("AI Assistant Active")

    # Feature selection
    ai_feature = st.sidebar.selectbox(
        "Choose AI Feature:",
        ["None", "Get Recommendations", "Improve Current Chart", "Generate Custom Chart"]
    )

    if ai_feature == "Get Recommendations":
        render_recommendations_ui()
    elif ai_feature == "Improve Current Chart":
        render_improvements_ui()
    elif ai_feature == "Generate Custom Chart":
        render_custom_chart_ui()


def render_recommendations_ui():
    """UI for getting visualization recommendations"""
    st.sidebar.subheader("Data Analysis")

    data_description = st.sidebar.text_area(
        "Describe your data:",
        placeholder="e.g., Monthly sales data for 5 products over 2 years...",
        height=100
    )

    if st.sidebar.button("Get Recommendations", type="primary"):
        if data_description:
            with st.spinner("AI agents analyzing your data..."):
                try:
                    from crewai_agents import get_chart_recommendation
                    result = get_chart_recommendation(data_description)
                    st.session_state.crew_results = result
                except Exception as e:
                    st.sidebar.error(f"Error: {str(e)}")
        else:
            st.sidebar.warning("Please describe your data first")

    if st.session_state.crew_results:
        with st.expander("AI Recommendations", expanded=True):
            st.markdown(st.session_state.crew_results)


def render_improvements_ui():
    """UI for getting chart improvement suggestions"""
    st.sidebar.subheader("Chart Improvement")

    chart_type = st.sidebar.text_input(
        "Current chart type:",
        placeholder="e.g., bar chart, line chart..."
    )

    chart_details = st.sidebar.text_area(
        "Describe current visualization:",
        placeholder="e.g., Showing quarterly revenue with 4 bars...",
        height=100
    )

    if st.sidebar.button("Get Improvement Ideas", type="primary"):
        if chart_type and chart_details:
            with st.spinner("AI agents analyzing your chart..."):
                try:
                    from crewai_agents import get_improvement_suggestions
                    result = get_improvement_suggestions(chart_type, chart_details)
                    st.session_state.crew_results = result
                except Exception as e:
                    st.sidebar.error(f"Error: {str(e)}")
        else:
            st.sidebar.warning("Please provide chart details")

    if st.session_state.crew_results:
        with st.expander("AI Improvement Suggestions", expanded=True):
            st.markdown(st.session_state.crew_results)


def render_custom_chart_ui():
    """UI for generating custom charts"""
    st.sidebar.subheader("Custom Chart Generator")

    user_request = st.sidebar.text_area(
        "Describe your visualization needs:",
        placeholder="e.g., I want to show correlation between temperature and sales...",
        height=120
    )

    if st.sidebar.button("Generate Chart Plan", type="primary"):
        if user_request:
            with st.spinner("AI agents creating your chart plan..."):
                try:
                    from crewai_agents import generate_custom_chart
                    result = generate_custom_chart(user_request)
                    st.session_state.crew_results = result
                except Exception as e:
                    st.sidebar.error(f"Error: {str(e)}")
        else:
            st.sidebar.warning("Please describe what you want to visualize")

    if st.session_state.crew_results:
        with st.expander("AI-Generated Chart Plan", expanded=True):
            st.markdown(st.session_state.crew_results)


def render_crewai_info():
    """Display information about the CrewAI agents"""
    with st.expander("About AI Agents"):
        st.markdown("""
        ### CrewAI Visualization Agents

        This demo is enhanced with three specialized AI agents:

        **1. Data Analysis Specialist**
        - Analyzes your data structure and patterns
        - Identifies key insights worth highlighting
        - Determines optimal data presentation strategies

        **2. Visualization Design Expert**
        - Recommends the best chart types for your data
        - Suggests visual design principles
        - Proposes interactive features and enhancements

        **3. ECharts Configuration Specialist**
        - Generates detailed ECharts configurations
        - Provides technical implementation guidance
        - Optimizes chart performance and accessibility

        ### How to Use

        1. **Get Recommendations**: Describe your data and receive chart suggestions
        2. **Improve Current Chart**: Get enhancement ideas for existing visualizations
        3. **Generate Custom Chart**: Request a custom visualization with AI guidance

        ### Setup

        Set your OpenAI API key as an environment variable:
        ```bash
        export OPENAI_API_KEY=your-api-key-here
        ```

        Or create a `.env` file:
        ```
        OPENAI_API_KEY=your-api-key-here
        ```
        """)


def main():
    st.title("Streamlit ECharts Demo")
    st.caption("Enhanced with CrewAI Agents")

    with st.sidebar:
        st.header("Configuration")

        # API selection
        api_options = ("echarts", "pyecharts")
        selected_api = st.selectbox(
            label="Choose your preferred API:",
            options=api_options,
        )

        # Page selection
        page_options = (
            list(ST_PY_DEMOS.keys())
            if selected_api == "pyecharts"
            else list(ST_DEMOS.keys())
        )
        selected_page = st.selectbox(
            label="Choose an example",
            options=page_options,
        )
        demo, url = (
            ST_DEMOS[selected_page]
            if selected_api == "echarts"
            else ST_PY_DEMOS[selected_page]
        )

        if selected_api == "echarts":
            st.caption(
                """ECharts demos are extracted from https://echarts.apache.org/examples/en/index.html,
            by copying/formatting the 'option' json object into st_echarts.
            Definitely check the echarts example page, convert the JSON specs to Python Dicts and you should get a nice viz."""
            )
        if selected_api == "pyecharts":
            st.caption(
                """Pyecharts demos are extracted from https://github.com/pyecharts/pyecharts-gallery,
            by copying the pyecharts object into st_pyecharts.
            Pyecharts is still using ECharts 4 underneath, which is why the theming between st_echarts and st_pyecharts is different."""
            )

        # CrewAI features
        render_crewai_features()

    # Main content area
    col1, col2 = st.columns([3, 1])

    with col2:
        render_crewai_info()

    with col1:
        # Render the selected demo
        demo()

        sourcelines, _ = inspect.getsourcelines(demo)
        with st.expander("Source Code"):
            st.code(textwrap.dedent("".join(sourcelines[1:])))
        st.markdown(f"Credit: {url}")


if __name__ == "__main__":
    st.set_page_config(
        page_title="Streamlit ECharts Demo with AI",
        page_icon=":chart_with_upwards_trend:",
        layout="wide"
    )
    main()
    with st.sidebar:
        st.markdown("---")
        st.markdown(
            '<h6>Made in &nbsp<img src="https://streamlit.io/images/brand/streamlit-mark-color.png" alt="Streamlit logo" height="16">&nbsp by <a href="https://twitter.com/andfanilo">@andfanilo</a></h6>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<h6>Enhanced with CrewAI by Agent 38</h6>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div style="margin-top: 0.75em;"><a href="https://www.buymeacoffee.com/andfanilo" target="_blank"><img src="https://cdn.buymeacoffee.com/buttons/default-orange.png" alt="Buy Me A Coffee" height="41" width="174"></a></div>',
            unsafe_allow_html=True,
        )
