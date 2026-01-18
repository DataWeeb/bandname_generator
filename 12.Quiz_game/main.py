from data import question_data
from Question_model import Question
from quiz_brain import QuizBrain

question_bank=[]
for que in question_data:
    new_question=Question(que['text'],que['answer'])  
    question_bank.append(new_question)


new_quiz=QuizBrain(question_bank)

while new_quiz.still_has_questions():
    if new_quiz.next_question()==False:
        print(f"Game Over, your score is {new_quiz.score}")
        break
    print(f"score {new_quiz.score}")







