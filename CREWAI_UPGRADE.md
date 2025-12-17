# CrewAI Upgrade - Streamlit ECharts Demo

## Overview

This repository has been enhanced with CrewAI to provide intelligent visualization recommendations and assistance. The upgrade introduces three specialized AI agents that help users create better data visualizations using ECharts.

## What's New

### Three Specialized AI Agents

1. **Data Analysis Specialist**
   - Analyzes dataset structures and patterns
   - Identifies key insights and trends
   - Recommends focus areas for visualization
   - Determines optimal data presentation strategies

2. **Visualization Design Expert**
   - Recommends appropriate chart types (bar, line, scatter, pie, heatmap, etc.)
   - Suggests visual design principles and best practices
   - Proposes interactive features and enhancements
   - Advises on color schemes and styling

3. **ECharts Configuration Specialist**
   - Generates detailed ECharts configuration recommendations
   - Provides technical implementation guidance
   - Suggests performance optimizations
   - Offers accessibility recommendations

### New Features

#### 1. Get Recommendations
Describe your data and receive personalized chart recommendations from the AI agents:
- Best chart type for your data
- Visual design principles to apply
- Interactive features to include
- Complete ECharts configuration suggestions

#### 2. Improve Current Chart
Get expert suggestions to enhance existing visualizations:
- Alternative chart types that might work better
- Enhancements to current design
- Additional interactive features
- Technical optimization tips

#### 3. Generate Custom Chart
Request custom visualizations with AI guidance:
- Requirements analysis
- Complete design specifications
- Full ECharts configuration
- Integration instructions for Streamlit

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/colygon/echarts-agent38.git
cd echarts-agent38
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

The new dependencies include:
- `crewai>=0.86.0` - AI agent framework
- `langchain-openai>=0.3.0` - OpenAI integration
- `python-dotenv>=1.0.0` - Environment variable management

### 3. Configure OpenAI API Key

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:

```
OPENAI_API_KEY=your-openai-api-key-here
```

Alternatively, set it as an environment variable:

```bash
export OPENAI_API_KEY=your-openai-api-key-here
```

## Usage

### Running the Enhanced Application

Run the CrewAI-enhanced version:

```bash
streamlit run app_crewai.py
```

Or run the original version:

```bash
streamlit run app.py
```

### Using AI Features

1. **Enable AI Assistant**: Set your OpenAI API key (see Configuration above)

2. **Choose an AI Feature** from the sidebar:
   - Get Recommendations
   - Improve Current Chart
   - Generate Custom Chart

3. **Provide Context**: Describe your data or visualization needs

4. **Get AI Insights**: The three agents will collaborate to provide comprehensive recommendations

### Example Workflows

#### Example 1: New Visualization

```
1. Select "Get Recommendations" from AI Assistant
2. Describe your data: "Monthly sales data for 5 products over 2 years"
3. Click "Get Recommendations"
4. Review the analysis from all three agents
5. Implement the suggested ECharts configuration
```

#### Example 2: Improve Existing Chart

```
1. Select "Improve Current Chart" from AI Assistant
2. Enter chart type: "bar chart"
3. Describe current viz: "Showing quarterly revenue with 4 bars"
4. Click "Get Improvement Ideas"
5. Review suggestions and implement improvements
```

#### Example 3: Custom Visualization

```
1. Select "Generate Custom Chart" from AI Assistant
2. Describe needs: "Show correlation between temperature and ice cream sales"
3. Click "Generate Chart Plan"
4. Receive complete design and configuration
5. Implement in your application
```

## Technical Architecture

### File Structure

```
echarts-agent38/
├── app.py                  # Original Streamlit app
├── app_crewai.py          # Enhanced app with CrewAI
├── crewai_agents.py       # AI agent definitions and logic
├── requirements.txt        # Updated dependencies
├── .env.example           # Environment variable template
├── demo_echarts/          # ECharts demo modules
├── demo_pyecharts/        # PyECharts demo modules
└── data/                  # Sample datasets
```

### Agent Architecture

```
VisualizationCrew
├── Data Analysis Specialist
│   └── Analyzes data patterns and characteristics
├── Visualization Design Expert
│   └── Recommends chart types and design
└── ECharts Configuration Specialist
    └── Generates technical configurations
```

### Process Flow

1. **Sequential Processing**: Agents work in sequence, each building on previous agent's output
2. **Collaborative Analysis**: Multiple perspectives ensure comprehensive recommendations
3. **Actionable Output**: Concrete suggestions with implementation details

## Configuration

### Environment Variables

- `OPENAI_API_KEY`: Required for AI features (from OpenAI dashboard)

### LLM Configuration

The agents use GPT-4o-mini by default. To change the model, edit `crewai_agents.py`:

```python
def get_llm():
    return ChatOpenAI(
        model="gpt-4o-mini",  # Change model here
        temperature=0.7
    )
```

Available models:
- `gpt-4o-mini` (default, fast and cost-effective)
- `gpt-4o` (more capable, higher cost)
- `gpt-4-turbo` (balanced performance)

## API Reference

### Main Functions

#### `get_chart_recommendation(data_description: str) -> str`
Get comprehensive visualization recommendations for your data.

**Parameters:**
- `data_description`: Description of your dataset

**Returns:**
- Analysis and recommendations from all three agents

#### `get_improvement_suggestions(chart_type: str, current_data: str) -> str`
Get suggestions to improve an existing visualization.

**Parameters:**
- `chart_type`: Current chart type (e.g., "bar chart")
- `current_data`: Description of current visualization

**Returns:**
- Improvement suggestions from design and technical agents

#### `generate_custom_chart(user_request: str) -> str`
Generate a custom visualization plan based on requirements.

**Parameters:**
- `user_request`: Description of visualization needs

**Returns:**
- Complete design and implementation plan from all agents

### Agent Classes

#### `VisualizationCrew`
Main class managing the agent crew.

**Methods:**
- `create_agents()`: Initialize the three agents
- `analyze_data(data_description)`: Analyze data and get recommendations
- `suggest_chart_improvements(chart_type, current_data)`: Get improvement suggestions
- `generate_custom_visualization(user_request)`: Create custom visualization plan

## Troubleshooting

### AI Features Not Available

**Problem**: "Set OPENAI_API_KEY to enable AI features" warning

**Solution:**
1. Verify `.env` file exists with valid API key
2. Or set environment variable: `export OPENAI_API_KEY=your-key`
3. Restart the Streamlit application

### Import Errors

**Problem**: `ModuleNotFoundError: No module named 'crewai'`

**Solution:**
```bash
pip install -r requirements.txt
```

### API Rate Limits

**Problem**: OpenAI API rate limit errors

**Solution:**
1. Wait a moment before retrying
2. Upgrade your OpenAI plan for higher limits
3. Use a different model (gpt-4o-mini has higher limits)

### Slow Response Times

**Problem**: AI recommendations take too long

**Solution:**
1. Switch to a faster model (gpt-4o-mini)
2. Simplify your data descriptions
3. Check your internet connection

## Differences from Original

### Original Version (`app.py`)
- Static demo showcase
- Manual chart selection
- No AI assistance
- Basic documentation

### Enhanced Version (`app_crewai.py`)
- AI-powered recommendations
- Intelligent chart suggestions
- Three specialized agents
- Interactive improvement guidance
- Custom visualization generation
- Comprehensive technical support

## Cost Considerations

The AI features use OpenAI's API, which has associated costs:

- **GPT-4o-mini**: ~$0.15 per 1M input tokens, ~$0.60 per 1M output tokens
- **GPT-4o**: ~$2.50 per 1M input tokens, ~$10.00 per 1M output tokens

Typical usage:
- Single recommendation: ~1,000-3,000 tokens (~$0.001-0.003 with gpt-4o-mini)
- Complex analysis: ~3,000-10,000 tokens (~$0.003-0.010 with gpt-4o-mini)

## Examples

### Example Output: Data Recommendation

**Input:**
```
Monthly sales data for 5 products over 2 years
```

**Output:**
```
Data Analysis Specialist:
- Data type: Time series with categorical breakdown
- Temporal trends across 24 months
- Multi-product comparison required
- Seasonal patterns likely present

Visualization Design Expert:
- Recommended: Stacked area chart or multi-line chart
- Alternative: Grouped bar chart for monthly comparison
- Add interactive legend for product filtering
- Use distinct colors for each product
- Include tooltips with exact values

ECharts Configuration Specialist:
- Use 'line' or 'bar' series type
- Configure xAxis as time series
- Enable dataZoom for time range selection
- Add legend with interactive selection
- Sample configuration provided...
```

## Contributing

Contributions are welcome! To add new features:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

Same as original project (check original repository for license details)

## Credits

- **Original App**: [andfanilo/streamlit-echarts-demo](https://github.com/andfanilo/streamlit-echarts-demo)
- **CrewAI Enhancement**: Agent 38
- **Framework**: [CrewAI](https://github.com/joaomdmoura/crewAI)
- **Visualization Library**: [Apache ECharts](https://echarts.apache.org/)

## Support

For issues related to:
- **Original functionality**: See original repository
- **CrewAI features**: Open an issue in this repository
- **CrewAI framework**: Check [CrewAI documentation](https://docs.crewai.com/)
- **ECharts**: Refer to [ECharts documentation](https://echarts.apache.org/en/index.html)

## Version History

### v2.0.0 - CrewAI Enhancement (Agent 38)
- Added three specialized AI agents
- Implemented recommendation system
- Added improvement suggestions feature
- Created custom chart generation
- Enhanced UI with AI assistant
- Comprehensive documentation

### v1.0.0 - Original
- Basic ECharts demo showcase
- Multiple chart type examples
- PyECharts integration

## Future Enhancements

Potential improvements for future versions:
- Additional specialized agents (data cleaning, statistical analysis)
- Chart comparison and A/B testing
- Automated chart generation from data files
- Export functionality for configurations
- Multi-language support
- Voice-activated chart creation
- Integration with data sources (databases, APIs)

## FAQ

**Q: Do I need an OpenAI API key to use the basic demos?**
A: No, the original chart demos work without an API key. AI features require the key.

**Q: Can I use other LLM providers besides OpenAI?**
A: Yes, you can modify `crewai_agents.py` to use other LangChain-compatible providers.

**Q: How do I add my own chart examples?**
A: Follow the original repository's contribution guidelines for adding demos.

**Q: Can the AI generate actual code I can copy?**
A: Yes, the ECharts Configuration Specialist provides code snippets and complete configurations.

**Q: Is my data sent to OpenAI?**
A: Only the descriptions you provide are sent to OpenAI's API. No actual data files are transmitted.

## Resources

- [CrewAI Documentation](https://docs.crewai.com/)
- [ECharts Documentation](https://echarts.apache.org/en/index.html)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [LangChain Documentation](https://python.langchain.com/)
- [OpenAI API Documentation](https://platform.openai.com/docs/)
