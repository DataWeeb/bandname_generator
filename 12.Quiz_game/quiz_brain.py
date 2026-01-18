import random

class QuizBrain:
    def __init__(self,question_list):
        self.question_number=0
        self.question_list=question_list
        self.score=0

    def still_has_questions(self):
        return self.question_number<len(self.question_list)

    def next_question(self):
        current_question=self.question_list[self.question_number]
        self.question_number+=1
        user_input=input(f"Ques{self.question_number}  {current_question.text} True/False")
        correct_answer=current_question.answer
        return self.check_answer(user_input,correct_answer)
  
    
    def check_answer(self,user,correct):
        if user.lower()!=correct.lower():
            return False
        self.score+=1
        return True
    
    



    