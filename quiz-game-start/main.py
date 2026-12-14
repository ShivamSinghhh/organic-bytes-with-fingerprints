from data import question_data
from question_model import Question
from quiz_brain import QuizBrain

question_bank = []
for q in question_data:
    question_text = q["text"]
    answer_text = q["answer"]
    q = Question(ques= question_text, ans= answer_text)
    question_bank.append(q)


quiz = QuizBrain(question_bank)
quiz.next_question()

while quiz.still_has_questions():
    quiz.next_question()

print("You have completed the quiz!")
print(f"Your final score is {quiz.score} / {quiz.question_number} ")
