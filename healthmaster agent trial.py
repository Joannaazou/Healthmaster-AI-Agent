from agents import Agent, Runner, function_tool
import json


# ===============================
# 本地生物医学知识库
# ===============================

compound_database = {

    "vitamin c": {
        "name": "Vitamin C (Ascorbic Acid)",
        "sources": [
            "orange",
            "lemon",
            "supplements"
        ],

        "mechanism": {
            "cell": """
Vitamin C acts as an antioxidant inside cells.
It reduces excessive reactive oxygen species (ROS)
and helps immune cells maintain normal function.
""",

            "gene_expression": """
Vitamin C regulates epigenetic enzymes such as TET proteins.
These enzymes influence DNA demethylation,
which can change the expression of immune-related genes.
""",

            "protein": """
Changes in gene expression can influence production
of cytokines and other immune proteins.
"""
        }
    },


    "ibuprofen": {

        "name": "Ibuprofen",

        "sources": [
            "pain killer",
            "anti-inflammatory medicine"
        ],

        "mechanism": {

            "cell": """
Ibuprofen inhibits cyclooxygenase enzymes (COX-1 and COX-2),
reducing prostaglandin production.
""",

            "gene_expression": """
Lower inflammatory signaling can reduce activation
of inflammation-related transcription pathways,
including NF-kB signaling.
""",

            "protein": """
Reduced inflammatory signaling changes production
of inflammatory proteins and cytokines.
"""
        }
    },


    "oseltamivir": {

        "name": "Oseltamivir (Tamiflu)",

        "sources": [
            "influenza antiviral drug"
        ],

        "mechanism": {

            "cell": """
Oseltamivir blocks influenza neuraminidase,
an enzyme needed for viral particle release.
""",

            "gene_expression": """
It does not directly modify human DNA,
but reducing viral replication decreases
virus-induced cellular stress responses.
""",

            "protein": """
Blocking neuraminidase prevents efficient release
of newly produced viral particles.
"""
        }
    },


    "zinc": {

        "name": "Zinc",

        "sources": [
            "seafood",
            "supplements"
        ],

        "mechanism": {

            "cell": """
Zinc is an essential mineral required for many enzymes
and immune cell functions.
""",

            "gene_expression": """
Zinc affects transcription factors containing zinc fingers,
which regulate gene expression.
""",

            "protein": """
Zinc is necessary for synthesis and function
of many proteins.
"""
        }
    }
}



# ===============================
# Tool 1:
# 查找主要成分
# ===============================


@function_tool
def identify_compound(food_or_drug: str):
    """
    Identify important biological compounds
    from a food or medicine.
    """

    query = food_or_drug.lower()


    for key, value in compound_database.items():

        if key in query:
            return json.dumps(
                {
                    "compound": value["name"],
                    "sources": value["sources"]
                },
                ensure_ascii=False
            )


    return (
        "No compound found in local database. "
        "Use general biological knowledge carefully."
    )



# ===============================
# Tool 2:
# 分子机制解释
# ===============================


@function_tool
def explain_cellular_mechanism(compound_name: str):
    """
    Explain cellular mechanism,
    gene expression,
    and protein synthesis effects.
    """

    query = compound_name.lower()


    for key, value in compound_database.items():

        if key in query:

            return json.dumps(
                value["mechanism"],
                ensure_ascii=False
            )


    return "Mechanism information unavailable."




# ===============================
# 创建 Agent
# ===============================


health_master = Agent(

    name="Health Master",

    instructions="""

You are Health Master,
an AI biology education assistant.

Your task:

When users mention food, medicine,
or viruses:

1. Identify important biological compounds.
2. Explain molecular targets.
3. Explain cellular effects.
4. Explain influence on:
   - gene expression
   - transcription factors
   - protein synthesis


Always organize answers:

Level 1:
Simple explanation.

Level 2:
Cellular biology explanation.

Level 3:
Molecular mechanism explanation.


Do not provide medical diagnosis.
This is educational information only.

""",

    tools=[
        identify_compound,
        explain_cellular_mechanism
    ]
)



# ===============================
# Chat loop
# ===============================


def main():

    print("="*50)
    print("🧬 Health Master")
    print("AI Molecular Biology Education Agent")
    print("Type 'exit' to quit")
    print("="*50)


    history = []


    while True:

        user_input = input("\nYou: ")


        if user_input.lower() == "exit":
            break


        history.append(
            {
                "role": "user",
                "content": user_input
            }
        )


        result = Runner.run_sync(
            health_master,
            history
        )


        print(
            "\nHealth Master:"
        )

        print(
            result.final_output
        )


        history = result.to_input_list()



if __name__ == "__main__":
    main()
