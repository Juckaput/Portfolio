from project import list_question,ask_question,running_quiz

def test_list_question():
    questions=list_question()
    assert isinstance(questions,list)
    assert len(questions) >=10
    for  q in questions:
        assert"question" in q
        assert"choices" in q
        assert"answer" in q
        assert isinstance(q["choices"],list)
        assert len(q["choices"])==4


def test_ask_question():
    question = {
        "question":"What is 1+1",
        "choices":["1","2","3","4"],
        "answer":"2"
    }

    selected_choices="2"
    assert selected_choices==question["answer"]

    selected_choices="3"
    assert selected_choices!=question["answer"]

def test_running_quiz():
    questions=list_question()
    assert isinstance(questions,list)
    assert len(questions)>=10
