from pathlib import Path

from langchain_core.prompts import PromptTemplate

# Ye teen placeholders UI se aane wali values ke liye hain.
template = PromptTemplate(
    template=(
        'Summarize the research paper "{paper_input}".\n'
        'Use this explanation style: {style_input}.\n'
        'Keep the summary this long: {length_input}.\n'
        'Explain the main idea and why it matters. Include useful equations, '
        'code examples, or analogies where they help. '
        'If you are unsure about a detail, say so without inventing it.'
    ),
    input_variables=["paper_input", "style_input", "length_input"],
    validate_template=True,
)

# JSON isi folder mein save hoga, chahe command kahin se bhi chalao.
template.save(Path(__file__).with_name("template.json"))
