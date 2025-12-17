"""
CrewAI Agents for Streamlit ECharts Demo
Provides intelligent visualization recommendations and chart generation
"""

from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI
import os


# Initialize the LLM
def get_llm():
    """Get OpenAI LLM instance"""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY environment variable not set")
    return ChatOpenAI(model="gpt-4o-mini", temperature=0.7)


class VisualizationCrew:
    """Manages the visualization agent crew"""

    def __init__(self):
        self.llm = get_llm()

    def create_agents(self):
        """Create the three visualization agents"""

        # Agent 1: Data Analyzer
        data_analyzer = Agent(
            role="Data Analysis Specialist",
            goal="Analyze datasets and identify patterns, trends, and key insights",
            backstory="""You are an expert data analyst with deep knowledge of statistical
            analysis and data patterns. You excel at understanding data structures and
            identifying the most important insights that should be visualized.""",
            verbose=True,
            llm=self.llm,
            allow_delegation=False
        )

        # Agent 2: Visualization Designer
        viz_designer = Agent(
            role="Visualization Design Expert",
            goal="Recommend the most effective chart types and visual designs for data",
            backstory="""You are a visualization design expert who understands the principles
            of effective data communication. You know which chart types (bar, line, scatter,
            pie, heatmap, etc.) work best for different data types and analytical goals.
            You specialize in ECharts and know its extensive capabilities.""",
            verbose=True,
            llm=self.llm,
            allow_delegation=False
        )

        # Agent 3: ECharts Configuration Specialist
        echarts_specialist = Agent(
            role="ECharts Configuration Specialist",
            goal="Generate optimized ECharts configurations and provide technical recommendations",
            backstory="""You are an ECharts expert who can create detailed chart configurations.
            You know all the options, properties, and best practices for creating beautiful
            and functional ECharts visualizations. You can generate complete ECharts option
            objects and suggest enhancements.""",
            verbose=True,
            llm=self.llm,
            allow_delegation=False
        )

        return data_analyzer, viz_designer, echarts_specialist

    def analyze_data(self, data_description: str) -> str:
        """
        Analyze data and get visualization recommendations

        Args:
            data_description: Description of the data to visualize

        Returns:
            Analysis and recommendations
        """
        data_analyzer, viz_designer, echarts_specialist = self.create_agents()

        # Task 1: Analyze the data
        analysis_task = Task(
            description=f"""Analyze this data description and identify key characteristics:

            {data_description}

            Provide:
            1. Data type (time series, categorical, numerical, etc.)
            2. Key patterns or insights to highlight
            3. Recommended focus areas for visualization
            """,
            agent=data_analyzer,
            expected_output="A detailed analysis of the data characteristics and insights"
        )

        # Task 2: Recommend visualization
        design_task = Task(
            description="""Based on the data analysis, recommend:

            1. The most appropriate chart type(s) from ECharts library
            2. Visual design principles to apply
            3. Interactive features that would enhance understanding
            4. Color schemes and styling suggestions
            """,
            agent=viz_designer,
            expected_output="Specific visualization recommendations with chart types and design principles"
        )

        # Task 3: Generate configuration
        config_task = Task(
            description="""Create a detailed ECharts configuration recommendation:

            1. Suggest key ECharts options to use
            2. Provide configuration snippets for important features
            3. Recommend enhancements (tooltips, legends, zoom, etc.)
            4. Suggest responsive design considerations
            """,
            agent=echarts_specialist,
            expected_output="Technical ECharts configuration recommendations and code snippets"
        )

        # Create and run the crew
        crew = Crew(
            agents=[data_analyzer, viz_designer, echarts_specialist],
            tasks=[analysis_task, design_task, config_task],
            process=Process.sequential,
            verbose=True
        )

        result = crew.kickoff()
        return result

    def suggest_chart_improvements(self, chart_type: str, current_data: str) -> str:
        """
        Get suggestions for improving an existing chart

        Args:
            chart_type: Current chart type being used
            current_data: Description of current visualization

        Returns:
            Improvement suggestions
        """
        _, viz_designer, echarts_specialist = self.create_agents()

        # Task: Suggest improvements
        improvement_task = Task(
            description=f"""Review this {chart_type} visualization and suggest improvements:

            Current setup: {current_data}

            Provide:
            1. Alternative chart types that might work better
            2. Enhancements to the current chart
            3. Interactive features to add
            4. Visual refinements
            """,
            agent=viz_designer,
            expected_output="Specific improvement suggestions for the visualization"
        )

        # Task: Technical recommendations
        tech_task = Task(
            description="""Provide technical ECharts recommendations:

            1. Configuration options to enhance the chart
            2. Code examples for suggested improvements
            3. Performance optimization tips
            4. Accessibility considerations
            """,
            agent=echarts_specialist,
            expected_output="Technical implementation details for the improvements"
        )

        # Create and run the crew
        crew = Crew(
            agents=[viz_designer, echarts_specialist],
            tasks=[improvement_task, tech_task],
            process=Process.sequential,
            verbose=True
        )

        result = crew.kickoff()
        return result

    def generate_custom_visualization(self, user_request: str) -> str:
        """
        Generate a custom visualization based on user request

        Args:
            user_request: User's description of desired visualization

        Returns:
            Complete visualization plan and configuration
        """
        data_analyzer, viz_designer, echarts_specialist = self.create_agents()

        # Task 1: Understand requirements
        requirements_task = Task(
            description=f"""Analyze this visualization request:

            {user_request}

            Extract:
            1. Data requirements
            2. Analytical goals
            3. Target audience considerations
            4. Key metrics to display
            """,
            agent=data_analyzer,
            expected_output="Clear requirements analysis for the visualization"
        )

        # Task 2: Design the visualization
        design_task = Task(
            description="""Design a complete visualization solution:

            1. Choose the optimal chart type(s)
            2. Design the layout and composition
            3. Plan interactive elements
            4. Define color scheme and styling
            """,
            agent=viz_designer,
            expected_output="Complete visualization design specification"
        )

        # Task 3: Create ECharts configuration
        implementation_task = Task(
            description="""Create a complete ECharts implementation:

            1. Generate full ECharts options object structure
            2. Include all necessary configuration details
            3. Add comments explaining key choices
            4. Provide integration instructions for Streamlit
            """,
            agent=echarts_specialist,
            expected_output="Complete ECharts configuration with implementation guide"
        )

        # Create and run the crew
        crew = Crew(
            agents=[data_analyzer, viz_designer, echarts_specialist],
            tasks=[requirements_task, design_task, implementation_task],
            process=Process.sequential,
            verbose=True
        )

        result = crew.kickoff()
        return result


def get_chart_recommendation(data_description: str) -> str:
    """
    Get chart recommendations for given data

    Args:
        data_description: Description of the data to visualize

    Returns:
        Recommendations from the crew
    """
    crew = VisualizationCrew()
    return crew.analyze_data(data_description)


def get_improvement_suggestions(chart_type: str, current_data: str) -> str:
    """
    Get improvement suggestions for existing chart

    Args:
        chart_type: Current chart type
        current_data: Description of current visualization

    Returns:
        Improvement suggestions from the crew
    """
    crew = VisualizationCrew()
    return crew.suggest_chart_improvements(chart_type, current_data)


def generate_custom_chart(user_request: str) -> str:
    """
    Generate custom chart based on user request

    Args:
        user_request: User's visualization request

    Returns:
        Custom chart configuration from the crew
    """
    crew = VisualizationCrew()
    return crew.generate_custom_visualization(user_request)
