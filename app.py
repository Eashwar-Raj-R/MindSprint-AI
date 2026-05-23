import os
import json
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

class AIQuiz:
    def __init__(self):
        load_dotenv()
        self.token = os.getenv('HF_API_TOKEN')
        self.client = InferenceClient(api_key = self.token)

    def call_ai(self, message):
        try:
            response = self.client.chat_completion(
                model = 'deepseek-ai/DeepSeek-V3',
                messages = message,
                max_tokens = 200
            )

            return response.choices[0].message.content

        except Exception as e:
            print(f'Error while calling the AI : {e}')
    
    def motivate_user(self, subject=None, level=None, scored=None):
        if scored is None:
            self.motivation =[{
                'role' : 'system',
                'content' : f'The user is participating in a quiz competition. The chosen subject is {subject}, and the selected level is {level}. Your role is to send a short motivational message to the user'
            }]

        else:
            self.motivation =[{
                'role' : 'system',
                'content' : f'The user is participated in a quiz competition. and secured score of {scored}. Your role is to send a short motivational message to the user'
            }]
                        
        print(self.call_ai(self.motivation))

    def generate_ai_questions(self, subject, level):
        self.instruction = [
            {
            'role' : 'system',
            'content' : f"""
                        You are an AI expert in a quiz competition.

                        The user has selected the subject "{subject}" and the level "{level}".

                        Generate exactly one multiple-choice question with 4 options labeled a, b, c, and d.

                        Include the options inside the 'question' string itself.

                        Return ONLY a valid Python dictionary with exactly these two keys:
                        {{
                            "question": "Question text with options included",
                            "answer": "Correct option letter"
                        }}

                        Do not add any extra keys such as "options".
                        Do not add explanations, markdown, or code blocks.
                        """
            }
        ]

        resp =  self.call_ai(self.instruction)
        # print(resp)
        try:
            return json.loads(resp)
        except Exception as e:
            print(f'Error while loading the JSON: {e}')


if __name__ == '__main__':
    ai = AIQuiz()

    print('Welcome to the AI-powered quiz challenge.')

    try:
        subject = input('Enter the subject you want to practice for the quiz>>> ')
        level = input('Choose a level: EASY, INTERMEDIATE, or HARD>>> ')
        
        ai.motivate_user(subject=subject, level=level)

        total_question = 10
        score = 0

        generated_questions = []
        answer_key = {}

        for i in range(total_question):
            questions = ai.generate_ai_questions(subject, level)

            while questions['question'] in generated_questions:
                questions = ai.generate_ai_questions(subject, level)

            print(f"Question {i+1}. {questions['question']}")
            answer = input('Enter the correct option>>> ').strip().lower()[0]

            generated_questions.append(questions['question'])

            if answer == questions['answer'].lower():
                score += 1
                print('Correct Answer')
            else:
                print('InCorrect Answer')
            
            answer_key[i+1] = questions['answer']

        ai.motivate_user(scored=score)
        print(f'Thank you for taking the quiz. Total score: {score}.')
        print(f'Answer key: {answer_key}')

    except Exception as e:
        print(f'Error Occured: {e}')
        