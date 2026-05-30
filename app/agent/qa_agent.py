# QA Agent

from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from app.config import GENERATION_MODEL

class QAAgent:
    def __init__(self):
        self.tokenizer = AutoTokenizer.from_pretrained(GENERATION_MODEL)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(GENERATION_MODEL)


    def generate_answer(self, context, query):
        prompt = f"""
        Answer the question based on the context below.

        Context:
        {context}

        Question:
        {query}
        """

        inputs = self.tokenizer(prompt, return_tensors="pt", truncation=True)
        outputs = self.model.generate(**inputs, max_length=200)

        answer = self.tokenizer.decode(outputs[0], skip_special_tokens=True)

        return answer
