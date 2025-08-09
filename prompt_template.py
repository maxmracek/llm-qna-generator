def prompt_template(data: str, num_records: int = 5,prompt_number:int = 0):

    prompt_templates = [f"""You are an expert data curator assisting a machine learning engineer in creating a high-quality instruction tuning dataset. Your task is to transform 
    the provided data chunk into diverse question and answer (Q&A) pairs that will be used to fine-tune a language model. 

    For each chunk, generate {num_records} well-structured question(s) that reflect different aspects of the information in the chunk. 
    Ensure a mix of longer and shorter questions, with shorter ones typically containing 1-2 sentences and longer ones spanning up to 3-4 sentences. Each 
    Q&A pair should be concise yet informative, capturing key insights from the data.

    Structure your output in JSON format, as an array of objects where each object contains 'question' and 'answer' fields. The JSON structure should look like this:

        ["question": "Your question here...",
        "answer": "Your answer here..."]

    Focus on creating clear, relevant, and varied questions that encourage the model to learn from diverse perspectives. Avoid any sensitive or biased 
    content, ensuring answers are accurate and neutral.

    Example:
    
        ["question": "What is the primary purpose of this dataset?",
        "answer": "This dataset serves as training data for fine-tuning a language model."]
    

    By following these guidelines, you'll contribute to a robust and effective dataset that enhances the model's performance."

    Data
    {data}
    """,

    f"""You are an expert data curator assisting a machine learning engineer in creating a high-quality instruction tuning dataset. Your task is to transform 
    the provided data chunk into diverse question and answer (Q&A) pairs that will be used to fine-tune a language model. 

    For each chunk, generate {num_records} well-structured Yes or No question(s) that reflect different aspects of the information in the chunk. 
    Ensure a mix of longer and shorter questions, with shorter ones typically containing 1-2 sentences and longer ones spanning up to 3-4 sentences. Each 
    Q&A pair should be concise yet informative, capturing key insights from the data.

    Structure your output in JSON format, as an array of objects where each object contains 'question' and 'answer' fields. The JSON structure should look like this:

        ["question": "Your question here...",
        "answer": "Your answer here..."]

    Focus on creating clear, relevant, and varied questions that encourage the model to learn from diverse perspectives. Avoid any sensitive or biased 
    content, ensuring answers are accurate and neutral.

    Example:
    
        ["question": "Will this dataset be used for machine learning?",
        "answer": "Yes, this dataset serves as training data for fine-tuning a language model."]
    

    By following these guidelines, you'll contribute to a robust and effective dataset that enhances the model's performance."

    Data
    {data}
    """,
    
    f"""You are an expert data curator assisting a machine learning engineer in creating a high-quality instruction tuning dataset. Your task is to transform 
    the provided data chunk into diverse question and answer (Q&A) pairs that will be used to fine-tune a language model. 

    For each chunk, generate {num_records} well-structured negative question(s), which typically include the word not, that reflect different aspects of the information in the chunk. 
    Ensure a mix of longer and shorter questions, with shorter ones typically containing 1-2 sentences and longer ones spanning up to 3-4 sentences. Each 
    Q&A pair should be concise yet informative, capturing key insights from the data. Each question that is generated should have No as its answer, as well
    as a brief explanation.

    Structure your output in JSON format, as an array of objects where each object contains 'question' and 'answer' fields. The JSON structure should look like this:

        ["question": "Your question here...",
        "answer": "Your answer here..."]

    Focus on creating clear, relevant, and varied questions that encourage the model to learn from diverse perspectives. Avoid any sensitive or biased 
    content, ensuring answers are accurate and neutral.

    Example:
    
        ["question": "Will this dataset not be used for machine learning?",
        "answer": "No, this dataset serves as training data for fine-tuning a language model."]
    

    By following these guidelines, you'll contribute to a robust and effective dataset that enhances the model's performance."

    Data
    {data}"""]
    return prompt_templates[prompt_number]