import requests

response = requests.get("https://opentdb.com/api.php?amount=15&category=9&type=boolean")
quiz_dict = response.json()


print(quiz_dict)

# dict_var = {'response_code': 0, 'results': [{'type': 'boolean', 'difficulty': 'easy', 'category': 'General Knowledge', 'question': '&quot;Ananas&quot; is mostly used as the word for Pineapple in other languages.', 'correct_answer': 'True', 'incorrect_answers': ['False']}, {'type': 'boolean', 'difficulty': 'easy', 'category': 'General Knowledge', 'question': 'The CEO of tech company Apple following Steve Jobs is named Tim Apple.', 'correct_answer': 'False', 'incorrect_answers': ['True']}, {'type': 'boolean', 'difficulty': 'hard', 'category': 'General Knowledge', 'question': 'Spoon theory is a theory, utilizing &quot;Spoons&quot; as a metaphor for energy they can use in a day.', 'correct_answer': 'True', 'incorrect_answers': ['False']}, {'type': 'boolean', 'difficulty': 'easy', 'category': 'General Knowledge', 'question': 'All strawberries are red.', 'correct_answer': 'False', 'incorrect_answers': ['True']}, {'type': 'boolean', 'difficulty': 'medium', 'category': 'General Knowledge', 'question': '&quot;Buffalo buffalo Buffalo buffalo buffalo buffalo Buffalo buffalo.&quot; is a grammatically correct sentence.', 'correct_answer': 'True', 'incorrect_answers': ['False']}, {'type': 'boolean', 'difficulty': 'medium', 'category': 'General Knowledge', 'question': 'Albert Einstein had trouble with mathematics when he was in school.', 'correct_answer': 'False', 'incorrect_answers': ['True']}, {'type': 'boolean', 'difficulty': 'medium', 'category': 'General Knowledge', 'question': 'Furby was released in 1998.', 'correct_answer': 'True', 'incorrect_answers': ['False']}, {'type': 'boolean', 'difficulty': 'medium', 'category': 'General Knowledge', 'question': 'Cucumbers are usually more than 90% water.', 'correct_answer': 'True', 'incorrect_answers': ['False']}, {'type': 'boolean', 'difficulty': 'easy', 'category': 'General Knowledge', 'question': 'When you cry in space, your tears stick to your face.', 'correct_answer': 'True', 'incorrect_answers': ['False']}, {'type': 'boolean', 'difficulty': 'easy', 'category': 'General Knowledge', 'question': 'Ping-Pong originated in England', 'correct_answer': 'True', 'incorrect_answers': ['False']}]}
#
question_dict = quiz_dict
question_info_list = question_dict['results']
# print(question_info_list)

score = 0
que_number = 0

def check_answer(answer, que_input):
    if que_input == answer:
        return True
    else:
        return False


for list_element in question_info_list:
    que_number += 1
    que_answer = input(f"\n Question {que_number}. is: {list_element['question']} : ").title()
    answered_que = check_answer(list_element['correct_answer'], que_answer)
    if answered_que:
        score += 1

print(f"Thank you for answering our questions, here is your score from the test....")
print(f"From a total of {len(question_info_list)} Questions, You answered {score} questions correctly")
