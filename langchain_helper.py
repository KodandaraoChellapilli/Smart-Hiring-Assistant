

from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain, SequentialChain
from secret_key import OPENAI_API_KEY
import os

os.environ['OPENAI_API_KEY'] = OPENAI_API_KEY

llm = OpenAI(temperature=0.7)

def analyze_candidate(candidate_info):
    """
    Generate candidate insights for companies.
    Input: candidate_info (string with skills, experience, etc.)
    Returns: summary, key skills, and recommended roles.
    """

    # Chain 1: Candidate Summary
    prompt_summary = PromptTemplate(
        input_variables=['candidate_info'],
        template="Summarize the candidate's profile in a few sentences based on: {candidate_info}"
    )
    summary_chain = LLMChain(llm=llm, prompt=prompt_summary, output_key="summary")

    # Chain 2: Key Skills
    prompt_skills = PromptTemplate(
        input_variables=['candidate_info'],
        template="List the top 10 skills of the candidate based on: {candidate_info} as a comma separated string."
    )
    skills_chain = LLMChain(llm=llm, prompt=prompt_skills, output_key="skills")

    # Chain 3: Recommended Roles
    prompt_roles = PromptTemplate(
        input_variables=['candidate_info'],
        template="Suggest 3-5 suitable job roles for this candidate: {candidate_info}"
    )
    roles_chain = LLMChain(llm=llm, prompt=prompt_roles, output_key="roles")

    chain = SequentialChain(
        chains=[summary_chain, skills_chain, roles_chain],
        input_variables=['candidate_info'],
        output_variables=['summary', 'skills', 'roles']
    )

    response = chain({'candidate_info': candidate_info})

    return response

if __name__ == "__main__":
    candidate_example = """
    3 years experience in Python, JavaScript, React, Node.js.
    Built e-commerce web apps and automation scripts.
    Strong problem-solving skills and team collaboration.
    """
    print(analyze_candidate(candidate_example))
