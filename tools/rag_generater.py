import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

def generate_report_langchain(building_data, ndvi_stats):
    
    # 1. API Key 
    api_key = os.environ.get("DEEPSEEK_API_KEY") or os.environ.get("OPENAI_API_KEY")
    
    if not api_key:
        return "❌ Error: API Key not found. Please set OPENAI_API_KEY environment variable."

    # Initialize the language model
    llm = ChatOpenAI(
        model="deepseek-chat", 
        openai_api_key=api_key,
        openai_api_base="https://api.deepseek.com",
        temperature=0.7
    )

    # prepare the data context
    # use .get() to avoid KeyError
    green_ratio = ndvi_stats.get('green_ratio', 0)
    ndvi_mean = ndvi_stats.get('mean', 0)

    # prompt template
    # caution: the variable names in {} must match the keys in the input dict below
    template_string = """
You are an expert urban planner. Based on the following data about a building and its surroundings, generate a report (150-200 words) that includes:

input data:
- Building_type: {building_type}
- area (sqm): {area}
- NDVI_mean: {ndvi_mean}
- Green_ratio: {green_ratio}%

mission:
Please use fluent and professional language to generate the report, includes:
1. A brief description of the building type.
2. Provide a focused interpretation of "vegetation coverage rate" ({green_ratio}%). If the coverage rate is high (>20%) but the average value is low, point out that this is due to "uneven distribution of greenery" or "the influence of paved surfaces."
3. Describe the greening potential around the building.
4. Based on the vegetation status, give advice for improving environmental suitability.

Please output the report directly without any additional explanation.
    """

    prompt_template = ChatPromptTemplate.from_template(template_string)

    # define the "chain"
    chain = prompt_template | llm | StrOutputParser()

    print("Generating report...")

    result = chain.invoke({
        "building_type": building_data.get("building", "Unknown"), 
        
        "area": f"{building_data.geometry.area:.2f}",
        
        # 2. here the variable name(green_ratio, ndvi_mean) must match those in the template_string
        "green_ratio": f"{green_ratio:.1f}", 
        
        "ndvi_mean": f"{ndvi_mean:.3f}"
    })

    return result