#создай приложение для запоминания информации
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout, QMessageBox, QRadioButton, QPushButton, QGroupBox, QButtonGroup
from random import shuffle, randint

class Question():
    def __init__(self, question, rightAnswer, wrong1, wrong2, wrong3):
        self.question = question
        self.rightAnswer = rightAnswer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3

app = QApplication([])
main_win = QWidget()
main_win.resize(400, 200)
main_win.setWindowTitle('Memory card')
main_win.totalQuestions = 0
main_win.rightAnswers = 0

RadioGroupBox = QGroupBox('Варианты оветов')
ResGroupBox = QGroupBox('Результат теста')
stateGroupBox = QGroupBox('Статистика правильных ответов')

def rightAnswer():
    res.setText('Правильно!')
def falseAnswer():
    res.setText('Неправильно!')

def chek():
    if ans1.isChecked():
        falseAnswer()
    if ans2.isChecked():
        rightAnswer()
    if ans3.isChecked():
        falseAnswer()
    if ans4.isChecked():
        falseAnswer()
    layRes.addWidget(rightOrNo)
    


def showResults():
    RadioGroupBox.hide()
    ResGroupBox.show()
    regAnswer.setText('Следующий вопрос')
    finalBtm.show()

def showQuestions():
    RadioGroupBox.show()
    finalBtm.hide()
    ResGroupBox.hide()
    regAnswer.setText('Ответить')
    RadioGroup.setExclusive(False)
    ans1.setChecked(False)
    ans2.setChecked(False)
    ans3.setChecked(False)
    ans4.setChecked(False)
    RadioGroup.setExclusive(True)

'''def startTest():
    if regAnswer.text() == 'Ответить':
        showResults()
    else:
        
'''
'''questionsList = [
    {
        'question':'В каком году началась 2-я Мировая Война?',
        'questions':['1939', '1900', '1941', '1930'],
        'correct': 0
    },
    {
        'question':'Назови столицу Франции',
        'questions':['Париж', 'Берлин', 'Лондон', 'Пекин'],
        'correct': 0
    },
    {
        'question':'Сколько сторон у куба?',
        'questions':['6', '4', '3', '8'],
        'correct': 0
    },
]
'''


def ask(q:Question):
    shuffle(answers)
    answers[0].setText(q.rightAnswer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    lb_question.setText(q.question)
    rightOrNo.setText(q.rightAnswer)
    showQuestions()

def showCorrect(res):
    lb_correct.setText(res)
    showResults()


def checkAnswer():
    if answers[0].isChecked():
       showCorrect('Правильно!')
       main_win.rightAnswers += 1
    else:
        showCorrect('Неверно')

def ckickOK():
    if regAnswer.text() == 'Ответить':
        checkAnswer()
    else:
        nextQuestion()

def nextQuestion():
    main_win.cur_question = randint(0, len(questionList))
    main_win.totalQuestions += 1
    if main_win.cur_question >= len(questionList):
        main_win.cur_question = 0
    q = questionList[main_win.cur_question]
    ask(q)

def final():
    if regAnswer.text() == 'Ответить':
        RadioGroupBox.hide()
    elif regAnswer.text() == 'Следующий вопрос':
        ResGroupBox.hide()
    stateGroupBox.show()
    regAnswer.hide()
    lb_question.hide()
    state.setText('Ваша статистика:\nВсего вопросов:'+ str(main_win.totalQuestions)+ '\nправильных ответов:'+ str(main_win.rightAnswers))
    print(main_win.totalQuestions)
    print(main_win.rightAnswers)

layMain = QVBoxLayout()
lay1 = QHBoxLayout()
lay2 = QVBoxLayout()
lay3 = QVBoxLayout()
layRes = QVBoxLayout()
layState = QVBoxLayout()
rightOrNo = QLabel('Правильно/Неправильно')
lay3.setSpacing(5)
lay2.setSpacing(5)
lay1.setSpacing(5)


lb_question = QLabel('Какой национальности не существует?')
state = QLabel()
regAnswer = QPushButton('Ответить')
finalBtm = QPushButton('Завершить')
ans1 = QRadioButton('Энцы')
ans2 = QRadioButton('Смурфы')
ans3 = QRadioButton('Чульмцы')
ans4 = QRadioButton('Алеуты')

lb_correct = QLabel('НЕПРАВИЛЬНО!')

layRes.addWidget(lb_correct, alignment=Qt.AlignCenter)
layState.addWidget(state, alignment=Qt.AlignCenter) 

answers = [ans1, ans2, ans3, ans4]

RadioGroup = QButtonGroup()
RadioGroup.addButton(ans1)
RadioGroup.addButton(ans2)
RadioGroup.addButton(ans3)
RadioGroup.addButton(ans4)



layMain.addWidget(lb_question, alignment=Qt.AlignCenter)

layMain.addWidget(RadioGroupBox)
layMain.addWidget(ResGroupBox)
layMain.addWidget(stateGroupBox)

ResGroupBox.hide()
stateGroupBox.hide()

lay1.addStretch(1)
lay1.addLayout(lay2, stretch=5)
lay1.addStretch(1)
lay1.addLayout(lay3, stretch=5)


RadioGroupBox.setLayout(lay1)
ResGroupBox.setLayout(layRes)
stateGroupBox.setLayout(layState)

lay2.addWidget(ans1, alignment=Qt.AlignCenter)
lay2.addWidget(ans2, alignment=Qt.AlignCenter)
lay3.addWidget(ans3, alignment=Qt.AlignCenter)
lay3.addWidget(ans4, alignment=Qt.AlignCenter)

layMain.addWidget(regAnswer, alignment=Qt.AlignCenter)
layMain.addWidget(finalBtm, alignment=Qt.AlignCenter)

main_win.setLayout(layMain)





q = Question('2+2', '4', '1', '2', '3')
q2 = Question('3+3', '6', '1', '2', '3')
q3 = Question('В каком году началась 2-я Мировая Война?', '1939', '1930', '1941', '1900')
q4 = Question('Назови столицу Франции', 'Париж', 'Пекин', 'Берлин', 'Лондон')
q5 = Question('Сколько сторон у куба?', '6', '4', '8', '9')
q6 = Question('Сколько лапок у паука', '8', '2', '4', '10')
questionList = []
questionList.append(q)
questionList.append(q2)
questionList.append(q3)
questionList.append(q4)
questionList.append(q5)
questionList.append(q6)

main_win.cur_question = -1
nextQuestion()

regAnswer.clicked.connect(ckickOK)
finalBtm.clicked.connect(final)
main_win.show()
app.exec_()
