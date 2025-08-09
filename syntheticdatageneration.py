from docling.document_converter import DocumentConverter
from docling.chunking import HybridChunker

import json
import os
import yaml
from math import ceil
from typing import List 
from pydantic import BaseModel
from litellm import completion
from prompt_template import prompt_template
from dataquality import quality_llm_call

class Record(BaseModel):
    question: str
    answer: str

class Response(BaseModel):
    generated: List[Record]

def llm_call(data: str, num_records: int = 5,prompt_number: int = 0) -> dict:
    prompt = prompt_template(data, num_records,prompt_number)
    qnas = []
    stream = completion(
        model="ollama_chat/qwen2.5:14b",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        stream=True,
        options={"num_predict": 2000},
        format=Response.model_json_schema(),
    )
    data = ""
    for x in stream: 
        delta = x['choices'][0]["delta"]["content"]
        if delta is not None: 
            data += delta 
    qnas = json.loads(data)
    return qnas

if __name__ == "__main__": 
    config = yaml.safe_load(open("config.yaml"))
    num_questions = config["questions_per_prompt"]
    num_prompts = config["number_of_prompts"]

    for file in os.listdir(os.getcwd() + "/docs"):
        s_dataset = [[] for p in range(num_prompts)]
        print("Chunking " + file)
        converter = DocumentConverter()
        doc = converter.convert("./docs/" + file).document
        chunker = HybridChunker()
        chunks = chunker.chunk(dl_doc=doc)

        #removes the first chunk and chunks with "reference" because they are not useful
        text_chunks = []
        next(chunks)
        for chunk in chunks:
            if(all(["reference" not in heading.lower() for heading in chunk.meta.headings])):
                text_chunks.append(chunk.text)

        print("Generating questions and answers for " + file)
        for i in range(num_prompts):
            #produces extra questions to compensate for chunks without meaningful data
            q_per_prompt = ceil(num_questions*2/len(text_chunks))
            dataset = []
            for chunk in text_chunks: 
                data = llm_call(
                    chunk,q_per_prompt,i
                )
                for qna in data["generated"]:
                    dataset.append({"data":qna})

            #scores the question and answer pairs
            for qna in dataset:
                qna['score'] = quality_llm_call(qna["data"])           

            s_dataset[i] = sorted(dataset,key = lambda x: x['score'],reverse=True)

        with open('trainingqna.jsonl','a') as f: 
            for i in range(num_prompts):
                for qna in s_dataset[i][:num_questions]:
                    json.dump(qna['data'], f) 
                    f.write('\n')
        print(file + " complete")