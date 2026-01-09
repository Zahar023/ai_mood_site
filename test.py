import turtle
# Создаем экран
screen = turtle.Screen()
screen.title("Интерактивная открытка")
screen.bgcolor("lightblue")
screen.setup(800, 600)
# Функция для смены цвета фона
def change_night():
    screen.bgcolor("darkblue")
    sun.color("white")
# Солнце
sun = turtle.Turtle()
sun.shape("circle")
sun.color("yellow")
sun.penup()
sun.goto(300, 200)
# Функция для рисования дома
def draw_house():
    house = turtle.Turtle()
    house.penup()
    house.goto(-100, -100)  # Начальная позиция дома
    house.pendown()
    house.color("brown")
    house.begin_fill()
# Рисуем корпус дома
    for _ in range(4):
        house.forward(200)
        house.left(90)
    house.end_fill()
    # Рисуем крышу
    house.color("darkred")
    house.begin_fill()
    house.goto(-100, 100)   # Левый угол
    house.goto(0, 150)      # Вершина крыши
    house.goto(100, 100)     # Правый угол
    house.goto(-100, 100) 	# Левый угол
    house.end_fill()
    house.penup()
    house.goto(200, 0)      # Возвращаемся к началу
    house.hideturtle()
# Функция для создания машины
def draw_car():
    car = turtle.Turtle()
    car.shape("square")
    car.color("red")
    car.penup()
    car.goto(-400, -150)  # Начальная позиция машины
    return car
# Рисуем дом
draw_house()
# Создаем машину
car = draw_car()
def move_car():
    car.forward(5)
    # Если машина выходит за границы, возвращаем ее на старт
    if car.xcor() > 400:
        car.goto(-400, -150)
    # Запланировать следующий шаг
    screen.ontimer(move_car, 50)
# Назначаем клавишу для смены цвета фона
screen.listen()
screen.onkey(change_night, "n")
# Запуск анимации
move_car()
# Скрываем указатели при завершении
turtle.done()
screen.mainloop()
